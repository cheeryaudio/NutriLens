import webbrowser, json, urllib.request as u, urllib.error, pathlib, threading
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
HOST='127.0.0.1:18737'
URL='http://'+HOST
endpoints={'OpenAI':'https://api.openai.com/v1/chat/completions','DeepSeek':'https://api.deepseek.com/chat/completions','Ollama':'http://127.0.0.1:11434/v1/chat/completions','LM Studio':'http://127.0.0.1:1234/v1/chat/completions'}
class Block(u.HTTPRedirectHandler):
 def redirect_request(self,*args):return None
class Handler(BaseHTTPRequestHandler):
 def log_message(self,*args):pass
 def reply(self,b,content):
  self.send_response(200);self.send_header('Content-Type',content);self.send_header('Cache-Control','no-store');self.send_header('X-Frame-Options','DENY');self.send_header('Content-Length',str(len(b)));self.end_headers();self.wfile.write(b)
 def do_GET(self):
  if self.path=='/models' and self.headers.get('Host')==HOST:
   try:
    op=u.build_opener(u.ProxyHandler({}),Block())
    with op.open('http://127.0.0.1:11434/api/tags',timeout=3) as resp:models=json.load(resp)['models']
    return self.reply(json.dumps([m['name'] for m in models if 'embed' not in m['name']]).encode(),'application/json')
   except Exception:return self.reply(b'[]','application/json')
  if self.headers.get('Host')!=HOST or self.path!='/':return self.send_error(404)
  self.reply(pathlib.Path(__file__).with_name('index.html').read_bytes(),'text/html; charset=utf-8')
 def do_POST(self):
  if self.headers.get('Host')!=HOST or self.path!='/ask' or self.headers.get('Origin')!=URL or self.headers.get_content_type()!='application/json':return self.send_error(403)
  try:
   n=int(self.headers['Content-Length'])
   if not 0<n<=500000:return self.send_error(413)
   data=json.loads(self.rfile.read(n));url=endpoints[data['provider']]
   native=data['provider']=='Ollama'
   if native:
    url='http://127.0.0.1:11434/api/chat'
    data['req'].update({'think':False,'options':{'num_ctx':4096,'num_predict':600,'temperature':0.25}})
    if 'JSON' in data['req']['messages'][0]['content']:data['req']['format']='json'
   headers={'Content-Type':'application/json'}
   if self.headers.get('Authorization'):headers['Authorization']=self.headers['Authorization']
   op=u.build_opener(u.ProxyHandler({}),Block()) if url.startswith('http:') else u.build_opener(Block())
   with op.open(u.Request(url,json.dumps(data['req']).encode(),headers),timeout=165) as resp:
    result=json.loads(resp.read(4000000))
   self.reply(json.dumps({'choices':[{'message':{'content':result['message']['content'] if native else result['choices'][0]['message']['content']}}]}).encode(),'application/json')
  except urllib.error.HTTPError as e:self.send_error(e.code)
  except Exception:self.send_error(502)
if __name__=='__main__':
 s=ThreadingHTTPServer(('127.0.0.1',18737),Handler)
 print(URL+'   Ctrl+C to stop')
 threading.Timer(.5,webbrowser.open,args=[URL]).start()
 s.serve_forever()
