import sys,re,html
from html.parser import HTMLParser
from urllib.parse import urljoin
class P(HTMLParser):
    def __init__(s,base):super().__init__();s.base=base;s.out=[];s.skip=0;s.href=None
    def handle_starttag(s,t,a):
        a=dict(a)
        if t in('script','style','noscript','svg','nav','header','footer','aside','form'):s.skip+=1
        if t=='a' and a.get('href'):s.href=urljoin(s.base,a['href'])
        if t in('p','div','li','h1','h2','h3','h4','br','tr','article'):s.out.append('\n')
    def handle_endtag(s,t):
        if t in('script','style','noscript','svg','nav','header','footer','aside','form'):s.skip=max(0,s.skip-1)
        if t=='a' and s.href:s.out.append(f' <{s.href}> ');s.href=None
    def handle_data(s,d):
        if not s.skip:s.out.append(d)
p=P(sys.argv[2]);p.feed(open(sys.argv[1],encoding='utf-8',errors='ignore').read())
t=re.sub(r'[ \t]+',' ',''.join(p.out));t=re.sub(r'\n\s*\n+','\n',t)
print(t[:int(sys.argv[3]) if len(sys.argv)>3 else 15000])
