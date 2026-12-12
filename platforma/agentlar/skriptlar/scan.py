# Usage: python3 -I scan.py URL [URL...]  -> prints readable listing per site
import sys,re,html,json,subprocess,xml.etree.ElementTree as ET
from html.parser import HTMLParser
from urllib.parse import urljoin,urlparse
def get(u):
    r=subprocess.run(['curl','-sSL','--max-time','25','-A','Mozilla/5.0','-w','\n%{http_code}',u],capture_output=True)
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
for u in sys.argv[1:]:
    print('=====',u)
    h=urlparse(u)
    if h.netloc.endswith('devpost.com'):
        c,b,e=get('https://devpost.com/api/hackathons?status[]=open&status[]=upcoming&page=1')
        try:
            for x in json.loads(b)['hackathons'][:15]:
                print(f"- {x['title']} | {x['url']} | {x.get('submission_period_dates')} | {clean(x.get('prize_amount'))} | {x['displayed_location'].get('location')} | {', '.join(t['name'] for t in x.get('themes',[]))} | {x.get('time_left_to_submission')}")
            continue
        except Exception:pass
    if h.netloc.endswith('codeforces.com'):
        c,b,e=get('https://codeforces.com/api/contest.list?gym=false')
        try:
            import datetime
            for x in [x for x in json.loads(b)['result'] if x.get('phase')=='BEFORE'][:15]:
                t=datetime.datetime.fromtimestamp(x['startTimeSeconds'],datetime.timezone.utc).strftime('%Y-%m-%d %H:%M UTC')
                print(f"- {x['name']} | https://codeforces.com/contests/{x['id']} | start {t} | {x['durationSeconds']//3600} soat | {x['type']}")
            continue
        except Exception:pass
    done=False
    for f in [u.rstrip('/')+'/feed/',f'{h.scheme}://{h.netloc}/feed/',f'{h.scheme}://{h.netloc}/rss']:
        c,b,e=get(f)
        if c=='200':
            r=feed(b)
            if r:print('[RSS]',f);print(r);done=True;break
    if done:continue
    c,b,e=get(u)
    if c!='200':print('STATUS',c,e.strip());continue
    print('[HTML]');print(page(b,u))
