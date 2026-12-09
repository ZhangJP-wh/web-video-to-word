"""快速总结的唯一出口。厂长接入 API 时，优先只改配置；请求形状不同时再改本文件。

配置优先级：
1. 环境变量 SUMMARY_API_URL、SUMMARY_API_KEY、SUMMARY_API_MODEL
2. 本地文件 summary-api.local.json（已加入 .gitignore，不要提交）
   可从 summary-api.example.json 复制。可用 SUMMARY_API_CONFIG 指向别的路径。

未配置地址时，summarize_document 抛出 SummaryNotConfigured，提示「还没有配置 API」。

默认请求是常见的对话补全接口：
POST {url}
Authorization: Bearer {api_key}    （没有密钥时不发送）
{"model": "...", "messages": [{"role":"system","content":提示词}, {"role":"user","content":文稿}]}

提示词在 summary_prompt.txt，可直接改，不必改代码。
返回优先取 choices[0].message.content，并要求它是 Markdown。
如果服务的请求或返回形状不同，只改 request_summary 和 parse_summary。
"""
import json
import os
import re
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent


class SummaryError(ValueError):
    """Shown to the user. Never include the API key or response secrets."""

    def __init__(self, message, api_failed=True):
        super().__init__(message)
        self.api_failed = api_failed


class SummaryNotConfigured(SummaryError):
    def __init__(self):
        super().__init__('还没有配置 API')


def config_path(environ=None):
    environ = os.environ if environ is None else environ
    override = str(environ.get('SUMMARY_API_CONFIG') or '').strip()
    if override:
        return Path(override)
    return ROOT / 'summary-api.local.json'


def load_config(environ=None, path=None):
    environ = os.environ if environ is None else environ
    file_path = config_path(environ) if path is None else Path(path)
    file_cfg = {}
    if file_path.is_file():
        try:
            loaded = json.loads(file_path.read_text(encoding='utf-8'))
        except (OSError, json.JSONDecodeError):
            raise SummaryError('总结 API 配置文件无法读取，请检查 summary-api.local.json') from None
        if not isinstance(loaded, dict):
            raise SummaryError('总结 API 配置文件必须是 JSON 对象')
        file_cfg = loaded

    def pick(env_name, file_key):
        env_value = str(environ.get(env_name) or '').strip()
        if env_value:
            return env_value
        value = file_cfg.get(file_key, '')
        return str(value).strip() if value is not None else ''

    return {'url': pick('SUMMARY_API_URL', 'url'), 'api_key': pick('SUMMARY_API_KEY', 'api_key'),
            'model': pick('SUMMARY_API_MODEL', 'model')}


def _read_file_config(file_path):
    if not file_path.is_file():
        return {}
    try:
        loaded = json.loads(file_path.read_text(encoding='utf-8'))
    except (OSError, json.JSONDecodeError):
        raise SummaryError('总结 API 配置文件无法读取，请检查 summary-api.local.json') from None
    if not isinstance(loaded, dict):
        raise SummaryError('总结 API 配置文件必须是 JSON 对象')
    return loaded


def _field_source(environ, file_cfg, env_name, file_key):
    if str(environ.get(env_name) or '').strip():
        return 'env'
    if str(file_cfg.get(file_key) or '').strip():
        return 'file'
    return 'none'


def describe_config(environ=None, path=None):
    """页面用的配置状态。不返回密钥本身。"""
    environ = os.environ if environ is None else environ
    file_path = config_path(environ) if path is None else Path(path)
    file_cfg = _read_file_config(file_path)
    url_from = _field_source(environ, file_cfg, 'SUMMARY_API_URL', 'url')
    key_from = _field_source(environ, file_cfg, 'SUMMARY_API_KEY', 'api_key')
    model_from = _field_source(environ, file_cfg, 'SUMMARY_API_MODEL', 'model')
    notices = []
    if url_from == 'env':
        notices.append('地址当前以环境变量 SUMMARY_API_URL 为准，本页保存的地址暂不生效。去掉该环境变量后，才会改用这里保存的地址。')
    if key_from == 'env':
        notices.append('密钥当前以环境变量 SUMMARY_API_KEY 为准，本页保存的密钥暂不生效。去掉该环境变量后，才会改用这里保存的密钥。')
    if model_from == 'env':
        notices.append('模型当前以环境变量 SUMMARY_API_MODEL 为准，本页保存的模型暂不生效。去掉该环境变量后，才会改用这里保存的模型。')
    effective = load_config(environ=environ, path=file_path)
    return {
        'file_url': str(file_cfg.get('url') or '').strip(),
        'file_model': str(file_cfg.get('model') or '').strip(),
        'has_file_key': bool(str(file_cfg.get('api_key') or '').strip()),
        'configured': bool(effective['url']),
        'url_from': url_from,
        'key_from': key_from,
        'model_from': model_from,
        'notice': ''.join(notices),
    }


def save_local_config(fields, environ=None, path=None):
    """把页面填写的三项写入本地配置。空密钥表示不改已保存的密钥。"""
    environ = os.environ if environ is None else environ
    file_path = config_path(environ) if path is None else Path(path)
    existing = _read_file_config(file_path)
    url = str(fields.get('url') or '').strip()
    model = str(fields.get('model') or '').strip()
    if url:
        from urllib.parse import urlparse
        parsed = urlparse(url)
        if parsed.scheme not in ('http', 'https') or not parsed.netloc:
            raise SummaryError('总结 API 地址需要是完整的 HTTP 或 HTTPS 链接')
    typed_key = fields.get('api_key')
    if fields.get('clear_key') and not (isinstance(typed_key, str) and typed_key.strip()):
        stored_key = ''
    elif isinstance(typed_key, str) and typed_key.strip():
        stored_key = typed_key.strip()
    else:
        stored_key = str(existing.get('api_key') or '')
    data = {
        'url': url,
        'api_key': stored_key,
        'model': model,
        '说明': '本文件由总结页保存，已在 .gitignore 中，不要提交到 Git。环境变量 SUMMARY_API_URL、SUMMARY_API_KEY、SUMMARY_API_MODEL 优先于这里的值。',
    }
    file_path.parent.mkdir(parents=True, exist_ok=True)
    temporary = file_path.with_name(file_path.name + '.tmp')
    temporary.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    temporary.replace(file_path)
    described = describe_config(environ=environ, path=file_path)
    described['saved'] = True
    return described


def load_prompt():
    path = ROOT / 'summary_prompt.txt'
    try:
        text = path.read_text(encoding='utf-8').strip()
    except OSError:
        raise SummaryError('找不到总结提示词 summary_prompt.txt') from None
    if not text:
        raise SummaryError('总结提示词是空的')
    return text


def document_plaintext(path):
    from docx import Document
    document = Document(path)
    lines = [paragraph.text.strip() for paragraph in document.paragraphs if paragraph.text.strip()]
    return '\n\n'.join(lines)


def unwrap_markdown_fence(text):
    stripped = text.strip()
    match = re.fullmatch(r'```(?:markdown|md)?\s*\n(.*)\n```', stripped, re.DOTALL | re.IGNORECASE)
    return match.group(1).strip() if match else stripped


def parse_summary(raw):
    """取出 Markdown。兼容对话补全响应，也接受直接返回的 Markdown 文本。"""
    raw = raw.strip()
    if not raw:
        raise SummaryError('总结服务没有返回内容')
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        return unwrap_markdown_fence(raw)
    if isinstance(data, dict):
        choices = data.get('choices')
        if isinstance(choices, list) and choices and isinstance(choices[0], dict):
            message = choices[0].get('message') or {}
            content = message.get('content') if isinstance(message, dict) else None
            text = _content_text(content)
            if text:
                return unwrap_markdown_fence(text)
        for key in ('markdown', 'summary', 'content', 'text'):
            text = _content_text(data.get(key))
            if text:
                return unwrap_markdown_fence(text)
    raise SummaryError('总结服务返回了内容，但没有找到 Markdown 正文。请让 API 返回 choices[0].message.content，或只改 parse_summary。')


def _content_text(content):
    if isinstance(content, str) and content.strip():
        return content.strip()
    if isinstance(content, list):
        parts = []
        for item in content:
            if isinstance(item, str) and item.strip():
                parts.append(item.strip())
            elif isinstance(item, dict) and isinstance(item.get('text'), str) and item['text'].strip():
                parts.append(item['text'].strip())
        if parts:
            return '\n'.join(parts)
    return ''


def _extra_ca_files():
    """System CA bundles that python.org builds often do not load by default."""
    candidates = [
        os.environ.get('SSL_CERT_FILE', ''),
        '/etc/ssl/cert.pem',
        '/private/etc/ssl/cert.pem',
        '/etc/ssl/certs/ca-certificates.crt',
        '/etc/pki/tls/certs/ca-bundle.crt',
        '/etc/pki/ca-trust/extracted/pem/tls-ca-bundle.pem',
    ]
    found = []
    for candidate in candidates:
        if candidate and candidate not in found and Path(candidate).is_file():
            found.append(candidate)
    return found


def https_context():
    """Verify HTTPS with certifi plus the system store or CA file. Never disable verification.

    python.org Python on Mac often has an empty OpenSSL cert directory, so the default
    context has no CA certificates and every HTTPS call fails. Windows already loads the
    system certificate store in create_default_context; certifi covers the public roots
    on both systems.
    """
    import ssl
    import certifi
    context = ssl.create_default_context()
    context.load_verify_locations(cafile=certifi.where())
    for path in _extra_ca_files():
        try:
            context.load_verify_locations(cafile=path)
        except (OSError, ssl.SSLError):
            continue
    context.verify_mode = ssl.CERT_REQUIRED
    context.check_hostname = True
    return context


def _certificate_failure(error):
    import ssl
    reason = getattr(error, 'reason', error)
    if isinstance(reason, ssl.SSLError):
        return True
    return 'CERTIFICATE_VERIFY_FAILED' in str(reason)


def _validate_service_url(url):
    from urllib.parse import urlparse
    parsed = urlparse(url)
    if parsed.scheme not in ('http', 'https') or not parsed.netloc:
        raise SummaryError('总结 API 地址需要是完整的 HTTP 或 HTTPS 链接', api_failed=True)


def _post_chat(config, messages, max_tokens=None):
    """Send one chat request. The API key is only placed in the Authorization header."""
    _validate_service_url(config['url'])
    payload = {'messages': messages}
    if config.get('model'):
        payload['model'] = config['model']
    if max_tokens:
        payload['max_tokens'] = max_tokens
    headers = {'Content-Type': 'application/json', 'Accept': 'application/json', 'User-Agent': 'web-video-to-word-summary'}
    if config.get('api_key'):
        headers['Authorization'] = 'Bearer ' + config['api_key']
    body = json.dumps(payload, ensure_ascii=False).encode()
    request = urllib.request.Request(config['url'], data=body, headers=headers, method='POST')
    try:
        with urllib.request.urlopen(request, timeout=30 if max_tokens else 180, context=https_context()) as response:
            raw = response.read().decode('utf-8')
    except urllib.error.HTTPError as error:
        raise SummaryError(f'总结服务返回错误（HTTP {error.code}）。请检查 API 地址、密钥和返回格式。') from None
    except urllib.error.URLError as error:
        if _certificate_failure(error):
            raise SummaryError('无法验证总结服务的 HTTPS 证书。请检查 API 地址，或确认网络没有拦截 HTTPS。') from None
        raise SummaryError('无法连接总结服务。请检查 API 地址和网络。') from None
    except TimeoutError:
        raise SummaryError('总结服务超时。请稍后重试。') from None
    return parse_summary(raw)


def request_summary(config, prompt, document_text, document_name):
    """唯一的文稿总结调用。换 API 时改 _post_chat 即可。"""
    return _post_chat(config, [
        {'role': 'system', 'content': prompt},
        {'role': 'user', 'content': f'文件名：{document_name}\n\n{document_text}'},
    ])


def probe_summary_api(environ=None, path=None):
    """One short request to see whether the saved API answers. Not a document summary."""
    config = load_config(environ=environ, path=path)
    if not config['url']:
        raise SummaryNotConfigured()
    text = _post_chat(config, [{'role': 'user', 'content': '请只回复：好'}], max_tokens=1)
    if not str(text).strip():
        raise SummaryError('总结服务没有返回内容')
    return {'ok': True}


def summarize_document(path, environ=None, config_file=None):
    config = load_config(environ=environ, path=config_file)
    if not config['url']:
        raise SummaryNotConfigured()
    text = document_plaintext(path)
    if not text.strip():
        raise SummaryError('Word 文稿是空的，无法总结', api_failed=False)
    return request_summary(config, load_prompt(), text, Path(path).name)


def markdown_to_html(markdown):
    """把总结 Markdown 转成不含原始 HTML 的标题、段落和列表。"""
    import html as html_lib
    lines = markdown.replace('\r\n', '\n').replace('\r', '\n').split('\n')
    parts = []
    paragraph = []

    def inline(text):
        escaped = html_lib.escape(text)
        escaped = re.sub(r'`([^`]+)`', r'<code>\1</code>', escaped)
        escaped = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', escaped)
        escaped = re.sub(r'__([^_]+)__', r'<strong>\1</strong>', escaped)
        escaped = re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)', r'<em>\1</em>', escaped)
        return escaped

    def flush_paragraph():
        if paragraph:
            parts.append('<p>' + inline(' '.join(paragraph)) + '</p>')
            paragraph.clear()

    index = 0
    while index < len(lines):
        line = lines[index]
        if not line.strip():
            flush_paragraph()
            index += 1
            continue
        if line.strip().startswith('```'):
            flush_paragraph()
            index += 1
            code = []
            while index < len(lines) and not lines[index].strip().startswith('```'):
                code.append(html_lib.escape(lines[index]))
                index += 1
            if index < len(lines):
                index += 1
            parts.append('<pre><code>' + '\n'.join(code) + '</code></pre>')
            continue
        heading = re.match(r'(#{1,6})\s+(.*)$', line.strip())
        if heading:
            flush_paragraph()
            level = len(heading.group(1))
            parts.append(f'<h{level}>{inline(heading.group(2).strip())}</h{level}>')
            index += 1
            continue
        if re.match(r'\d+[.)]\s+\S', line.strip()) or re.match(r'[-*+]\s+\S', line.strip()):
            flush_paragraph()
            ordered = bool(re.match(r'\d+[.)]\s+\S', line.strip()))
            tag = 'ol' if ordered else 'ul'
            items = []
            pattern = r'\d+[.)]\s+(.*)$' if ordered else r'[-*+]\s+(.*)$'
            while index < len(lines):
                matched = re.match(pattern, lines[index].strip())
                if not matched:
                    break
                items.append('<li>' + inline(matched.group(1).strip()) + '</li>')
                index += 1
            parts.append(f'<{tag}>{"".join(items)}</{tag}>')
            continue
        paragraph.append(line.strip())
        index += 1
    flush_paragraph()
    return ''.join(parts)
