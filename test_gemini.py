"""YouTube / X routing and Gemini transcription. Mock responses only; no real key or network."""
import argparse
import hashlib
import json
import os
import subprocess
import tempfile
import threading
import unittest
import wave
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from unittest.mock import patch
from docx import Document
import app
import gemini_transcribe
import reader


SECRET = 'gemini-test-key-do-not-store'


def write_wav(path, seconds=1):
    with wave.open(str(path), 'wb') as handle:
        handle.setnchannels(1)
        handle.setsampwidth(2)
        handle.setframerate(16000)
        handle.writeframes(b'\0' * int(seconds * 16000 * 2))


def word(text, start, end, speaker=''):
    item = {'type': 'word_info', 'text': text, 'start_offset': f'{start}s', 'end_offset': f'{end}s'}
    if speaker:
        item['speaker'] = speaker
    return item


def completed_payload(words):
    return {
        'id': 'interactions/demo',
        'status': 'completed',
        'output_text': ''.join(item['text'] for item in words),
        'steps': [{'type': 'model_output', 'content': [{'type': 'text', 'text': 'transcript', 'annotations': words}]}],
    }


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, payload):
        body = payload if isinstance(payload, bytes) else payload.encode()
        self.send_response(code)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        if body:
            self.wfile.write(body)

    def _read(self):
        length = int(self.headers.get('Content-Length') or 0)
        body = self.rfile.read(length)
        path = self.path.split('?')[0]
        self.server.calls.append(path)
        self.server.keys.append(self.headers.get('x-goog-api-key'))
        return path, body

    def do_POST(self):
        path, body = self._read()
        if path == '/upload/v1beta/files':
            self.send_response(200)
            self.send_header('x-goog-upload-url', self.server.upload_url)
            self.send_header('Content-Length', '0')
            self.end_headers()
            return
        if path == '/upload/session':
            payload = {'file': {'name': 'files/demo', 'uri': 'files/demo', 'mimeType': 'audio/wav', 'state': self.server.upload_state}}
            return self._send(200, json.dumps(payload))
        if path == '/v1beta/interactions':
            self.server.interaction = json.loads(body.decode())
            if self.server.fail_status:
                leaked = self.headers.get('x-goog-api-key') or ''
                return self._send(self.server.fail_status, json.dumps({'error': {'message': 'bad ' + leaked}}))
            if self.server.pending_once:
                self.server.pending_once = False
                return self._send(200, json.dumps({'id': 'interactions/demo', 'status': 'in_progress'}))
            return self._send(200, json.dumps(self.server.completed))
        self._send(404, '{}')

    def do_GET(self):
        path, _body = self._read()
        if path == '/v1beta/files/demo':
            return self._send(200, json.dumps({'name': 'files/demo', 'uri': 'files/demo', 'mimeType': 'audio/wav', 'state': 'ACTIVE'}))
        if path.startswith('/v1beta/interactions/'):
            return self._send(200, json.dumps(self.server.completed))
        self._send(404, '{}')

    def do_DELETE(self):
        self.server.calls.append('DELETE ' + self.path.split('?')[0])
        self.server.deleted = True
        self._send(500 if self.server.delete_fails else 200, b'')

    def log_message(self, format, *args):
        return


class GeminiServer:
    def __enter__(self):
        self.httpd = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
        self.httpd.calls = []
        self.httpd.keys = []
        self.httpd.upload_url = f'http://127.0.0.1:{self.httpd.server_port}/upload/session'
        self.httpd.upload_state = 'PROCESSING'
        self.httpd.fail_status = 0
        self.httpd.pending_once = False
        self.httpd.completed = completed_payload([])
        self.httpd.deleted = False
        self.httpd.delete_fails = False
        self.httpd.interaction = None
        self.thread = threading.Thread(target=self.httpd.serve_forever, daemon=True)
        self.thread.start()
        return self.httpd

    def __exit__(self, *args):
        self.httpd.shutdown()
        self.httpd.server_close()
        self.thread.join(timeout=3)


class RoutingTests(unittest.TestCase):
    def test_youtube_and_x_select_gemini_and_other_links_stay_on_qianwen(self):
        gemini_urls = [
            'https://www.youtube.com/watch?v=abcdefghijk',
            'https://youtu.be/abcdefghijk?si=share',
            'https://m.youtube.com/shorts/abcdefghijk',
            'https://music.youtube.com/watch?v=abcdefghijk',
            'https://www.youtube-nocookie.com/embed/abcdefghijk',
            'https://x.com/someuser/status/1234567890',
            'https://www.x.com/i/status/1234567890?s=20',
            'https://twitter.com/someuser/status/1234567890',
            'https://mobile.twitter.com/someuser/status/1234567890/video/1',
        ]
        qianwen_urls = [
            'https://www.bilibili.com/video/BV1234567890',
            'https://www.douyin.com/video/1',
            'https://example.com/watch?v=abcdefghijk',
            'https://youtube.com.attacker.test/watch?v=abcdefghijk',
            'https://notyoutube.com/watch?v=abcdefghijk',
            'https://notx.com/someuser/status/1',
            'https://x.com.attacker.test/someuser/status/1',
            'local://abc123',
        ]
        for url in gemini_urls:
            self.assertEqual(gemini_transcribe.engine_for(url), 'gemini', url)
        for url in qianwen_urls:
            self.assertEqual(gemini_transcribe.engine_for(url), 'qianwen', url)
        self.assertEqual(gemini_transcribe.engine_for('https://www.youtube.com/watch?v=abcdefghijk', 'local'), 'qianwen')
        self.assertEqual(gemini_transcribe.source_site('https://twitter.com/a/status/1'), 'x')
        self.assertEqual(gemini_transcribe.source_site('https://youtu.be/abcdefghijk'), 'youtube')

    def test_enqueue_records_engine_and_missing_key_does_not_queue(self):
        import queue
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            (work / 'jobs').mkdir()
            missing = work / 'missing-gemini.json'
            env = {'GEMINI_API_KEY': '', 'GEMINI_API_CONFIG': str(missing)}
            with patch.object(app, 'WORK', work), patch.object(app, 'start_title_lookup'), patch.dict(os.environ, env, clear=False):
                with patch.object(app, 'enqueue', wraps=app.enqueue) as queued:
                    with self.assertRaises(gemini_transcribe.GeminiNotConfigured) as caught:
                        app.submit_url('https://www.youtube.com/watch?v=abcdefghijk')
                    queued.assert_not_called()
                self.assertIn('API接入', str(caught.exception))
                self.assertIn('不会改用千问', str(caught.exception))
                with self.assertRaises(gemini_transcribe.GeminiNotConfigured):
                    app.submit_url('https://x.com/someuser/status/123')
                ident = app.submit_url('https://www.bilibili.com/video/BV1234567890')
                self.assertEqual(json.loads((work / 'jobs' / ident / 'job.json').read_text())['engine'], 'qianwen')
                local = 'local://uploaded-file'
                local_id = hashlib.sha256(local.encode()).hexdigest()[:12]
                local_job = work / 'jobs' / local_id
                local_job.mkdir()
                (local_job / 'job.json').write_text(json.dumps({'url': local, 'source_kind': 'local', 'title': '本地', 'state': 'queued'}), encoding='utf-8')
                self.assertEqual(app.enqueue(local), local_id)
                self.assertEqual(json.loads((local_job / 'job.json').read_text())['engine'], 'qianwen')
                with patch.dict(os.environ, {'GEMINI_API_KEY': SECRET}, clear=False):
                    x_ident = app.submit_url('https://twitter.com/someuser/status/987654321')
                record = (work / 'jobs' / x_ident / 'job.json').read_text(encoding='utf-8')
                self.assertEqual(json.loads(record)['engine'], 'gemini')
                self.assertNotIn(SECRET, record)
            while True:
                try:
                    app.tasks.get_nowait()
                except queue.Empty:
                    break
                app.tasks.task_done()
            app.pending.clear()


class KeyStorageTests(unittest.TestCase):
    def test_key_stays_out_of_the_repository_and_responses(self):
        root = gemini_transcribe.ROOT
        gitignore = (root / '.gitignore').read_text(encoding='utf-8')
        self.assertIn('gemini-api.local.json', gitignore)
        example = json.loads((root / 'gemini-api.example.json').read_text(encoding='utf-8'))
        self.assertEqual(example['api_key'], '')
        ignored = subprocess.run(['git', 'check-ignore', 'gemini-api.local.json'], cwd=root, capture_output=True, text=True)
        self.assertEqual(ignored.returncode, 0)
        tracked = subprocess.check_output(['git', 'ls-files'], cwd=root, text=True).splitlines()
        self.assertNotIn('gemini-api.local.json', tracked)
        source = (root / 'gemini_transcribe.py').read_text(encoding='utf-8')
        self.assertNotIn('qianwen_browser', source)
        self.assertNotIn('import qianwen', source)
        self.assertNotIn('AIza', source)
        self.assertNotIn(SECRET, source)
        for name in ('app.py', 'reader.py', 'index.html', 'README.md', 'gemini-api.example.json'):
            text = (root / name).read_text(encoding='utf-8')
            self.assertNotIn(SECRET, text, name)
            self.assertNotIn('AIza', text, name)
        page = (root / 'index.html').read_text(encoding='utf-8')
        self.assertLess(page.index('id="summary-api-panel"'), page.index('id="gemini-api-key"'))
        self.assertLess(page.index('id="gemini-api-key"'), page.index('id="summary-card"'))
        self.assertLess(page.index('总结 API'), page.index('Gemini 语音识别'))
        self.assertIn('type="password"', page[page.index('id="gemini-api-key"'):page.index('id="gemini-api-key"') + 120])

    def test_save_hides_the_key_and_blank_keeps_the_saved_one(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'gemini-api.local.json'
            env = {'GEMINI_API_KEY': '', 'GEMINI_API_CONFIG': str(path)}
            with patch.dict(os.environ, env, clear=False):
                saved = gemini_transcribe.save_local_config({'api_key': SECRET})
                again = gemini_transcribe.save_local_config({'api_key': ''})
                described = gemini_transcribe.describe_config()
            blob = json.dumps(saved) + json.dumps(again) + json.dumps(described)
            self.assertNotIn(SECRET, blob)
            self.assertNotIn('api_key', blob)
            self.assertTrue(saved['has_gemini_key'])
            self.assertTrue(again['has_gemini_key'])
            self.assertEqual(json.loads(path.read_text(encoding='utf-8'))['api_key'], SECRET)
            with patch.dict(os.environ, {'GEMINI_API_KEY': 'env-gemini-key', 'GEMINI_API_CONFIG': str(path)}, clear=False):
                overridden = gemini_transcribe.describe_config()
                self.assertEqual(gemini_transcribe.load_api_key(), 'env-gemini-key')
            self.assertEqual(overridden['gemini_key_from'], 'env')
            self.assertNotIn('env-gemini-key', json.dumps(overridden))
            self.assertIn('GEMINI_API_KEY', overridden['gemini_notice'])

    def test_http_save_does_not_return_the_gemini_key(self):
        import http.client
        from io import BytesIO

        class Response(BytesIO):
            def __enter__(self):
                return self

            def __exit__(self, *args):
                self.close()

        server = ThreadingHTTPServer(('127.0.0.1', 0), app.Handler)
        port = server.server_port
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with tempfile.TemporaryDirectory() as tmp:
                summary = Path(tmp) / 'summary-api.local.json'
                gemini = Path(tmp) / 'gemini-api.local.json'
                env = {'SUMMARY_API_URL': '', 'SUMMARY_API_KEY': '', 'SUMMARY_API_MODEL': '', 'SUMMARY_API_CONFIG': str(summary),
                       'GEMINI_API_KEY': '', 'GEMINI_API_CONFIG': str(gemini)}
                payload = json.dumps({'choices': [{'message': {'content': '好'}}]}).encode()
                with patch.object(app, 'PORT', port), patch.dict(os.environ, env, clear=False), patch('urllib.request.urlopen', return_value=Response(payload)):
                    conn = http.client.HTTPConnection('127.0.0.1', port)
                    body = json.dumps({'url': 'https://saved.example/v1', 'api_key': 'summary-secret', 'model': 'demo', 'gemini_api_key': SECRET}).encode()
                    conn.request('POST', '/summary/config', body=body, headers={'Origin': f'http://127.0.0.1:{port}', 'Content-Type': 'application/json'})
                    response = conn.getresponse()
                    posted = response.read().decode()
                    conn.close()
                    self.assertEqual(response.status, 200)
                    self.assertNotIn(SECRET, posted)
                    self.assertNotIn('summary-secret', posted)
                    self.assertTrue(json.loads(posted)['has_gemini_key'])
                    conn = http.client.HTTPConnection('127.0.0.1', port)
                    conn.request('GET', '/summary/config')
                    fetched = conn.getresponse().read().decode()
                    conn.close()
                    self.assertNotIn(SECRET, fetched)
                    self.assertTrue(json.loads(fetched)['has_gemini_key'])
                    self.assertEqual(json.loads(gemini.read_text(encoding='utf-8'))['api_key'], SECRET)
                    conn = http.client.HTTPConnection('127.0.0.1', port)
                    conn.request('POST', '/summary/config', body=json.dumps({'url': '', 'api_key': '', 'model': '', 'gemini_api_key': ''}).encode(), headers={'Origin': f'http://127.0.0.1:{port}', 'Content-Type': 'application/json'})
                    skipped = json.loads(conn.getresponse().read().decode())
                    conn.close()
                    self.assertTrue(skipped['summary_skipped'])
                    self.assertTrue(skipped['has_gemini_key'])
                    self.assertNotIn(SECRET, json.dumps(skipped))
                    self.assertEqual(json.loads(gemini.read_text(encoding='utf-8'))['api_key'], SECRET)
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=3)


class TranscriptShapeTests(unittest.TestCase):
    def test_boundary_and_word_grouping(self):
        self.assertTrue(gemini_transcribe.diarize_for(15 * 60))
        self.assertFalse(gemini_transcribe.diarize_for(15 * 60 + 1))
        self.assertEqual(gemini_transcribe.transcription_mode(900)['diarization_mode'], 'speaker')
        self.assertNotIn('diarization_mode', gemini_transcribe.transcription_mode(901))
        self.assertEqual(gemini_transcribe.transcription_mode(901)['timestamp_granularities'], ['word'])
        short = gemini_transcribe.segments_from_words([
            word('今天', 0, 1, 'spk:0'), word('好', 1, 2, 'spk:0'),
            word('Hello', 2, 3, 'spk:1'), word('there', 3, 4, 'spk:1'),
        ], True)
        self.assertEqual(short[0]['speaker'], '发言人1')
        self.assertEqual(short[0]['text'], '今天好')
        self.assertEqual(short[1]['text'], 'Hello there')
        self.assertEqual(short[1]['speaker'], '发言人2')
        with self.assertRaises(gemini_transcribe.GeminiError) as missing_speaker:
            gemini_transcribe.segments_from_words([word('只有文字', 0, 1)], True)
        self.assertIn('发言人', str(missing_speaker.exception))
        self.assertIn('不会改用千问', str(missing_speaker.exception))
        with self.assertRaises(gemini_transcribe.GeminiError) as missing_time:
            gemini_transcribe.segments_from_words([{'type': 'word_info', 'text': '甲', 'speaker': 'spk:0'}], False)
        self.assertIn('时间戳', str(missing_time.exception))
        long = gemini_transcribe.segments_from_words([word('完整原文甲', 0, 2), word('完整原文乙', 1000, 1002)], False)
        self.assertEqual([item['text'] for item in long], ['完整原文甲', '完整原文乙'])
        self.assertTrue(all(item['speaker'] == '' for item in long))

    def _transcribe(self, server, duration, words):
        server.completed = completed_payload(words)
        with tempfile.TemporaryDirectory() as tmp:
            audio = Path(tmp) / 'audio.wav'
            write_wav(audio, 1)
            with patch.object(gemini_transcribe, 'ORIGIN', f'http://127.0.0.1:{server.server_port}'), patch.object(gemini_transcribe, 'POLL_SECONDS', 0), patch.dict(os.environ, {'GEMINI_API_KEY': SECRET, 'GEMINI_API_CONFIG': str(Path(tmp) / 'missing.json')}, clear=False):
                result = gemini_transcribe.transcribe_audio(audio, duration)
        return result

    def test_short_audio_requests_speakers_and_word_keeps_them(self):
        words = [word('今天', 0, 1, 'spk:0'), word('好', 1, 2, 'spk:0'), word('Hello', 2, 3, 'spk:1'), word('there', 3, 4, 'spk:1')]
        with GeminiServer() as server:
            server.pending_once = True
            result = self._transcribe(server, 120, words)
            self.assertTrue(server.deleted)
            mode = server.interaction['generation_config']['transcription_config']['mode']
            self.assertEqual(server.interaction['model'], 'gemini-transcribe-1')
            self.assertEqual(mode['type'], 'verbatim')
            self.assertEqual(mode['timestamp_granularities'], ['word'])
            self.assertEqual(mode['diarization_mode'], 'speaker')
            self.assertNotIn(SECRET, json.dumps(server.interaction))
            self.assertIn(SECRET, server.keys)
            self.assertIn('/v1beta/interactions/demo', server.calls)
        self.assertNotIn(SECRET, json.dumps(result))
        self._assert_word(result, 'https://www.youtube.com/watch?v=abcdefghijk', speakers=True)

    def test_long_audio_skips_diarization_but_keeps_text_and_timestamps(self):
        words = [word('完整原文甲', 0, 2), word('完整原文乙', 1000, 1002)]
        with GeminiServer() as server:
            result = self._transcribe(server, 15 * 60 + 1, words)
            mode = server.interaction['generation_config']['transcription_config']['mode']
            self.assertNotIn('diarization_mode', mode)
            self.assertEqual(mode['timestamp_granularities'], ['word'])
            self.assertTrue(server.deleted)
        self._assert_word(result, 'https://x.com/someuser/status/123', speakers=False)

    def test_http_failure_does_not_include_the_key(self):
        with GeminiServer() as server:
            server.upload_state = 'ACTIVE'
            server.fail_status = 500
            with tempfile.TemporaryDirectory() as tmp:
                audio = Path(tmp) / 'audio.wav'
                write_wav(audio, 1)
                with patch.object(gemini_transcribe, 'ORIGIN', f'http://127.0.0.1:{server.server_port}'), patch.dict(os.environ, {'GEMINI_API_KEY': SECRET, 'GEMINI_API_CONFIG': str(Path(tmp) / 'missing.json')}, clear=False):
                    with self.assertRaises(gemini_transcribe.GeminiError) as caught:
                        gemini_transcribe.transcribe_audio(audio, 30)
            self.assertIn('HTTP 500', str(caught.exception))
            self.assertIn('不会改用千问', str(caught.exception))
            self.assertNotIn(SECRET, str(caught.exception))
            self.assertTrue(server.deleted)

    def test_delete_failure_still_returns_the_transcript(self):
        words = [word('留下原文', 0, 2, 'spk:0')]
        with GeminiServer() as server:
            server.upload_state = 'ACTIVE'
            server.delete_fails = True
            result = self._transcribe(server, 30, words)
            self.assertTrue(server.deleted)
        self.assertEqual(result['segments'][0]['text'], '留下原文')
        self.assertEqual(result['model'], 'gemini-transcribe-1')

    def _assert_word(self, raw, url, speakers):
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp) / 'work'
            output = Path(tmp) / 'out'
            job = work / 'jobs' / 'task'
            job.mkdir(parents=True)
            reader.save_json(job / 'job.json', {'url': url, 'title': '测试标题', 'name': '测试标题', 'state': 'downloaded'})
            reader.save_json(job / 'raw-transcript.json', raw)
            with patch.object(reader, 'WORK', work), patch.object(reader, 'OUTPUT', output):
                path = reader.build_document(job, raw)
            texts = [paragraph.text for paragraph in Document(path).paragraphs]
        self.assertEqual(texts[0], url)
        self.assertIn(reader.NOTICE, texts)
        captions = [text for text in texts if text.startswith('[')]
        self.assertTrue(captions)
        self.assertTrue(all('\u2013' in text for text in captions))
        joined = '\n'.join(texts)
        for segment in raw['segments']:
            self.assertIn(segment['text'], texts)
        if speakers:
            self.assertIn('发言人1', joined)
            self.assertIn('发言人2', joined)
            self.assertTrue(any('发言人1' in text for text in captions))
            self.assertTrue(any('发言人2' in text for text in captions))
        else:
            self.assertIn('不区分发言人', joined)
            self.assertTrue(all('发言人' not in text for text in captions))
            self.assertIn('[00:00:00\u201300:00:02]', captions[0])
            self.assertIn('[00:16:40\u201300:16:42]', captions[1])


class ReaderRoutingTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        root = Path(self.temp.name)
        self.work = root / 'work'
        self.output = root / 'out'
        (self.work / 'jobs').mkdir(parents=True)
        self.addCleanup(self.temp.cleanup)
        for name, value in (('WORK', self.work), ('OUTPUT', self.output)):
            patcher = patch.object(reader, name, value)
            patcher.start()
            self.addCleanup(patcher.stop)
        self.trash = root / 'trash'
        self.trash.mkdir()
        def move_to_trash(name):
            Path(name).replace(self.trash / Path(name).name)
        trash = patch('send2trash.send2trash', side_effect=move_to_trash)
        trash.start()
        self.addCleanup(trash.stop)
        ffmpeg = patch.object(reader, 'ffmpeg', return_value='/unused')
        ffmpeg.start()
        self.addCleanup(ffmpeg.stop)
        self.config = root / 'gemini-api.local.json'
        env = patch.dict(os.environ, {'GEMINI_API_KEY': '', 'GEMINI_API_CONFIG': str(self.config)}, clear=False)
        env.start()
        self.addCleanup(env.stop)

    def place(self, url, seconds=1, **extra):
        job = self.work / 'jobs' / hashlib.sha256(url.encode()).hexdigest()[:12]
        job.mkdir(exist_ok=True)
        audio = job / 'transcription-audio.wav'
        write_wav(audio, seconds)
        meta = {'url': url, 'title': '测试标题', 'name': '测试标题', 'media': str(audio), 'audio': str(audio),
                'duration': seconds, 'state': 'downloaded'}
        meta.update(extra)
        reader.save_json(job / 'job.json', meta)
        return job, audio

    def prepare(self, url):
        reader.prepare(argparse.Namespace(url=url, cookies_browser=None, engine='qianwen'))

    def test_youtube_and_x_use_gemini_word_and_cleanup(self):
        raw = {'model': 'gemini-transcribe-1', 'speaker_method': gemini_transcribe.SPEAKER_METHOD,
               'segments': [{'start': 0, 'end': 1, 'speaker': '发言人1', 'text': '完整识别原文'}]}
        for url in ('https://www.youtube.com/watch?v=abcdefghijk', 'https://x.com/someuser/status/55'):
            with self.subTest(url=url):
                job, audio = self.place(url)
                seen = {}

                def fake(path, duration, progress=None, environ=None):
                    seen['duration'] = duration
                    seen['path'] = str(path)
                    if progress:
                        progress('gemini_uploading')
                        progress('gemini_transcribing')
                    return raw

                with patch.dict(os.environ, {'GEMINI_API_KEY': SECRET}, clear=False), patch('gemini_transcribe.transcribe_audio', side_effect=fake), patch('qianwen_browser.export_with_retry') as qwen:
                    self.prepare(url)
                qwen.assert_not_called()
                saved = json.loads((job / 'job.json').read_text(encoding='utf-8'))
                self.assertEqual(saved['state'], 'completed')
                self.assertEqual(saved['engine'], 'gemini')
                self.assertEqual(saved['model'], 'gemini-transcribe-1')
                self.assertEqual(seen['duration'], 1)
                self.assertNotIn(SECRET, json.dumps(saved))
                texts = [paragraph.text for paragraph in Document(saved['document']).paragraphs]
                self.assertEqual(texts[0], url)
                self.assertIn(reader.NOTICE, texts)
                self.assertIn('[00:00:00\u201300:00:01] 发言人1', texts)
                self.assertIn('完整识别原文', texts)
                self.assertFalse(audio.exists())
                self.assertTrue((self.trash / audio.name).exists())
                self.assertTrue(saved['temporary_files_removed'])

    def test_other_link_and_local_file_still_use_qianwen(self):
        qwen_raw = {'model': 'qianwen-web', 'segments': [{'start': 0, 'end': 1, 'speaker': '发言人 1', 'text': '千问原文'}]}
        cases = [
            ('https://www.bilibili.com/video/BV1234567890', {}),
            ('local://abc', {'source_kind': 'local', 'source_label': '本地上传文件：youtube.com-采访.wav'}),
        ]
        for url, extra in cases:
            with self.subTest(url=url):
                job, _audio = self.place(url, **extra)
                with patch('qianwen_browser.export_with_retry', return_value=qwen_raw) as qwen, patch('gemini_transcribe.transcribe_audio') as gemini:
                    self.prepare(url)
                qwen.assert_called_once()
                gemini.assert_not_called()
                saved = json.loads((job / 'job.json').read_text(encoding='utf-8'))
                self.assertEqual(saved['engine'], 'qianwen')
                self.assertEqual(saved['state'], 'completed')

    def test_missing_gemini_key_fails_without_qianwen(self):
        url = 'https://youtu.be/abcdefghijk'
        job, audio = self.place(url)
        reader.save_json(job / 'raw-transcript.json', {'model': 'qianwen-web', 'segments': [{'start': 0, 'end': 1, 'speaker': '发言人 1', 'text': '不该沿用千问'}]})
        with patch('qianwen_browser.export_with_retry') as qwen, patch('gemini_transcribe.transcribe_audio') as gemini:
            with self.assertRaises(gemini_transcribe.GeminiNotConfigured):
                self.prepare(url)
        qwen.assert_not_called()
        gemini.assert_not_called()
        saved = json.loads((job / 'job.json').read_text(encoding='utf-8'))
        self.assertEqual(saved['state'], 'failed')
        self.assertIn('API接入', saved['error'])
        self.assertIn('不会改用千问', saved['error'])
        self.assertTrue(audio.exists())
        self.assertFalse(list(self.output.glob('*.docx')))

    def test_gemini_call_failure_fails_without_qianwen(self):
        url = 'https://twitter.com/someuser/status/123'
        job, audio = self.place(url)
        with patch.dict(os.environ, {'GEMINI_API_KEY': SECRET}, clear=False), patch('qianwen_browser.export_with_retry') as qwen, patch('gemini_transcribe.transcribe_audio', side_effect=gemini_transcribe.GeminiError('Gemini 语音识别失败（HTTP 503）。本次不会改用千问。')):
            with self.assertRaises(gemini_transcribe.GeminiError):
                self.prepare(url)
        qwen.assert_not_called()
        saved = json.loads((job / 'job.json').read_text(encoding='utf-8'))
        self.assertEqual(saved['state'], 'failed')
        self.assertIn('HTTP 503', saved['error'])
        self.assertIn('不会改用千问', saved['error'])
        self.assertNotIn(SECRET, saved['error'])
        self.assertNotIn(SECRET, json.dumps(saved))
        self.assertTrue(audio.exists())
        self.assertFalse(list(self.output.glob('*.docx')))


if __name__ == '__main__':
    unittest.main()
