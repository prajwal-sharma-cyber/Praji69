from http.server import BaseHTTPRequestHandler,HTTPServer
from handler import lambda_handler
import pathlib
class H(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path.startswith("/api/"):
            r=lambda_handler({"rawPath":self.path}); self.send_response(r["statusCode"]); self.send_header("Content-Type","application/json"); self.end_headers(); self.wfile.write(r["body"].encode())
        else:
            data=(pathlib.Path(__file__).parent.parent/"site/index.html").read_bytes(); self.send_response(200); self.send_header("Content-Type","text/html"); self.end_headers(); self.wfile.write(data)
    def log_message(self,*a): pass
if __name__=="__main__":
    print("Open http://localhost:8000"); HTTPServer(("127.0.0.1",8000),H).serve_forever()
