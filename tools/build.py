from pathlib import Path
import json, html
from bs4 import BeautifulSoup
import qrcode
ROOT=Path(__file__).resolve().parents[1]
def build():
 d=json.loads((ROOT/'content/portfolio.json').read_text())
 s=BeautifulSoup((ROOT/'content/layout.html').read_text(),'html.parser')
 for lang, scope in [('en',s.select_one('body > main')),('kn',s.select_one('#kannadaContent'))]:
  data=d[lang]
  for key,value in data['sections'].items():
   target=scope.select_one(f'[data-content="{key}"]')
   if target: target.clear(); target.append(BeautifulSoup(value,'html.parser'))
  grid=scope.select_one('.projects-wrapper'); grid.clear()
  for p in data['projects']:
   card=s.new_tag('button',attrs={'class':'project-card-mini popup-project','type':'button',**{'data-'+k: '|'.join(p[k]) if isinstance(p[k],list) else p[k] for k in ['title','date','image','fallback','link','tech','features','problem','solution','outcome']}})
   e=html.escape
   card.append(BeautifulSoup(f'<div class="project-mini-image"><img decoding="async" data-fallback="{e(p["fallback"],quote=True)}" loading="lazy" src="{e(p["image"],quote=True)}" alt="{e(p["title"],quote=True)}"></div><div class="project-mini-title"><h3>{e(p["title"])}</h3><p class="project-mini-date">{e(p["date"])}</p><p class="project-summary">{e(p["problem"])}</p><div class="project-tags">'+''.join(f'<span class="tech-tag">{e(t)}</span>' for t in p['tech'])+f'</div><p class="project-mini-hint">'+('Read case study' if lang=='en' else 'ಯೋಜನೆಯ ವಿವರಗಳು')+'</p></div>','html.parser'))
   grid.append(card)
 s.select_one('meta[property="og:url"]')['content']=d['url']
 for selector in ['meta[property="og:image"]','meta[name="twitter:image"]']:
  tag=s.select_one(selector); tag['content']=d['url'].rstrip('/')+'/'+tag['content'].lstrip('/')
 s.select_one('link[rel="canonical"]')['href']=d['url']
 (ROOT/'index.html').write_text(str(s),encoding='utf-8')
 qrcode.make(d['url']).save(ROOT/'images/portfolio-qr.png')
 (ROOT/'content/public.js').write_text('window.portfolioURL = '+json.dumps(d['url'])+';\n')
if __name__=='__main__': build()
