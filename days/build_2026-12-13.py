# Builds days/2026-12-13.json — Sunday 13 Dec 2026, solo evening at the villa. Warm amber twilight: desert dusk, stone & wood, candlelight, Black Sea winter, cinema & sound.
# Photos: m/d13-*.jpg (Wikimedia Commons), credits in credits-2026-12-13.json
import json,re
from PIL import Image
DATE='2026-12-13'; REV=122
CRD=json.load(open('/workspace/tv-d13/credits.json'))
REAL=' · Gerçek Fotoğraf · Real Photo'
ART=' · Tablo · Painting'
LIC={'Public domain':'kamu malı · public domain','PDM-owner':'kamu malı · public domain'}
def cr(k,artist=None):
    c=CRD[k]; a=artist or c['artist']
    a=re.sub(r'\s+',' ',a).strip()
    a=a if len(a)<60 else a[:57].rsplit(' ',1)[0]+'…'
    return 'Foto · Photo: %s · %s · Wikimedia Commons'%(a,LIC.get(c['lic'],c['lic']))
def fitof(k):
    w,h=Image.open('/workspace/tv-pages/m/d13-%s.jpg'%k).size
    return 'contain' if (h>w*0.95 or w>h*2.0) else None
def P(k,lb,tr,en,d=32,**kw):
    it=dict(k='hzphoto',d=d,f='m/d13-%s.jpg'%k,lb=lb+REAL,tr=tr,en=en,cr=cr(k))
    ft=fitof(k)
    if ft: it['fit']=ft
    it.update(kw); return it
def PA(k,lb,tr,en,d=32,artist=None,**kw):
    it=dict(k='hzphoto',d=d,f='m/d13-%s.jpg'%k,lb=lb+ART,tr=tr,en=en,cr=cr(k,artist).replace('Foto · Photo','Eser · Work'))
    ft=fitof(k)
    if ft: it['fit']=ft
    it.update(kw); return it
def I(kind,d=32,**kw):
    it=dict(k='hzinfo',d=d,kind=kind); it.update(kw); return it
def FACT(big,tr,en,src,f=None,d=30,c=('#2a1c12','#0b0705')):
    it=dict(k='hzfact',d=d,lb='Biliyor muydunuz? · Did you know?',big=big,tr=tr,en=en,src=src,c1=c[0],c2=c[1])
    if f: it['f']='m/d13-%s.jpg'%f
    return it
def G(k,d=34,**kw):
    it=dict(k=k,d=d); it.update(kw); return it
def CL(*cs,mark='Dünya saatleri',en='World clocks'): return dict(mark=mark,marken=en,cities=[list(c) for c in cs])
TZ=['Trabzon','Europe/Istanbul',3,'Trabzon']
PARIS=['Paris','Europe/Paris',1,'Paris']
sets=[]
def S(sid,h1,h2,name,items):
    t=lambda h: ('%sT%s'%(DATE,h)) if not h.startswith('+') else '2026-12-14T'+h[1:]
    sets.append(dict(id='h-12-13-'+sid,name=name,**{'from':t(h1),'until':t(h2)},items=items))
exec(open('/workspace/tv-pages/days/sets_2026-12-13.py').read())
json.dump(dict(_note='Sunday 13 Dec 2026, Rev 122. M alone at the villa, warm amber ambient lights, twilight mix (Hermanos Gutierrez, Glass Beams, Khruangbin, Bonobo, Air). Desert dusk, stone and wood architecture, candlelight and painters of light, Black Sea winter, cinema and sound, then a calm night until 01:00. All photos new d13-* Wikimedia Commons stills. No quizzes, no football, no name cards.',rev=REV,sets=sets),open('/workspace/tv-pages/days/2026-12-13.json','w'),ensure_ascii=False,indent=1)
cred={}
used=set()
for s in sets:
    for i in s['items']:
        for key in ('f',):
            m=re.match(r'm/d13-(.+)\.jpg',i.get(key,''))
            if m: used.add(m.group(1))
for k in sorted(used): cred[k]=dict(file='m/d13-%s.jpg'%k,**{x:CRD[k][x] for x in ('title','artist','lic','page')})
json.dump(cred,open('/workspace/tv-pages/days/credits-2026-12-13.json','w'),ensure_ascii=False,indent=1)
print('unused downloads:',sorted(set(CRD)-used))
n=sum(len(s['items']) for s in sets); print('sets',len(sets),'items',n)
for s in sets: print(s['id'],s['from'],s['until'],len(s['items']),sum(i['d'] for i in s['items'])//60,'min loop')
