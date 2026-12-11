"""YouTube 和 X 的语音识别。只使用 Gemini 专用转写模型。

gemini-transcribe-1 面向音频文件，verbatim 模式可以返回逐字原文和词级时间戳；
发言人区分官方限制大约是 15 分钟。普通视频理解模型可能改写或漏句，所以这里不用它，
也不把网页链接直接交给 Gemini。YouTube 和 X 都先由现有下载流程得到音频，再上传。

密钥只来自环境变量 GEMINI_API_KEY 或本机 gemini-api.local.json。不要把密钥写进代码。
"""
import json
import os
import time
import urllib.error
import urllib.request
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent
GEMINI_MODEL = 'gemini-transcribe-1'
DIARIZE_MAX_SECONDS = 15 * 60
ORIGIN = 'https://generativelanguage.googleapis.com'
POLL_SECONDS = 2
_YOUTUBE_HOSTS = ('youtube.com', 'youtu.be', 'youtube-nocookie.com')
_X_HOSTS = ('x.com', 'twitter.com')
_PENDING = {'in_progress', 'queued', 'running', 'pending', 'processing', 'requires_action'}
_FAILED = {'failed', 'cancelled', 'canceled', 'expired', 'incomplete'}
SPEAKER_METHOD = '发言人由 Gemini 转写模型区分；每段时间是这一段话的起止。'
NO_SPEAKER_METHOD = '音频超过约 15 分钟，Gemini 不区分发言人；原文和时间戳仍然完整，每段时间是这一段话的起止。'


class GeminiError(ValueError):
    """Shown to the user. Never include the API key."""

    def __init__(self, message):
        super().__init__(message)
        self.api_failed = True


class GeminiNotConfigured(GeminiError):
    def __init__(self):
        super().__init__('YouTube 和 X 需要使用 Gemini。请点击顶部“API接入”，填写 Gemini 密钥后再试。本次不会改用千问。')


def _host(url):
    try:
        parsed = urlparse(str(url))
    except ValueError:
        return ''
    if parsed.scheme not in ('http', 'https'):
        return ''
    return (parsed.hostname or '').lower().rstrip('.')


def _matches(host, names):
    return any(host == name or host.endswith('.' + name) for name in names)


def source_site(url):
    """Return youtube, x, or an empty string. Lookalike hosts stay empty."""
    host = _host(url)
    if host and _matches(host, _YOUTUBE_HOSTS):
        return 'youtube'
    if host and _matches(host, _X_HOSTS):
        return 'x'
    return ''


def engine_for(url, source_kind=None):
    """Local files and every site except YouTube and X stay on Qianwen."""
    if source_kind == 'local' or str(url).startswith('local://'):
        return 'qianwen'
    if source_site(url):
        return 'gemini'
    return 'qianwen'


def diarize_for(duration):
    return float(duration) <= DIARIZE_MAX_SECONDS


def transcription_mode(duration):
    mode = {'type': 'verbatim', 'timestamp_granularities': ['word']}
    if diarize_for(duration):
        mode['diarization_mode'] = 'speaker'
    return mode


def config_path(environ=None):
    environ = os.environ if environ is None else environ
    override = str(environ.get('GEMINI_API_CONFIG') or '').strip()
    if override:
        return Path(override)
    return ROOT / 'gemini-api.local.json'


def _read_file_config(file_path):
    if not file_path.is_file():
        return {}
    try:
        loaded = json.loads(file_path.read_text(encoding='utf-8'))
    except (OSError, json.JSONDecodeError):
        raise GeminiError('Gemini 配置文件无法读取，请检查本机的 gemini-api.local.json。本次不会改用千问。') from None
    if not isinstance(loaded, dict):
        raise GeminiError('Gemini 配置文件无法读取，请检查本机的 gemini-api.local.json。本次不会改用千问。')
    return loaded


def load_api_key(environ=None, path=None):
    environ = os.environ if environ is None else environ
    file_path = config_path(environ) if path is None else Path(path)
    env_value = str(environ.get('GEMINI_API_KEY') or '').strip()
    if env_value:
        return env_value
    return str(_read_file_config(file_path).get('api_key') or '').strip()


def require_configured(environ=None, path=None):
    key = load_api_key(environ=environ, path=path)
    if not key:
        raise GeminiNotConfigured()
    return key


def describe_config(environ=None, path=None):
    """页面用的状态。不返回密钥本身。"""
    environ = os.environ if environ is None else environ
    file_path = config_path(environ) if path is None else Path(path)
    file_cfg = _read_file_config(file_path)
    file_key = str(file_cfg.get('api_key') or '').strip()
    env_key = str(environ.get('GEMINI_API_KEY') or '').strip()
    if env_key:
        key_from = 'env'
    elif file_key:
        key_from = 'file'
    else:
        key_from = 'none'
    notice = ''
    if key_from == 'env':
        notice = 'Gemini 密钥当前以环境变量 GEMINI_API_KEY 为准，本页保存的密钥暂不生效。去掉该环境变量后，才会改用这里保存的密钥。'
    return {
        'has_gemini_key': bool(file_key),
        'gemini_configured': bool(env_key or file_key),
        'gemini_key_from': key_from,
        'gemini_notice': notice,
    }


def save_local_config(fields, environ=None, path=None):
    """写入本机配置。空密钥表示不改已保存的密钥。"""
    environ = os.environ if environ is None else environ
    file_path = config_path(environ) if path is None else Path(path)
    existing = _read_file_config(file_path)
    typed_key = fields.get('api_key')
    if isinstance(typed_key, str) and typed_key.strip():
        stored_key = typed_key.strip()
    else:
        stored_key = str(existing.get('api_key') or '')
    if not file_path.exists() and not stored_key:
        return describe_config(environ=environ, path=file_path)
    data = {
        'api_key': stored_key,
        '说明': '本文件由 API接入页保存，已在 .gitignore 中，不要提交到 Git。环境变量 GEMINI_API_KEY 优先于这里的值。',
    }
    file_path.parent.mkdir(parents=True, exist_ok=True)
    temporary = file_path.with_name(file_path.name + '.tmp')
    temporary.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    temporary.replace(file_path)
    try:
        file_path.chmod(0o600)
    except OSError:
        pass
    described = describe_config(environ=environ, path=file_path)
    described['gemini_saved'] = True
    return described


def save_request_config(fields, environ=None, path=None):
    """页面同时提交总结配置时，只在带了 Gemini 字段时改 Gemini 密钥。"""
    if not isinstance(fields, dict) or 'gemini_api_key' not in fields:
        return describe_config(environ=environ, path=path)
    return save_local_config({'api_key': fields.get('gemini_api_key')}, environ=environ, path=path)


def _cjk(char):
    code = ord(char)
    return (0x3400 <= code <= 0x9FFF) or (0x3000 <= code <= 0x303F) or (0xFF00 <= code <= 0xFFEF)


def join_words(parts):
    text = ''
    for part in parts:
        if not part:
            continue
        if not text:
            text = part
            continue
        previous, nxt = text[-1], part[0]
        if (previous.isspace() or nxt.isspace() or _cjk(previous) or _cjk(nxt)
                or nxt in '，。！？、；：,.!?;:)]}）】》”’' or previous in '([（【《“‘'):
            text += part
        else:
            text += ' ' + part
    return text.strip()


def parse_offset(value):
    if value is None or isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        return float(value)
    if isinstance(value, dict):
        return float(value.get('seconds') or 0) + float(value.get('nanos') or 0) / 1_000_000_000
    text = str(value).strip()
    if not text:
        return None
    if text.endswith('ms'):
        return float(text[:-2]) / 1000
    if text.endswith('s'):
        text = text[:-1]
    return float(text)


def _speaker_label(raw, mapping):
    if raw not in mapping:
        mapping[raw] = f'发言人{len(mapping) + 1}'
    return mapping[raw]


def segments_from_words(words, require_speakers):
    """Group word annotations into the same start/end blocks the Word export already uses."""
    segments = []
    current = None
    mapping = {}
    for word in words:
        if not isinstance(word, dict):
            continue
        piece = str(word.get('text') or word.get('word') or '').strip()
        if not piece:
            continue
        try:
            start = parse_offset(word.get('start_offset'))
            end = parse_offset(word.get('end_offset'))
        except (TypeError, ValueError):
            start = end = None
        if start is None or end is None:
            raise GeminiError('Gemini 没有返回完整时间戳，无法生成带时间戳的文稿。本次不会改用千问。')
        start = max(0.0, float(start))
        end = max(start, float(end))
        raw_speaker = str(word.get('speaker') or word.get('speaker_label') or '').strip()
        if require_speakers and not raw_speaker:
            raise GeminiError('Gemini 没有返回发言人。大约 15 分钟以内的文稿需要区分发言人。本次不会改用千问。')
        speaker = _speaker_label(raw_speaker, mapping) if raw_speaker else ''
        split = current is None or speaker != current['speaker'] or start - current['end'] >= 1
        if not split and current is not None:
            built = join_words(current['words'])
            split = len(built) >= 160 and built[-1:] in '。！？!?…'
        if split:
            current = {'start': start, 'end': end, 'speaker': speaker, 'words': [piece]}
            segments.append(current)
        else:
            current['end'] = end
            current['words'].append(piece)
    for segment in segments:
        segment['text'] = join_words(segment.pop('words'))
    segments = [segment for segment in segments if segment['text']]
    if not segments:
        raise GeminiError('Gemini 没有返回识别原文。本次不会改用千问。')
    if require_speakers and any(not segment['speaker'] for segment in segments):
        raise GeminiError('Gemini 没有返回发言人。大约 15 分钟以内的文稿需要区分发言人。本次不会改用千问。')
    return segments


def _iter_steps(payload):
    if isinstance(payload.get('steps'), list):
        yield from payload['steps']
    interaction = payload.get('interaction')
    if isinstance(interaction, dict) and isinstance(interaction.get('steps'), list):
        yield from interaction['steps']


def extract_words(payload):
    words = []
    texts = []
    for step in _iter_steps(payload):
        if not isinstance(step, dict):
            continue
        for content in step.get('content') or []:
            if not isinstance(content, dict):
                continue
            if content.get('text'):
                texts.append(str(content['text']))
            for annotation in content.get('annotations') or []:
                if isinstance(annotation, dict) and annotation.get('type') == 'word_info':
                    words.append(annotation)
    output = str(payload.get('output_text') or '').strip()
    if not output and texts:
        output = texts[0].strip()
    return words, output


def transcript_from_payload(payload, duration):
    words, output = extract_words(payload)
    require_speakers = diarize_for(duration)
    segments = segments_from_words(words, require_speakers)
    languages = []
    for word in words:
        code = str(word.get('language_code') or '').strip()
        if code and code not in languages:
            languages.append(code)
    if require_speakers:
        method = SPEAKER_METHOD
    elif any(segment.get('speaker') for segment in segments):
        method = '音频超过约 15 分钟，仍保留 Gemini 返回的发言人；原文和时间戳完整，每段时间是这一段话的起止。'
    else:
        method = NO_SPEAKER_METHOD
    return {
        'model': GEMINI_MODEL,
        'language': '、'.join(languages) if languages else '自动检测',
        'segments': segments,
        'text': output or '\n'.join(segment['text'] for segment in segments),
        'speaker_method': method,
        'diarized': require_speakers,
    }


class _RejectRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise GeminiError('Gemini 返回了意外的跳转。本次不会改用千问。')


def _opener():
    from summary_api import https_context
    return urllib.request.build_opener(
        urllib.request.HTTPSHandler(context=https_context()),
        _RejectRedirect,
        urllib.request.ProxyHandler({}),
    )


def _key_headers(url, key):
    host = (urlparse(url).hostname or '').lower()
    origin_host = (urlparse(ORIGIN).hostname or '').lower()
    if host == origin_host or host == 'generativelanguage.googleapis.com' or host.endswith('.generativelanguage.googleapis.com'):
        return {'x-goog-api-key': key}
    return {}


def _request(method, url, key, data=None, headers=None, timeout=120):
    from summary_api import _certificate_failure
    merged = {'User-Agent': 'web-video-to-word-gemini'}
    merged.update(_key_headers(url, key))
    if headers:
        merged.update(headers)
    request = urllib.request.Request(url, data=data, headers=merged, method=method)
    try:
        with _opener().open(request, timeout=timeout) as response:
            return response.status, {name.lower(): value for name, value in response.headers.items()}, response.read()
    except GeminiError:
        raise
    except urllib.error.HTTPError as error:
        body = error.read()
        return error.code, {name.lower(): value for name, value in error.headers.items()}, body
    except urllib.error.URLError as error:
        if _certificate_failure(error):
            raise GeminiError('无法验证 Gemini 的 HTTPS 证书。请检查网络没有拦截 HTTPS。本次不会改用千问。') from None
        raise GeminiError('无法连接 Gemini。请检查网络。本次不会改用千问。') from None
    except TimeoutError:
        raise GeminiError('Gemini 语音识别超时。本次不会改用千问。') from None


def _ensure_ok(status, action):
    if 200 <= status < 300:
        return
    if status in (401, 403):
        raise GeminiError(f'Gemini 语音识别失败（HTTP {status}）。请点击顶部“API接入”检查 Gemini 密钥。本次不会改用千问。')
    raise GeminiError(f'{action}失败（HTTP {status}）。本次不会改用千问。')


def _json_body(body):
    if not body:
        return {}
    try:
        data = json.loads(body.decode('utf-8'))
    except (UnicodeError, json.JSONDecodeError):
        raise GeminiError('Gemini 返回了无法读取的内容。本次不会改用千问。') from None
    if not isinstance(data, dict):
        raise GeminiError('Gemini 返回了无法读取的内容。本次不会改用千问。')
    return data


def _file_record(payload):
    record = payload.get('file') if isinstance(payload.get('file'), dict) else payload
    return record if isinstance(record, dict) else {}


def _header(headers, name):
    return str(headers.get(name.lower()) or '').strip()


def _stream_upload(url, key, path, timeout):
    import http.client
    from summary_api import https_context
    parsed = urlparse(url)
    if parsed.scheme not in ('http', 'https') or not parsed.hostname:
        raise GeminiError('Gemini 上传地址无效。本次不会改用千问。')
    port = parsed.port or (443 if parsed.scheme == 'https' else 80)
    connection = None
    try:
        if parsed.scheme == 'https':
            connection = http.client.HTTPSConnection(parsed.hostname, port, timeout=timeout, context=https_context())
        else:
            connection = http.client.HTTPConnection(parsed.hostname, port, timeout=timeout)
        target = parsed.path or '/'
        if parsed.query:
            target += '?' + parsed.query
        size = path.stat().st_size
        headers = {
            'Content-Type': 'audio/wav',
            'Content-Length': str(size),
            'X-Goog-Upload-Command': 'upload, finalize',
            'X-Goog-Upload-Offset': '0',
            'User-Agent': 'web-video-to-word-gemini',
        }
        headers.update(_key_headers(url, key))
        connection.putrequest('POST', target)
        for name, value in headers.items():
            connection.putheader(name, value)
        connection.endheaders()
        with path.open('rb') as handle:
            while True:
                chunk = handle.read(1024 * 1024)
                if not chunk:
                    break
                connection.send(chunk)
        response = connection.getresponse()
        status = response.status
        body = response.read()
    except GeminiError:
        raise
    except TimeoutError:
        raise GeminiError('Gemini 语音识别超时。本次不会改用千问。') from None
    except OSError:
        raise GeminiError('无法连接 Gemini。请检查网络。本次不会改用千问。') from None
    finally:
        if connection is not None:
            connection.close()
    _ensure_ok(status, '把音频交给 Gemini')
    return _file_record(_json_body(body))


def _wait_active(name, key):
    deadline = time.monotonic() + 180
    while True:
        status, _headers, body = _request('GET', ORIGIN + '/v1beta/' + name.lstrip('/'), key, timeout=60)
        _ensure_ok(status, 'Gemini 查询音频')
        record = _file_record(_json_body(body))
        state = str(record.get('state') or 'ACTIVE').upper()
        if state == 'ACTIVE':
            return record
        if state == 'FAILED':
            raise GeminiError('Gemini 没有接受这段音频。本次不会改用千问。')
        if time.monotonic() > deadline:
            raise GeminiError('Gemini 准备音频超时。本次不会改用千问。')
        time.sleep(POLL_SECONDS)


def upload_audio(path, key):
    path = Path(path)
    size = path.stat().st_size
    if size <= 0:
        raise GeminiError('音频是空的，没有交给 Gemini。本次不会改用千问。')
    record = None
    try:
        start = json.dumps({'file': {'display_name': 'transcription-audio'}}).encode()
        status, headers, _body = _request(
            'POST', ORIGIN + '/upload/v1beta/files', key, data=start, timeout=120,
            headers={
                'Content-Type': 'application/json',
                'X-Goog-Upload-Protocol': 'resumable',
                'X-Goog-Upload-Command': 'start',
                'X-Goog-Upload-Header-Content-Length': str(size),
                'X-Goog-Upload-Header-Content-Type': 'audio/wav',
            })
        _ensure_ok(status, '把音频交给 Gemini')
        upload_url = _header(headers, 'x-goog-upload-url')
        if not upload_url:
            raise GeminiError('Gemini 没有返回上传地址。本次不会改用千问。')
        record = _stream_upload(upload_url, key, path, timeout=max(180, int(size / 200_000) + 60))
        state = str(record.get('state') or 'ACTIVE').upper()
        if state == 'FAILED':
            raise GeminiError('Gemini 没有接受这段音频。本次不会改用千问。')
        if state != 'ACTIVE':
            if not record.get('name'):
                raise GeminiError('Gemini 没有返回音频编号。本次不会改用千问。')
            refreshed = _wait_active(record['name'], key)
            refreshed.setdefault('name', record.get('name'))
            refreshed.setdefault('uri', record.get('uri'))
            refreshed.setdefault('mimeType', record.get('mimeType') or 'audio/wav')
            record = refreshed
        if not record.get('uri'):
            raise GeminiError('Gemini 没有返回音频地址。本次不会改用千问。')
        return record
    except Exception:
        _delete_file(record, key)
        raise


def _interaction_status(payload):
    status = payload.get('status')
    if not status and isinstance(payload.get('interaction'), dict):
        status = payload['interaction'].get('status')
    return str(status or '').lower()


def _interaction_id(payload):
    ident = payload.get('id')
    if not ident and isinstance(payload.get('interaction'), dict):
        ident = payload['interaction'].get('id')
    return str(ident or '').strip()


def _interaction_url(ident):
    if ident.startswith('http://') or ident.startswith('https://'):
        return ident
    ident = ident.removeprefix('/')
    if ident.startswith('v1beta/'):
        return ORIGIN + '/' + ident
    if not ident.startswith('interactions/'):
        ident = 'interactions/' + ident
    return ORIGIN + '/v1beta/' + ident


def _delete_file(record, key):
    name = str((record or {}).get('name') or '').strip()
    if not name:
        return
    try:
        _request('DELETE', ORIGIN + '/v1beta/' + name.lstrip('/'), key, timeout=60)
    except (GeminiError, OSError, TimeoutError):
        return


def create_and_wait(uploaded, duration, key):
    mode = transcription_mode(duration)
    payload = {
        'model': GEMINI_MODEL,
        'background': True,
        'input': [{
            'type': 'audio',
            'uri': uploaded['uri'],
            'mime_type': uploaded.get('mimeType') or uploaded.get('mime_type') or 'audio/wav',
        }],
        'generation_config': {'transcription_config': {'mode': mode}},
    }
    status, _headers, body = _request(
        'POST', ORIGIN + '/v1beta/interactions', key,
        data=json.dumps(payload).encode(),
        headers={'Content-Type': 'application/json', 'Accept': 'application/json'},
        timeout=180)
    _ensure_ok(status, 'Gemini 语音识别')
    result = _json_body(body)
    deadline = time.monotonic() + min(6 * 3600, max(20 * 60, float(duration) * 2))
    while _interaction_status(result) in _PENDING:
        if time.monotonic() > deadline:
            raise GeminiError('Gemini 语音识别超时。本次不会改用千问。')
        ident = _interaction_id(result)
        if not ident:
            raise GeminiError('Gemini 没有返回识别任务编号。本次不会改用千问。')
        time.sleep(POLL_SECONDS)
        status, _headers, body = _request('GET', _interaction_url(ident), key, timeout=60)
        _ensure_ok(status, 'Gemini 语音识别')
        result = _json_body(body)
    state = _interaction_status(result)
    if state in _FAILED:
        raise GeminiError('Gemini 语音识别失败。本次不会改用千问。')
    return result


def transcribe_audio(path, duration, progress=None, environ=None):
    """Upload one audio file and return Qianwen-shaped segments. Never calls Qianwen."""
    key = require_configured(environ=environ)
    duration = float(duration)
    if duration <= 0:
        raise GeminiError('音频时长无效，没有交给 Gemini。本次不会改用千问。')
    if progress:
        progress('gemini_uploading')
    uploaded = upload_audio(Path(path), key)
    try:
        if progress:
            progress('gemini_transcribing')
        payload = create_and_wait(uploaded, duration, key)
        return transcript_from_payload(payload, duration)
    finally:
        _delete_file(uploaded, key)
