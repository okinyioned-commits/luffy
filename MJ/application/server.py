"""Minimal local HTTP API for MJ. Run: python application/server.py"""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs
from mj_core import MJRegistry

registry = MJRegistry()

class Handler(BaseHTTPRequestHandler):
    def send_json(self, status, data):
        body=json.dumps(data,ensure_ascii=False).encode()
        self.send_response(status); self.send_header("Content-Type","application/json; charset=utf-8")
        self.send_header("Content-Length",str(len(body))); self.end_headers(); self.wfile.write(body)
    def body(self):
        n=int(self.headers.get("Content-Length","0"))
        return json.loads(self.rfile.read(n) or b"{}")
    def do_GET(self):
        u=urlparse(self.path); q=parse_qs(u.query)
        try:
            if u.path=="/health": return self.send_json(200,registry.health())
            if u.path=="/resources": return self.send_json(200,registry.search(q.get("q",[""])[0]))
            if u.path.startswith("/resources/") and u.path.endswith("/audit"):
                rid=u.path.split("/")[2]; return self.send_json(200,registry.audit_log(rid))
            if u.path.startswith("/resources/"):
                item=registry.get_resource(u.path.rsplit("/",1)[1])
                return self.send_json(200 if item else 404,item or {"error":"not found"})
            if u.path=="/sources":
                with registry.connect() as db:
                    return self.send_json(200,[dict(x) for x in db.execute("SELECT * FROM sources ORDER BY name")])
            return self.send_json(404,{"error":"not found"})
        except Exception as e: return self.send_json(400,{"error":str(e)})
    def do_POST(self):
        # Mutations remain disabled until authentication, role checks, request
        # validation and reviewer-attributed audit controls are implemented.
        self.send_json(503, {
            "error": "write operations disabled pending API security controls",
            "status": "prototype_read_only"
        })
    def log_message(self, *_): pass

if __name__=="__main__":
    print("MJ local API listening at http://127.0.0.1:8765")
    HTTPServer(("127.0.0.1",8765),Handler).serve_forever()
