"""Local-only content editor. Never deploy this server publicly."""
from http.server import HTTPServer, BaseHTTPRequestHandler
from pathlib import Path
import json, secrets, html, urllib.parse, webbrowser
from build import build, ROOT
FILE=ROOT/'content/portfolio.json'; TOKEN=secrets.token_urlsafe(24)
class Handler(BaseHTTPRequestHandler):
 def do_GET(self):
  if self.path!='/'+TOKEN: self.send_error(404);return
  data=json.loads(FILE.read_text()); e=html.escape
  page='''<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Portfolio admin</title><style>body{font:16px system-ui;background:#f3f6f3;color:#18332b;max-width:950px;margin:auto;padding:24px}details{background:white;border:1px solid #ccd9d1;border-radius:12px;padding:16px;margin:12px 0}label{display:block;margin:12px 0 4px}input,textarea{box-sizing:border-box;width:100%;padding:10px;font:inherit;border:1px solid #aabbb2;border-radius:6px}button{padding:12px 20px;background:#176b58;color:white;border:0;border-radius:8px}summary{cursor:pointer;font-weight:bold}</style><h1>Portfolio content dashboard</h1><p>Local editor · Save and rebuild, then publish the generated website.</p><form method=post><label>Public portfolio URL (QR destination)</label>'''
  page+=f'<input name=url type=url required value="{e(data["url"],quote=True)}">'
  for lang in ['en','kn']:
   page+=f'<h2>{lang.upper()}</h2>'
   for i,p in enumerate(data[lang]['projects']):
    page+=f'<details><summary>{e(p["title"])}</summary>'
    for k,v in p.items():
     value='\n'.join(v) if isinstance(v,list) else v
     page+=f'<label>{e(k.title())}</label><textarea name="{lang}:project:{i}:{k}" rows="{4 if k in ("features","problem","solution","outcome") else 2}">{e(value)}</textarea>'
    page+='</details>'
   for k,v in data[lang]['sections'].items():page+=f'<details><summary>{e(k.title())} — section HTML</summary><textarea name="{lang}:section:{k}" rows=12>{e(v)}</textarea></details>'
  page+='<button>Save and rebuild website</button></form>'
  self.reply(page)
 def reply(self,page):
  self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.send_header('Cache-Control','no-store');self.send_header('Referrer-Policy','no-referrer');self.end_headers();self.wfile.write(page.encode())
 def do_POST(self):
  if self.path!='/'+TOKEN or self.headers.get('Origin') not in (None,'http://127.0.0.1:8765'):self.send_error(403);return
  n=int(self.headers.get('Content-Length','0'))
  if n>3000000:self.send_error(413);return
  fields=urllib.parse.parse_qs(self.rfile.read(n).decode(),keep_blank_values=True);data=json.loads(FILE.read_text());old=FILE.read_text()
  try:
   for key,values in fields.items():
    v=values[0]
    if key=='url':
     if urllib.parse.urlparse(v).scheme not in ('http','https'):raise ValueError('Invalid URL')
     data['url']=v;continue
    parts=key.split(':');lang,kind=parts[:2]
    if kind=='section':data[lang]['sections'][parts[2]]=v
    else:
     p=data[lang]['projects'][int(parts[2])];k=parts[3];p[k]=v.splitlines() if isinstance(p[k],list) else v
   FILE.write_text(json.dumps(data,ensure_ascii=False,indent=2));build()
  except Exception as ex:
   FILE.write_text(old);build();self.send_error(400,str(ex));return
  self.reply(f'<h1>Saved and rebuilt</h1><a href="/{TOKEN}">Return to dashboard</a>')
if __name__=='__main__':
 url='http://127.0.0.1:8765/'+TOKEN;print(url,flush=True);webbrowser.open(url);HTTPServer(('127.0.0.1',8765),Handler).serve_forever()
