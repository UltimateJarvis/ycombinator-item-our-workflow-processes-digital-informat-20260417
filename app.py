from http.server import BaseHTTPRequestHandler, HTTPServer

HTML = '''<!doctype html><html><head><meta charset="utf-8"><title>Ycombinator Item Our Workflow Processes Digital</title><style>body{font-family:Arial,sans-serif;max-width:760px;margin:40px auto;padding:0 16px} .card{border:1px solid #ddd;border-radius:12px;padding:20px} button{padding:10px 14px;border-radius:8px;border:none;background:#111;color:#fff}</style></head><body><div class="card"><h1>Ycombinator Item Our Workflow Processes Digital</h1><p><strong>Problem:</strong> Hacker News news.ycombinator.com/item?id=42514012 Our workflow processes digital information through several stages—some Hacker News news.ycombinator.com/item?id=42514012 Our workflow processes digital information through several stages—som</p><p><strong>Solution:</strong> Build a focused automation app that removes this friction fast, proves ROI quickly, and can be sold with a simple self-serve pricing tier.</p><p><strong>Monetization:</strong> Subscription first, with optional templates, credits, or premium automation packs.</p><button onclick="alert('Prototype stub for Ycombinator Item Our Workflow Processes Digital')">Try prototype</button></div></body></html>'''

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/html; charset=utf-8')
        self.end_headers()
        self.wfile.write(HTML.encode('utf-8'))

if __name__ == '__main__':
    server = HTTPServer(('127.0.0.1', 8000), Handler)
    print('Serving on http://127.0.0.1:8000')
    server.serve_forever()
