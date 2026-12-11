# Builds days/2026-12-11.json — Friday 11 Dec 2026. M + Şerif Uzun at the villa. Lounge 777 "Sadece Sen – Afternoon 11 Dec"
# (Monte Carlo, Summer in France, Algarve, Marbella, Athens, Mykonos, Queenstown, Charlotte). Photos: m/d11-*.jpg, credits in credits-2026-12-11.json
import json,re
from PIL import Image
DATE='2026-12-11'; REV=121
CRD=json.load(open('/workspace/tv-d11/credits.json'))
REAL=' · Gerçek Fotoğraf · Real Photo'
LIC={'Public domain':'kamu malı · public domain'}
def cr(k):
    c=CRD[k]; a=c['artist']
    a=re.sub(r'\s+',' ',a).strip()
    a=a if len(a)<60 else a[:57].rsplit(' ',1)[0]+'…'
    return 'Foto · Photo: %s · %s · Wikimedia Commons'%(a,LIC.get(c['lic'],c['lic']))
def fitof(k):
    w,h=Image.open('/workspace/tv-pages/m/d11-%s.jpg'%k).size
    return 'contain' if (h>w*0.95 or w>h*2.0) else None
def P(k,lb,tr,en,d=32,**kw):
    it=dict(k='hzphoto',d=d,f='m/d11-%s.jpg'%k,lb=lb+REAL,tr=tr,en=en,cr=cr(k))
    ft=fitof(k)
    if ft: it['fit']=ft
    it.update(kw); return it
def I(kind,d=32,**kw):
    it=dict(k='hzinfo',d=d,kind=kind); it.update(kw); return it
def FACT(big,tr,en,src,f=None,d=30,c=('#1c2a3a','#070b12')):
    it=dict(k='hzfact',d=d,lb='Biliyor muydunuz? · Did you know?',big=big,tr=tr,en=en,src=src,c1=c[0],c2=c[1])
    if f: it['f']='m/d11-%s.jpg'%f
    return it
def G(k,d=34,**kw):
    it=dict(k=k,d=d); it.update(kw); return it
def CL(*cs,mark='Dünya saatleri',en='World clocks'): return dict(mark=mark,marken=en,cities=[list(c) for c in cs])
TZ=['Trabzon','Europe/Istanbul',3,'Trabzon']
PARIS=['Paris','Europe/Paris',1,'Paris']
sets=[]
def S(sid,h1,h2,name,items):
    t=lambda h: ('%sT%s'%(DATE,h)) if not h.startswith('+') else '2026-12-12T'+h[1:]
    sets.append(dict(id='h-12-11-'+sid,name=name,**{'from':t(h1),'until':t(h2)},items=items))
exec(open('/workspace/tv-pages/days/sets_2026-12-11.py').read())
json.dump(dict(_note='Friday 11 Dec 2026, Rev 121. M with Şerif Uzun at the villa (Şerif loves France/Paris; favourite colour orange — subtle accents only). One welcome card for Şerif at 14:15 (not looped). French Riviera / Mediterranean afternoon (Lounge 777 Afternoon 11 Dec: Monte Carlo, Summer in France, Algarve, Marbella, Athens, Mykonos, Queenstown, Charlotte) into golden hour around the 16:53 sunset, a Paris blue hour and a cozy winter lounge night until 01:00. All photos new d11-* Wikimedia Commons stills. No quizzes, no football, no YouTube.',rev=REV,sets=sets),open('/workspace/tv-pages/days/2026-12-11.json','w'),ensure_ascii=False,indent=1)
n=sum(len(s['items']) for s in sets); print('sets',len(sets),'items',n)
for s in sets: print(s['id'],s['from'],s['until'],len(s['items']),sum(i['d'] for i in s['items'])//60,'min loop')
