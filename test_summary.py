"""Quick summary API, saving, and the not-configured message. No real network or secrets."""
import json
import os
import tempfile
import threading
import unittest
import urllib.error
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from unittest.mock import patch
from docx import Document
import app
import summary_api


CLEAN_ENV = {'SUMMARY_API_URL': '', 'SUMMARY_API_KEY': '', 'SUMMARY_API_MODEL': '', 'SUMMARY_API_CONFIG': ''}


def write_docx(path, paragraphs):
    document = Document()
    for text in paragraphs:
        document.add_paragraph(text)
    document.save(path)


class PromptAndConfigTests(unittest.TestCase):
    def test_prompt_requires_complete_outline_markdown(self):
        text = summary_api.load_prompt()
        self.assertIn('信息完整', text)
        self.assertIn('不遗漏', text)
        self.assertIn('提纲', text)
        self.assertIn('Markdown', text)

    def test_example_config_has_no_secret_and_is_not_active(self):
        example = json.loads((summary_api.ROOT / 'summary-api.example.json').read_text(encoding='utf-8'))
        self.assertEqual(example['url'], '')
        self.assertEqual(example['api_key'], '')
        source = (summary_api.ROOT / 'summary_api.py').read_text(encoding='utf-8')
        self.assertNotIn('sk-', source)
        self.assertNotRegex(source, r'api_key\s*=\s*[\'\"][^\'\"]+[\'\"]')
        gitignore = (summary_api.ROOT / '.gitignore').read_text(encoding='utf-8')
        self.assertIn('summary-api.local.json', gitignore)

    def test_missing_config_raises_clear_message(self):
        with tempfile.TemporaryDirectory() as tmp:
            missing = Path(tmp) / 'missing.json'
            with patch.dict(os.environ, {**CLEAN_ENV, 'SUMMARY_API_CONFIG': str(missing)}, clear=False):
                with self.assertRaises(summary_api.SummaryNotConfigured) as caught:
                    summary_api.summarize_document(Path(tmp) / 'unused.docx')
        self.assertEqual(str(caught.exception), '还没有配置 API')

    def test_environment_overrides_local_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'summary-api.local.json'
            path.write_text(json.dumps({'url': 'https://file.example/v1', 'api_key': 'file-key', 'model': 'file-model'}), encoding='utf-8')
            with patch.dict(os.environ, {'SUMMARY_API_URL': 'https://env.example/v1', 'SUMMARY_API_KEY': '', 'SUMMARY_API_MODEL': ''}, clear=False):
                config = summary_api.load_config(path=path)
            self.assertEqual(config['url'], 'https://env.example/v1')
            self.assertEqual(config['api_key'], 'file-key')
            self.assertEqual(config['model'], 'file-model')


class SummaryRequestTests(unittest.TestCase):
    def test_posts_prompt_and_document_and_hides_key_on_failure(self):
        secret = 'secret-key-do-not-leak'
        seen = {}

        class Handler(BaseHTTPRequestHandler):
            def do_POST(self):
                length = int(self.headers.get('Content-Length', '0'))
                seen['auth'] = self.headers.get('Authorization')
                seen['body'] = json.loads(self.rfile.read(length).decode())
                if self.path == '/fail':
                    payload = secret.encode()
                    self.send_response(500)
                else:
                    payload = json.dumps({'choices': [{'message': {'content': '```markdown\n## 提纲\n\n1. 保留要点\n```'}}]}).encode()
                    self.send_response(200)
                self.send_header('Content-Length', str(len(payload)))
                self.end_headers()
                self.wfile.write(payload)

            def log_message(self, format, *args):
                return

        server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with tempfile.TemporaryDirectory() as tmp:
                doc = Path(tmp) / '12 - 示例文稿.docx'
                write_docx(doc, ['https://example.com/video', '示例标题', '发言里提到数字 42 和结论。'])
                url = f'http://127.0.0.1:{server.server_port}/ok'
                config = {'url': url, 'api_key': secret, 'model': 'demo-model'}
                markdown = summary_api.request_summary(config, summary_api.load_prompt(), summary_api.document_plaintext(doc), doc.name)
                self.assertEqual(markdown, '## 提纲\n\n1. 保留要点')
                self.assertEqual(seen['auth'], 'Bearer ' + secret)
                self.assertIn('信息完整', seen['body']['messages'][0]['content'])
                self.assertIn('Markdown', seen['body']['messages'][0]['content'])
                self.assertIn('发言里提到数字 42', seen['body']['messages'][1]['content'])
                self.assertEqual(seen['body']['model'], 'demo-model')
                self.assertNotIn(secret, json.dumps(seen['body']))
                config['url'] = f'http://127.0.0.1:{server.server_port}/fail'
                with self.assertRaises(summary_api.SummaryError) as caught:
                    summary_api.request_summary(config, '提示词', '正文', doc.name)
                self.assertNotIn(secret, str(caught.exception))
                self.assertIn('HTTP 500', str(caught.exception))
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=3)


class MarkdownRenderTests(unittest.TestCase):
    def test_renders_headings_and_lists_without_raw_html(self):
        html = summary_api.markdown_to_html('## 提纲\n\n1. 第一点 **重点**\n2. 第二点\n\n- 补充\n\n<script>alert(1)</script>')
        self.assertIn('<h2>提纲</h2>', html)
        self.assertIn('<ol><li>第一点 <strong>重点</strong></li><li>第二点</li></ol>', html)
        self.assertIn('<ul><li>补充</li></ul>', html)
        self.assertIn('&lt;script&gt;', html)
        self.assertNotIn('<script>', html)


class SummaryEndpointTests(unittest.TestCase):
    def fixture(self, root, state='completed', with_document=True):
        job = root / 'work/jobs/123456abcdef'
        job.mkdir(parents=True)
        output = root / 'downloads'
        output.mkdir()
        path = output / '12 - 示例文稿.docx'
        if with_document:
            write_docx(path, ['https://example.com/video', '示例标题', app.NOTICE, '需要被总结的正文。'])
        (job / 'job.json').write_text(json.dumps({'state': state, 'document': str(path), 'url': 'https://example.com/video', 'created_at': 1}), encoding='utf-8')
        return job, output, path

    def test_unconfigured_click_returns_message_and_writes_nothing(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            job, output, path = self.fixture(root)
            missing = root / 'missing.json'
            with patch.object(app, 'WORK', root / 'work'), patch.object(app, 'OUTPUT', output), patch.dict(os.environ, {**CLEAN_ENV, 'SUMMARY_API_CONFIG': str(missing)}, clear=False):
                with self.assertRaises(summary_api.SummaryNotConfigured):
                    app.summarize_job(job.name)
            self.assertFalse((output / '12 - 示例文稿.md').exists())
            self.assertTrue(path.is_file())

    def test_saves_same_name_markdown_beside_word(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            job, output, path = self.fixture(root)
            with patch.object(app, 'WORK', root / 'work'), patch.object(app, 'OUTPUT', output), patch('summary_api.summarize_document', return_value='## 示例提纲\n\n1. 正文要点') as generate:
                result = app.summarize_job(job.name)
            saved = output / '12 - 示例文稿.md'
            self.assertTrue(result['saved'])
            self.assertFalse(result['from_file'])
            generate.assert_called_once()
            self.assertEqual(result['filename'], saved.name)
            self.assertEqual(saved.read_text(encoding='utf-8'), '## 示例提纲\n\n1. 正文要点\n')
            self.assertIn('<h2>示例提纲</h2>', result['html'])
            self.assertIn('<ol><li>正文要点</li></ol>', result['html'])
            self.assertNotIn('## 示例提纲', result['html'])

    def test_existing_markdown_skips_the_api_and_keeps_the_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            job, output, path = self.fixture(root)
            saved = output / '12 - 示例文稿.md'
            saved.write_text('## 已经保存\n\n1. 不要重算\n', encoding='utf-8')
            job_before = (job / 'job.json').read_text(encoding='utf-8')
            config = root / 'summary-api.local.json'
            config.write_text(json.dumps({'url': 'https://saved.example/v1', 'api_key': 'do-not-touch', 'model': 'demo'}), encoding='utf-8')
            with patch.object(app, 'WORK', root / 'work'), patch.object(app, 'OUTPUT', output), patch.dict(os.environ, {**CLEAN_ENV, 'SUMMARY_API_CONFIG': str(config)}, clear=False), patch('summary_api.summarize_document', side_effect=AssertionError('API should not be called')):
                result = app.summarize_job(job.name)
            self.assertTrue(result['from_file'])
            self.assertTrue(result['saved'])
            self.assertEqual(result['markdown'], '## 已经保存\n\n1. 不要重算\n')
            self.assertIn('<h2>已经保存</h2>', result['html'])
            self.assertEqual(saved.read_text(encoding='utf-8'), '## 已经保存\n\n1. 不要重算\n')
            self.assertEqual((job / 'job.json').read_text(encoding='utf-8'), job_before)
            self.assertEqual(config.read_text(encoding='utf-8'), json.dumps({'url': 'https://saved.example/v1', 'api_key': 'do-not-touch', 'model': 'demo'}))
            self.assertNotIn('do-not-touch', json.dumps(result))

    def test_missing_markdown_calls_the_api(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            job, output, path = self.fixture(root)
            with patch.object(app, 'WORK', root / 'work'), patch.object(app, 'OUTPUT', output), patch('summary_api.summarize_document', return_value='## 新总结\n\n1. 要点') as generate:
                result = app.summarize_job(job.name)
            generate.assert_called_once()
            self.assertFalse(result['from_file'])
            self.assertEqual((output / '12 - 示例文稿.md').read_text(encoding='utf-8'), '## 新总结\n\n1. 要点\n')

    def test_empty_markdown_calls_the_api(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            job, output, path = self.fixture(root)
            saved = output / '12 - 示例文稿.md'
            for blank in ('', ' \n\t\n'):
                saved.write_text(blank, encoding='utf-8')
                with patch.object(app, 'WORK', root / 'work'), patch.object(app, 'OUTPUT', output), patch('summary_api.summarize_document', return_value='## 补上的总结\n\n1. 要点') as generate:
                    result = app.summarize_job(job.name)
                generate.assert_called_once()
                self.assertFalse(result['from_file'])
                self.assertEqual(saved.read_text(encoding='utf-8'), '## 补上的总结\n\n1. 要点\n')

    def test_forced_resummary_replaces_the_saved_markdown(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            job, output, path = self.fixture(root)
            saved = output / '12 - 示例文稿.md'
            saved.write_text('## 旧总结\n\n1. 旧要点\n', encoding='utf-8')
            job_before = (job / 'job.json').read_text(encoding='utf-8')
            config = root / 'summary-api.local.json'
            config_text = json.dumps({'url': 'https://saved.example/v1', 'api_key': 'do-not-touch', 'model': 'demo'})
            config.write_text(config_text, encoding='utf-8')
            with patch.object(app, 'WORK', root / 'work'), patch.object(app, 'OUTPUT', output), patch.dict(os.environ, {**CLEAN_ENV, 'SUMMARY_API_CONFIG': str(config)}, clear=False), patch('summary_api.summarize_document', return_value='## 新总结\n\n1. 新要点') as generate:
                reused = app.summarize_job(job.name)
                replaced = app.summarize_job(job.name, force=True)
            self.assertTrue(reused['from_file'])
            self.assertEqual(reused['markdown'], '## 旧总结\n\n1. 旧要点\n')
            generate.assert_called_once()
            self.assertFalse(replaced['from_file'])
            self.assertIn('<h2>新总结</h2>', replaced['html'])
            self.assertEqual(saved.read_text(encoding='utf-8'), '## 新总结\n\n1. 新要点\n')
            self.assertEqual((job / 'job.json').read_text(encoding='utf-8'), job_before)
            self.assertEqual(config.read_text(encoding='utf-8'), config_text)
            self.assertNotIn('do-not-touch', json.dumps(replaced))

    def test_failed_forced_resummary_leaves_the_old_markdown(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            job, output, path = self.fixture(root)
            saved = output / '12 - 示例文稿.md'
            original = '## 旧总结\n\n1. 旧要点\n'
            saved.write_text(original, encoding='utf-8')
            job_before = (job / 'job.json').read_text(encoding='utf-8')
            with patch.object(app, 'WORK', root / 'work'), patch.object(app, 'OUTPUT', output), patch('summary_api.summarize_document', side_effect=summary_api.SummaryError('无法连接总结服务。请检查 API 地址和网络。')):
                with self.assertRaises(summary_api.SummaryError) as error:
                    app.summarize_job(job.name, force=True)
            self.assertTrue(error.exception.api_failed)
            self.assertEqual(saved.read_text(encoding='utf-8'), original)
            self.assertFalse(saved.with_name(saved.name + '.partial').exists())
            self.assertEqual((job / 'job.json').read_text(encoding='utf-8'), job_before)

    def test_job_list_reports_a_saved_summary_without_rewriting_the_record(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            job, output, path = self.fixture(root)
            saved = output / '12 - 示例文稿.md'
            job_before = (job / 'job.json').read_text(encoding='utf-8')
            with patch.object(app, 'WORK', root / 'work'), patch.object(app, 'OUTPUT', output):
                missing = app.list_jobs()
                self.assertEqual(len(missing), 1)
                self.assertFalse(missing[0]['has_summary'])
                saved.write_text(' \n\t', encoding='utf-8')
                blank = app.list_jobs()
                self.assertFalse(blank[0]['has_summary'])
                saved.write_text('## 已经保存\n\n1. 要点\n', encoding='utf-8')
                ready = app.list_jobs()
            self.assertTrue(ready[0]['has_summary'])
            self.assertTrue(ready[0]['has_document'])
            self.assertEqual((job / 'job.json').read_text(encoding='utf-8'), job_before)
            self.assertNotIn('has_summary', job_before)

    def test_missing_word_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            job, output, path = self.fixture(root, with_document=False)
            with patch.object(app, 'WORK', root / 'work'), patch.object(app, 'OUTPUT', output):
                with self.assertRaises(ValueError):
                    app.summarize_job(job.name)

    def test_http_not_configured_and_success(self):
        import http.client
        from http.server import ThreadingHTTPServer
        server = ThreadingHTTPServer(('127.0.0.1', 0), app.Handler)
        port = server.server_port
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                job, output, path = self.fixture(root)
                missing = root / 'missing.json'
                with patch.object(app, 'WORK', root / 'work'), patch.object(app, 'OUTPUT', output), patch.object(app, 'PORT', port), patch.dict(os.environ, {**CLEAN_ENV, 'SUMMARY_API_CONFIG': str(missing)}, clear=False):
                    conn = http.client.HTTPConnection('127.0.0.1', port)
                    conn.request('POST', f'/summary/{job.name}', body=b'{}', headers={'Origin': f'http://127.0.0.1:{port}', 'Content-Type': 'application/json'})
                    response = conn.getresponse()
                    payload = json.loads(response.read())
                    conn.close()
                    self.assertEqual(response.status, 400)
                    self.assertEqual(payload['error'], '还没有配置 API')
                    self.assertFalse((output / '12 - 示例文稿.md').exists())
                    with patch('summary_api.summarize_document', side_effect=['## 已完成\n\n1. 要点', '## 重新总结\n\n1. 新要点']) as generate:
                        conn = http.client.HTTPConnection('127.0.0.1', port)
                        conn.request('POST', f'/summary/{job.name}', body=b'{}', headers={'Origin': f'http://127.0.0.1:{port}', 'Content-Type': 'application/json'})
                        response = conn.getresponse()
                        payload = json.loads(response.read())
                        conn.close()
                        self.assertEqual(response.status, 200)
                        self.assertFalse(payload['from_file'])
                        conn = http.client.HTTPConnection('127.0.0.1', port)
                        conn.request('POST', f'/summary/{job.name}', body=b'{}', headers={'Origin': f'http://127.0.0.1:{port}', 'Content-Type': 'application/json'})
                        reused = json.loads(conn.getresponse().read())
                        conn.close()
                        self.assertTrue(reused['from_file'])
                        self.assertEqual(generate.call_count, 1)
                        conn = http.client.HTTPConnection('127.0.0.1', port)
                        conn.request('POST', f'/summary/{job.name}', body=json.dumps({'force': True}).encode(), headers={'Origin': f'http://127.0.0.1:{port}', 'Content-Type': 'application/json'})
                        replaced = json.loads(conn.getresponse().read())
                        conn.close()
                    self.assertEqual(generate.call_count, 2)
                    self.assertFalse(replaced['from_file'])
                    self.assertEqual((output / '12 - 示例文稿.md').read_text(encoding='utf-8'), '## 重新总结\n\n1. 新要点\n')
                    self.assertTrue(payload['saved'])
                    self.assertEqual(payload['markdown'], '## 已完成\n\n1. 要点')
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=3)


class SummaryConfigFormTests(unittest.TestCase):
    def test_page_save_stores_key_locally_without_returning_it(self):
        secret = 'page-secret-do-not-return'
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'summary-api.local.json'
            env = {**CLEAN_ENV, 'SUMMARY_API_CONFIG': str(path)}
            with patch.dict(os.environ, env, clear=False):
                saved = summary_api.save_local_config({'url': 'https://saved.example/v1', 'api_key': secret, 'model': 'demo'})
                again = summary_api.save_local_config({'url': 'https://saved.example/v1', 'api_key': '', 'model': 'demo'})
            blob = json.dumps(saved, ensure_ascii=False) + json.dumps(again, ensure_ascii=False)
            self.assertNotIn(secret, blob)
            self.assertNotIn('api_key', blob)
            self.assertTrue(saved['has_file_key'])
            self.assertTrue(saved['configured'])
            self.assertEqual(saved['file_url'], 'https://saved.example/v1')
            stored = json.loads(path.read_text(encoding='utf-8'))
            self.assertEqual(stored['api_key'], secret)
            self.assertEqual(stored['api_key'], json.loads(path.read_text(encoding='utf-8'))['api_key'])
            self.assertTrue(again['has_file_key'])
            with patch.dict(os.environ, env, clear=False):
                self.assertEqual(summary_api.load_config()['url'], 'https://saved.example/v1')
                self.assertEqual(summary_api.load_config()['api_key'], secret)

    def test_environment_override_is_explained_and_still_wins(self):
        secret = 'file-secret-not-used'
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'summary-api.local.json'
            env = {**CLEAN_ENV, 'SUMMARY_API_CONFIG': str(path), 'SUMMARY_API_URL': 'https://env.example/v1', 'SUMMARY_API_KEY': 'env-secret'}
            with patch.dict(os.environ, env, clear=False):
                described = summary_api.save_local_config({'url': 'https://file.example/v1', 'api_key': secret, 'model': 'file-model'})
                effective = summary_api.load_config()
            self.assertEqual(effective['url'], 'https://env.example/v1')
            self.assertEqual(effective['api_key'], 'env-secret')
            self.assertEqual(described['file_url'], 'https://file.example/v1')
            self.assertEqual(described['url_from'], 'env')
            self.assertEqual(described['key_from'], 'env')
            self.assertIn('SUMMARY_API_URL', described['notice'])
            self.assertIn('SUMMARY_API_KEY', described['notice'])
            self.assertNotIn(secret, json.dumps(described))
            self.assertNotIn('env-secret', json.dumps(described))

    def test_http_config_round_trip_hides_secret(self):
        import http.client
        secret = 'http-secret-do-not-show'
        server = ThreadingHTTPServer(('127.0.0.1', 0), app.Handler)
        port = server.server_port
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with tempfile.TemporaryDirectory() as tmp:
                path = Path(tmp) / 'summary-api.local.json'
                env = {**CLEAN_ENV, 'SUMMARY_API_CONFIG': str(path)}
                from io import BytesIO

                class Response(BytesIO):
                    def __enter__(self):
                        return self

                    def __exit__(self, *args):
                        self.close()

                payload = json.dumps({'choices': [{'message': {'content': '好'}}]}).encode()
                with patch.object(app, 'PORT', port), patch.dict(os.environ, env, clear=False), patch('urllib.request.urlopen', return_value=Response(payload)):
                    conn = http.client.HTTPConnection('127.0.0.1', port)
                    conn.request('POST', '/summary/config', body=json.dumps({'url': 'https://saved.example/v1', 'api_key': secret, 'model': 'demo'}).encode(), headers={'Origin': f'http://127.0.0.1:{port}', 'Content-Type': 'application/json'})
                    response = conn.getresponse()
                    posted = response.read().decode()
                    conn.close()
                    self.assertEqual(response.status, 200)
                    self.assertTrue(json.loads(posted)['api_ok'])
                    self.assertNotIn(secret, posted)
                    conn = http.client.HTTPConnection('127.0.0.1', port)
                    conn.request('GET', '/summary/config')
                    fetched = conn.getresponse().read().decode()
                    conn.close()
                    self.assertNotIn(secret, fetched)
                    self.assertTrue(json.loads(fetched)['has_file_key'])
                    self.assertEqual(json.loads(path.read_text(encoding='utf-8'))['api_key'], secret)
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=3)


class ApiProbeTests(unittest.TestCase):
    def test_probe_is_a_one_token_request_without_the_document_or_key(self):
        from io import BytesIO
        secret = 'probe-secret-do-not-log'
        seen = {}

        class Response(BytesIO):
            def __enter__(self):
                return self

            def __exit__(self, *args):
                self.close()

        def capture(request, timeout=None, context=None):
            seen['body'] = json.loads(request.data.decode())
            seen['timeout'] = timeout
            seen['auth'] = request.get_header('Authorization')
            return Response(json.dumps({'choices': [{'message': {'content': '好'}}]}).encode())

        missing = Path(tempfile.mkdtemp()) / 'missing.json'
        env = {**CLEAN_ENV, 'SUMMARY_API_URL': 'https://api.example/v1', 'SUMMARY_API_KEY': secret, 'SUMMARY_API_MODEL': 'demo-model', 'SUMMARY_API_CONFIG': str(missing)}
        with patch.dict(os.environ, env, clear=False), patch('urllib.request.urlopen', side_effect=capture):
            self.assertEqual(summary_api.probe_summary_api(), {'ok': True})
        self.assertEqual(seen['body']['messages'], [{'role': 'user', 'content': '请只回复：好'}])
        self.assertEqual(seen['body']['max_tokens'], 1)
        self.assertEqual(seen['body']['model'], 'demo-model')
        self.assertEqual(seen['timeout'], 30)
        self.assertNotIn(secret, json.dumps(seen['body']))
        self.assertEqual(seen['auth'], 'Bearer ' + secret)

    def test_failed_probe_keeps_the_saved_file_and_hides_the_key(self):
        import http.client
        secret = 'failed-probe-secret'
        server = ThreadingHTTPServer(('127.0.0.1', 0), app.Handler)
        port = server.server_port
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with tempfile.TemporaryDirectory() as tmp:
                path = Path(tmp) / 'summary-api.local.json'
                env = {**CLEAN_ENV, 'SUMMARY_API_CONFIG': str(path)}
                with patch.object(app, 'PORT', port), patch.dict(os.environ, env, clear=False), patch('urllib.request.urlopen', side_effect=urllib.error.URLError(ConnectionRefusedError())):
                    conn = http.client.HTTPConnection('127.0.0.1', port)
                    conn.request('POST', '/summary/config', body=json.dumps({'url': 'https://saved.example/v1', 'api_key': secret, 'model': 'demo'}).encode(), headers={'Origin': f'http://127.0.0.1:{port}', 'Content-Type': 'application/json'})
                    response = conn.getresponse()
                    posted = response.read().decode()
                    conn.close()
                self.assertEqual(response.status, 400)
                body = json.loads(posted)
                self.assertFalse(body['api_ok'])
                self.assertTrue(body['api_failed'])
                self.assertIn('无法连接', body['error'])
                self.assertTrue(body['has_file_key'])
                self.assertNotIn(secret, posted)
                self.assertEqual(json.loads(path.read_text(encoding='utf-8'))['api_key'], secret)
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=3)


class HttpsVerificationTests(unittest.TestCase):
    def test_context_requires_verification_and_includes_certifi(self):
        import certifi
        import ssl
        context = summary_api.https_context()
        bundled = ssl.create_default_context(cafile=certifi.where())
        self.assertEqual(context.verify_mode, ssl.CERT_REQUIRED)
        self.assertTrue(context.check_hostname)
        self.assertNotEqual(context.verify_mode, ssl.CERT_NONE)
        self.assertGreaterEqual(context.cert_store_stats()['x509_ca'], bundled.cert_store_stats()['x509_ca'])
        self.assertGreater(bundled.cert_store_stats()['x509_ca'], 0)

    def test_request_uses_that_context(self):
        import ssl
        from io import BytesIO
        payload = json.dumps({'choices': [{'message': {'content': '## 提纲\n\n1. 要点'}}]}).encode()

        class Response(BytesIO):
            def __enter__(self):
                return self

            def __exit__(self, *args):
                self.close()

        with patch('urllib.request.urlopen', return_value=Response(payload)) as opened:
            text = summary_api.request_summary({'url': 'https://api.example/v1/chat/completions', 'api_key': '', 'model': ''}, '提示', '正文', '文稿.docx')
        self.assertIn('要点', text)
        context = opened.call_args.kwargs['context']
        self.assertEqual(context.verify_mode, ssl.CERT_REQUIRED)
        self.assertTrue(context.check_hostname)

    def test_certificate_failure_is_not_described_as_a_dead_network(self):
        import ssl
        failure = urllib.error.URLError(ssl.SSLError('CERTIFICATE_VERIFY_FAILED'))
        refused = urllib.error.URLError(ConnectionRefusedError())
        with patch('urllib.request.urlopen', side_effect=failure):
            with self.assertRaises(summary_api.SummaryError) as cert_error:
                summary_api.request_summary({'url': 'https://api.example/v1', 'api_key': '', 'model': ''}, '提示', '正文', '文稿.docx')
        self.assertIn('证书', str(cert_error.exception))
        self.assertNotIn('无法连接总结服务', str(cert_error.exception))
        with patch('urllib.request.urlopen', side_effect=refused):
            with self.assertRaises(summary_api.SummaryError) as network_error:
                summary_api.request_summary({'url': 'https://api.example/v1', 'api_key': '', 'model': ''}, '提示', '正文', '文稿.docx')
        self.assertIn('网络', str(network_error.exception))


if __name__ == '__main__':
    unittest.main()
