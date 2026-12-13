import sys,re,html,xml.etree.ElementTree as ET
t=ET.parse(sys.argv[1]).getroot()
n=int(sys.argv[2]) if len(sys.argv)>2 else 15
for it in t.iter('item'):
    g=lambda k:(it.findtext(k) or '').strip()
    d=re.sub(r'<[^>]+>',' ',html.unescape(g('description')));d=re.sub(r'\s+',' ',d)[:400]
    print('##',g('title'),'|',g('link'),'|',g('pubDate'),'\n',d,'\n')
    n-=1
    if n<=0:break
