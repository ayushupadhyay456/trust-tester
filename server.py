import json, os, urllib.request, urllib.error
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit, unquote

os.chdir(os.path.dirname(os.path.abspath(__file__)))
if os.path.exists('.env'):
    for line in open('.env', encoding='utf-8-sig'):
        k, sep, v = line.strip().partition('=')
        if sep and not k.startswith('#'):
            os.environ[k.strip()] = v.strip().strip('"\'')

KEY, MODEL = os.getenv('GROQ_API_KEY'), os.getenv('GROQ_MODEL')

HOSTS = ('localhost:8000', '127.0.0.1:8000')

class Handler(SimpleHTTPRequestHandler):
    def reply(self, code, body):
        self.send_response(code)
        self.send_header('Content-Type', 'application/json')
        self.end_headers()
        self.wfile.write(body)

    def end_headers(self):
        self.send_header('Cache-Control', 'no-store')
        path = urlsplit(getattr(self, 'path', '')).path
        if path.endswith('.json'):  # public agent files may be read by other sites
            self.send_header('Access-Control-Allow-Origin', '*')
        super().end_headers()

    def send_head(self):  # serve only public files, never .env or .git
        path = unquote(urlsplit(self.path).path)
        hidden = any(p.startswith('.') for p in path.split('/'))
        if hidden or not (path.endswith('/') or path.endswith(('.html', '.js', '.json'))):
            self.send_error(404)
            return None
        return super().send_head()

    def list_directory(self, path):
        self.send_error(404)

    def do_GET(self):
        if self.headers.get('Host') not in HOSTS:
            return self.send_error(403)
        if self.path == '/api/config':
            return self.reply(200, json.dumps({'model': MODEL if KEY else None}).encode())
        super().do_GET()

    def do_POST(self):
        ok = self.headers.get('Host') in HOSTS and self.headers.get('Content-Type') == 'application/json'
        if self.path != '/api/chat' or not ok or not KEY:
            return self.send_error(403)
        data = self.rfile.read(int(self.headers['Content-Length']))
        req = urllib.request.Request('https://api.groq.com/openai/v1/chat/completions', data,
            {'Authorization': f'Bearer {KEY}', 'Content-Type': 'application/json', 'User-Agent': 'trust-tester'})
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                self.reply(r.status, r.read())
        except urllib.error.HTTPError as e:
            self.reply(e.code, e.read())
        except OSError:
            self.reply(502, b'{"error":"Could not reach Groq"}')

print('Open http://localhost:8000')
ThreadingHTTPServer(('127.0.0.1', 8000), Handler).serve_forever()
