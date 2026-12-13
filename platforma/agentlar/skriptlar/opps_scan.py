# Usage: python3 -I opps_scan.py URL [URL...]  -> admission/opportunity text per site (+ up to 3 related same-host pages)
import sys,re,html,json,subprocess,xml.etree.ElementTree as ET
from html.parser import HTMLParser
from urllib.parse import urljoin,urlparse
def get(u):
    r=subprocess.run(['curl','-sSL','--http1.1','--max-time','25','-A','Mozilla/5.0','-w','\n%{http_code}',u],capture_output=True)
    b=r.stdout.decode('utf-8','ignore');code=b.rsplit('\n',1)[-1] if '\n' in b else '000'
    return code,b.rsplit('\n',1)[0],r.stderr.decode()[-200:]
def clean(s):return re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',html.unescape(s or ''))).strip()
def feed(b):
    try:root=ET.fromstring(b.lstrip())
    except Exception:return None
    out=[]
    for it in list(root.iter('item'))[:15]:
        g=lambda k:(it.findtext(k) or '').strip()
        out.append(f"- {clean(g('title'))} | {g('link')} | {g('pubDate')[:16]}\n  {clean(g('description'))[:350]}")
    return '\n'.join(out) or None
class P(HTMLParser):
    SK=('script','style','noscript','svg','nav','header','footer','aside','form')
    def __init__(s,base):super().__init__();s.base=base;s.out=[];s.skip=0;s.href=None;s.seen=set()
    def handle_starttag(s,t,a):
        a=dict(a)
        if t in s.SK:s.skip+=1
        if t=='a' and a.get('href'):s.href=urljoin(s.base,a['href'])
        if t in('p','div','li','h1','h2','h3','h4','br','tr','article'):s.out.append('\n')
    def handle_endtag(s,t):
        if t in s.SK:s.skip=max(0,s.skip-1)
        if t=='a' and s.href:
            if not s.skip and s.href not in s.seen:s.out.append(f' <{s.href}>');s.seen.add(s.href)
            s.href=None
    def handle_data(s,d):
        if not s.skip:s.out.append(d)
def page(b,u):
    p=P(u);p.feed(b);t=re.sub(r'[ \t]+',' ',''.join(p.out));return re.sub(r'\n\s*\n+','\n',t)[:6000]
KW=re.compile(r'admission|qabul|abiturient|abituriyent|imtiyoz|suhbat|interview|entrance|exam|imtihon|scholarship|stipendi|grant|apply|olimpiad|priem|priyom|postupl|early admission|tuition',re.I)
class L(HTMLParser):
    def __init__(s,base):super().__init__();s.base=base;s.links=[]
    def handle_starttag(s,t,a):
        a=dict(a)
        if t=='a' and a.get('href'):s.links.append(urljoin(s.base,a['href']).split('#')[0])
for u in sys.argv[1:]:
    print('=====',u)
    h=urlparse(u)
    done=False
    for f in ([f'{h.scheme}://{h.netloc}/feed/'] if h.path in ('','/') else []):
        c,b,e=get(f)
        if c=='200':
            r=feed(b)
            if r:
                items=[x for x in r.split('\n- ') if KW.search(x)]
                print('[RSS]',f,f'({len(items)} mos yozuv)');print('\n- '.join(items) if items else '(mos yozuv yo\'q)');done=True;break
    if done:continue
    c,b,e=get(u)
    if c!='200':print('STATUS',c,e.strip());continue
    print('[HTML]');print(page(b,u)[:5000])
    l=L(u);l.feed(b);seen=set();n=0
    for x in l.links:
        px=urlparse(x)
        if px.netloc.split(':')[0].removeprefix('www.')!=h.netloc.removeprefix('www.') or x in seen or x.rstrip('/')==u.rstrip('/') or not KW.search(px.path):continue
        seen.add(x);c2,b2,_=get(x)
        if c2=='200':print('----- [ICHKI]',x);print(page(b2,x)[:3000]);n+=1
        if n>=3:break
