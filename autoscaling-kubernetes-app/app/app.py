import json,os
from http.server import BaseHTTPRequestHandler,HTTPServer
class H(BaseHTTPRequestHandler):
 def do_GET(self):
  if self.path=="/health": body={"status":"ok"}
  elif self.path=="/work":
   n=sum(i*i for i in range(200000)); body={"result":n,"pod":os.getenv("HOSTNAME","local")}
  else: body={"app":"autoscaling-demo","pod":os.getenv("HOSTNAME","local"),"endpoints":["/health","/work"]}
  data=json.dumps(body).encode(); self.send_response(200); self.send_header("Content-Type","application/json"); self.end_headers(); self.wfile.write(data)
 def log_message(self,*a): pass
if __name__=="__main__":
 print("Open http://localhost:8080"); HTTPServer(("0.0.0.0",8080),H).serve_forever()
