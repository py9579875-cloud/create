# usage: python3 embed.py me.jpg   -> writes index.html with the photo built in
import base64,sys,mimetypes,re
p=sys.argv[1] if len(sys.argv)>1 else 'me.jpg'
m=mimetypes.guess_type(p)[0] or 'image/jpeg'
d=base64.b64encode(open(p,'rb').read()).decode()
s=open('index.html',encoding='utf-8').read()
s=re.sub(r'const EMBED=".*?"; /\*PHOTO\*/','const EMBED="data:%s;base64,%s"; /*PHOTO*/'%(m,d),s,count=1,flags=re.S)
open('index.html','w',encoding='utf-8').write(s)
print('Done: photo embedded in index.html')
