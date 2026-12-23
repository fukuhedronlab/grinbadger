"""Fill page.src.html with the real report IDs and the portrait, then write index.html."""
import json,base64,re,sys
s=open('page.src.html').read();d=json.load(open('reports.json'))
for i in d['items']:s=re.sub(i['documentId'][:8]+r'__[A-F]__',i['documentId'],s)
s=s.replace('__IMG__','data:image/jpeg;base64,'+base64.b64encode(open('portrait.jpg','rb').read()).decode())
assert not re.search(r'__[A-Z]+__',s) and all(i['documentId'] in s for i in d['items'])
open('index.html','w').write(s);print('built',len(s))
