# Builds days/2026-12-10.json — "Kış Işıkları" evening (Thursday 10 Dec 2026). M alone. Lounge 777 penthouse jazz house.
import json
from PIL import Image
DATE='2026-12-10'; REV=121
CRD=json.load(open('/workspace/tv-d10/credits.json'))
REAL=' · Gerçek Fotoğraf · Real Photo'
LIC={'Public domain':'kamu malı · public domain'}
ART={'NASA, ESA, M. Robberto (Space Telescope Science Institute/ESA) and the Hubble Space Telescope Orion Treasury Project Team':'NASA, ESA, M. Robberto (STScI/ESA) ve Hubble ekibi',
 'KPNO/NOIRLab/NSF/AURA/R. Sparks':'R. Sparks (NOIRLab/NSF/AURA)','Karlheinz Klingbeil from Germany':'Karlheinz Klingbeil',
 'tsuda from Tsushima, Aichi, Japan':'tsuda','Stephen Rahn from Macon, GA, USA':'Stephen Rahn','Moyan Brenn from Italy':'Moyan Brenn',
 'Radek Kucharski from Warsaw, Poland':'Radek Kucharski','Jorge Láscar from Australia':'Jorge Láscar'}
def cr(k):
    c=CRD[k]; a=c['artist']
    a=ART.get(a, a if len(a)<60 else a[:57].rsplit(' ',1)[0]+'…')
    if k.startswith('orionneb'): a=ART['NASA, ESA, M. Robberto (Space Telescope Science Institute/ESA) and the Hubble Space Telescope Orion Treasury Project Team'] if False else 'NASA, ESA, M. Robberto (STScI/ESA), Hubble'
    if k.startswith('pleiades'): a='NASA, ESA, AURA/Caltech, Palomar Observatory'
    if k.startswith('saturn'): a='NASA/JPL-Caltech/Space Science Institute'
    if k.startswith('jupiter'): a='NASA/JPL-Caltech/SwRI/MSSS, Gerald Eichstädt, Seán Doran'
    return 'Foto · Photo: %s · %s · Wikimedia Commons'%(a,LIC.get(c['lic'],c['lic']))
def fitof(k):
    w,h=Image.open('/workspace/tv-pages/m/d10-%s.jpg'%k).size
    return 'contain' if (h>w*0.95 or w>h*2.0) else None
def P(k,lb,tr,en,d=32,**kw):
    it=dict(k='hzphoto',d=d,f='m/d10-%s.jpg'%k,lb=lb+REAL,tr=tr,en=en,cr=cr(k))
    ft=fitof(k)
    if ft: it['fit']=ft
    it.update(kw); return it
def I(kind,d=32,**kw):
    it=dict(k='hzinfo',d=d,kind=kind); it.update(kw); return it
def FACT(big,tr,en,src,f=None,d=30,c=('#1c2a3a','#070b12')):
    it=dict(k='hzfact',d=d,lb='Biliyor muydunuz? · Did you know?',big=big,tr=tr,en=en,src=src,c1=c[0],c2=c[1])
    if f: it['f']='m/d10-%s.jpg'%f
    return it
def G(k,d=34,**kw):
    it=dict(k=k,d=d); it.update(kw); return it
def CL(*cs,mark='Dünya saatleri',en='World clocks'): return dict(mark=mark,marken=en,cities=[list(c) for c in cs])
TZ=['Trabzon','Europe/Istanbul',3,'Trabzon']

sets=[]
def S(sid,h1,h2,name,items):
    def t(h,base=DATE):
        return ('%sT%s'%(base,h)) if not h.startswith('+') else '2026-12-11T'+h[1:]
    sets.append(dict(id='h-12-10-'+sid,name=name,**{'from':t(h1),'until':t(h2) if not h2.startswith('+') else '2026-12-11T'+h2[1:]},items=items))

# 1 ── 17:00–18:45 Kış Işıkları · Winter Lights (Christmas-season squares, calm and elegant)
S('winter-lights','17:00','18:45','Kış Işıkları · Winter Lights — Avrupa’da Noel ışıkları',[
 P('helsinki-0','Helsinki Katedrali · Finlandiya','Helsinki Katedrali, Noel pazarının ışıkları ve upuzun bir kış akşamı.','Helsinki Cathedral, the lights of the Christmas market and a long winter evening.',d=34),
 I('now'),
 P('strasbourg-2','Strazburg Katedrali · Fransa','Strazburg Katedrali, mavi saatte — dar kulesi Noel pazarının üstünde yükselir.','Strasbourg Cathedral at blue hour — its slender spire rises over the Christmas market.'),
 FACT('1570','Strazburg’un Noel pazarı (Christkindelsmärik) 1570’ten beri kuruluyor — Avrupa’nın en eski Noel pazarlarından biri.','Strasbourg’s Christmas market (Christkindelsmärik) has been held since 1570 — one of the oldest in Europe.','Strazburg · Strasbourg',f='strasbourg-2'),
 P('lyon-0','Terreaux Meydanı, Fête des Lumières · Lyon','Lyon’da Işık Festivali: her Aralık, şehrin meydanları ve cepheleri ışıkla boyanır.','Lyon’s Festival of Lights: every December the city’s squares and façades are painted with light.',d=34),
 P('lyon2-1','Bellecour Meydanı, Fête des Lumières · Lyon','Bellecour Meydanı’nda XIV. Louis heykeli, ışık festivalinin maviliği içinde.','The statue of Louis XIV on Place Bellecour, bathed in the blue of the festival of lights.'),
 I('forecast'),
 P('tallinn-0','Belediye Meydanı · Tallinn','Tallinn’de Noel pazarı — karanlık gökyüzünün altında küçük ahşap evler ve bir ışıklı ağaç.','Tallinn’s Christmas market — small wooden stalls and a lit tree under a dark sky.'),
 FACT('1441','Tallinn, 1441’de Belediye Meydanı’na Avrupa’nın ilk herkese açık Noel ağacını diktiğini söyler.','Tallinn claims to have put up Europe’s first public Christmas tree on its Town Hall Square in 1441.','Tallinn',f='tallinn-0'),
 P('colmar-0','Colmar · Alsace','Colmar’da kış akşamı: kanalın kıyısında aydınlık bir pazar yeri ve Noel süsleri.','A winter evening in Colmar: a lit market hall by the canal, dressed for Christmas.'),
 P('colmar-night-0','Küçük Venedik · Colmar','Colmar’ın Küçük Venedik’inde köprü ve kanal — mavi ve mor ışıklar suda yansır.','A bridge and canal in Colmar’s Little Venice — blue and violet lights reflected in the water.'),
 P('rothenburg-2','Rothenburg ob der Tauber · Almanya','Rothenburg ob der Tauber’de Noel pazarı — yarı ahşap evler ve akşam ışığında bir çam ağacı.','The Christmas market in Rothenburg ob der Tauber — half-timbered houses and a tree in the evening light.'),
 P('brussels-0','Grand-Place · Brüksel','Brüksel’in Grand-Place meydanı Noel’de: Belediye Sarayı’nın sivri kulesi ve dev bir ışıklı ağaç.','Brussels’ Grand-Place at Christmas: the spire of the Town Hall and a giant lit tree.'),
 I('clocks',**CL(TZ,['Helsinki','Europe/Helsinki',2,'Helsinki'],['Strazburg','Europe/Paris',1,'Strasbourg'],['Londra','Europe/London',0,'London'])),
 P('salzburg-2','Residenzplatz · Salzburg','Salzburg’da Christkindlmarkt — ışık dizileri, barakalar ve eski şehrin siluet çizgisi.','Salzburg’s Christkindlmarkt — strings of lights, stalls and the old town’s skyline.'),
 P('bruges-0','Brugge · Belçika','Brugge’de Noel pazarı: ortaçağ cepheleri önünde beyaz bir ışık ağacı.','Bruges Christmas market: a white tree of lights before the medieval façades.'),
 I('sunmoon'),
 P('tivoli-1','Tivoli Bahçeleri · Kopenhag','Kopenhag’ın Tivoli Bahçeleri’nde Noel ışıkları — ağaçların arasında ışıklı bir yürüyüş yolu.','Christmas lights in Copenhagen’s Tivoli Gardens — a lit path between the trees.'),
 P('vienna-belvedere-1','Rathausplatz · Viyana','Viyana Belediye Sarayı’nın önünde Noel pazarı — gotik kule ve geceye yayılan ışık.','The Christmas market in front of Vienna’s City Hall — a Gothic tower and light spilling into the night.'),
 P('opera-xmas-2','Prinzipalmarkt · Münster','Münster’de Prinzipalmarkt: sıra sıra üçgen alınlıklı evler, gece vitrin ışıklarıyla.','Münster’s Prinzipalmarkt: rows of gabled houses glowing with shop-window light.'),
])

# 2 ── 18:45–20:15 Nehirler ve Köprüler · Rivers & Bridges
S('rivers-bridges','18:45','20:15','Nehirler ve Köprüler · Rivers & Bridges — kıyıda akşam ışıkları',[
 P('chainbridge-0','Zincirli Köprü · Budapeşte','Tuna’nın üstünde Zincirli Köprü — ışıklar suya iner, nehir yavaşça akar.','The Chain Bridge over the Danube — the lights fall into the water, the river moves slowly.',d=34),
 FACT('1849','Budapeşte’nin Zincirli Köprüsü 1849’da açıldı; Buda ile Pest’i birleştiren ilk kalıcı köprüdür.','Budapest’s Chain Bridge opened in 1849 — the first permanent bridge joining Buda and Pest.','Budapeşte · Budapest',f='chainbridge-0'),
 P('tower-bridge-0','Tower Bridge · Londra','Tower Bridge, alacakaranlıkta — Thames’in üzerinde mavi bir gökyüzü ve sıcak pencereler.','Tower Bridge at dusk — a blue sky over the Thames and warm windows.'),
 I('sea'),
 P('paris-night-0','Seine ve Notre-Dame · Paris','Seine kıyısında akşam: Notre-Dame’ın siluet çizgisi ve suya düşen ışıklar.','Evening on the Seine: the outline of Notre-Dame and lights falling onto the water.'),
 P('bruges-canal-0','Brugge kanalı · Belçika','Brugge’de bir kanal ve taş köprü — gece, su aynası gibi sakin.','A canal and a stone bridge in Bruges — at night, the water as still as a mirror.'),
 P('ghent-0','Graslei · Gent','Gent’te Graslei rıhtımı: sıra sıra tarihî evler suda yansır.','Ghent’s Graslei quay: rows of historic houses reflected in the water.'),
 P('speicherstadt-1','Speicherstadt · Hamburg','Hamburg’da Speicherstadt: kırmızı tuğla depolar ve su kanalları, mavi saatte.','Hamburg’s Speicherstadt: red-brick warehouses and canals at blue hour.'),
 P('ljubljana-2','Ljubljanica kıyısı · Ljubljana','Ljubljana’da nehir kıyısı — mavi bir akşam ve suya düşen ışıklar.','The riverbank in Ljubljana — a blue evening and lights falling on the water.'),
 I('fx'),
 P('lucerne-2','Kapellbrücke · Lucerne','Lucerne’de ahşap Kapellbrücke ve su kulesi, dolunay doğarken.','The wooden Chapel Bridge and Water Tower in Lucerne, as the moon rises.'),
 P('lucerne-0','LiLu Işık Festivali · Lucerne','Lucerne’de bir kış ışık festivali: köprü ve kule maviye boyanır.','A winter light festival in Lucerne: the bridge and tower painted blue.'),
 P('pontevecchio-0','Ponte Vecchio · Floransa','Arno Nehri’nin üstünde Ponte Vecchio, akşamın son ışığında.','The Ponte Vecchio over the Arno, in the last light of the evening.'),
 P('salzburg-fort-2','Eski şehir ve kale · Salzburg','Salzburg’un eski şehri ve nehir, mavi saatte — tepede kale görünür.','Salzburg’s old town and river at blue hour — the fortress watches from the hill.'),
 P('luxembourg-0','Lüksemburg · Grund','Lüksemburg’da vadiye kıvrılan yollar ve alt şehrin ışıkları, akşamın mavisinde.','Winding roads and the lights of the lower town in Luxembourg, in the blue of the evening.'),
 I('now'),
 P('bergen-0','Bryggen rıhtımı · Bergen','Bergen’de Bryggen: renkli ahşap evler ve ışıkların ıslak taşta yansıması.','Bryggen in Bergen: colourful wooden houses and their lights reflected on wet stone.'),
 FACT('1979','Bergen’in Bryggen rıhtımı 1979’da UNESCO Dünya Mirası Listesi’ne girdi; Hansa tüccarlarının ahşap evleri bugün de ayakta.','Bergen’s Bryggen wharf joined UNESCO’s World Heritage List in 1979; the Hanseatic merchants’ wooden houses still stand.','Bergen',f='bergen-0'),
 P('eiffel-snow-1','Concorde Meydanı · Paris','Paris’te Concorde Meydanı: Obelisk, sokak lambaları ve uzakta Eyfel Kulesi.','Place de la Concorde in Paris: the obelisk, street lamps and, far away, the Eiffel Tower.'),
 I('forecast'),
])

# 3 ── 20:15–21:45 Karda Sıcak Pencereler · Warm Windows in the Snow
S('warm-windows','20:15','21:45','Karda Sıcak Pencereler · Warm Windows in the Snow',[
 P('shirakawa-2','Shirakawa-gō · Japonya','Shirakawa-gō’da karla kaplı dik çatılı evler — pencerelerinde ılık bir ışık.','Steep-roofed houses under snow in Shirakawa-gō — a warm light in their windows.',d=34),
 FACT('1995','Shirakawa-gō’nun dik, saman çatılı “gassho” evleri ağır karı kaydırsın diye böyle yapılmıştır; 1995’ten beri UNESCO Dünya Mirası’dır.','The steep thatched “gassho” houses of Shirakawa-gō are built to shed heavy snow; they have been a UNESCO World Heritage Site since 1995.','Shirakawa-gō',f='shirakawa-2'),
 P('shirakawa-0','Shirakawa-gō, gece · Japonya','Gece karlı vadi: evlerin pencerelerinden süzülen ışık.','The snowy valley at night: light drifting from the windows of the houses.'),
 I('snow'),
 P('cabin-fin-0','Kulübe, gece · Alaska','Karlı ormanın içinde tek bir ahşap kulübe — içeride ışık yanıyor.','A single wooden cabin in the snowy forest — a light on inside.'),
 P('shirakawa-1','Shirakawa-gō, ışıklı gece · Japonya','Işıkla aydınlatılmış köy, karın içinde — sessiz ve düzenli bir gece.','The village lit up in the snow — a quiet, orderly night.'),
 P('fjord-winter-0','Reine · Lofoten, Norveç','Lofoten’de Reine: karlı dağlar, sakin bir fiyort ve kıyıdaki sıcak ışıklar.','Reine in the Lofoten Islands: snowy mountains, a calm fjord and warm lights on the shore.'),
 I('clocks',**CL(TZ,['Oslo','Europe/Oslo',1,'Oslo'],['Reykjavik','Atlantic/Reykjavik',0,'Reykjavik'],['Tokyo','Asia/Tokyo',9,'Tokyo'])),
 P('tromso-1','Tromsø · Norveç','Tromsø kışın yukarıdan: kar, fiyort ve binlerce sakin pencere.','Tromsø in winter from above: snow, the fjord and thousands of quiet windows.'),
 FACT('2 ay','Tromsø’de güneş, yaklaşık iki ay boyunca ufkun üstüne çıkmaz — buna kutup gecesi denir.','In Tromsø the sun stays below the horizon for about two months — this is the polar night.','Tromsø',f='tromso-1'),
 P('snow-town-night-0','Namche Bazaar, gece · Nepal','Himalaya’da Namche Bazaar: dağın dibinde yanan evler ve yıldızlı bir gece.','Namche Bazaar in the Himalayas: lit houses at the foot of the mountain under a starry night.'),
 P('blue-hour-snow-1','Dülmen · Almanya','Dülmen’de kar, taş duvar ve ışıklı pencereler — mavi saatin sessizliği.','Snow, stone walls and lit windows in Dülmen — the hush of the blue hour.'),
 I('sea'),
 P('glogowski-0','Dülmen, kış · Almanya','Dülmen’de karlı bir sokak ve ışıklı vitrinler.','A snowy street in Dülmen and lit shop windows.'),
 I('now'),
])

# 4 ── 21:45–23:00 Taş ve Sessizlik · Stone & Silence (calm)
S('stone-silence','21:45','23:00','Taş ve Sessizlik · Stone & Silence — sakin gece mimarisi',[
 P('radcliffe-0','Radcliffe Camera · Oxford','Oxford’da Radcliffe Camera: yuvarlak bir kütüphane, mavi bir gecenin altında.','The Radcliffe Camera in Oxford: a round library under a deep blue night.',d=34),
 P('kings-college-2',"King’s College Şapeli · Cambridge",'Cambridge’de King’s College Şapeli, projektör ışığında — gotik taş, karanlık gökyüzü.','King’s College Chapel in Cambridge, floodlit — Gothic stone against a dark sky.'),
 P('longroom-0','Long Room, Trinity College · Dublin','Dublin’de Long Room: sessiz bir kütüphane, tavana kadar eski kitaplar.','The Long Room in Dublin: a hushed library, old books up to the ceiling.',d=34),
 FACT('200.000','Dublin’deki Trinity College Long Room’da yaklaşık 200.000 eski kitap durur.','About 200,000 of the oldest books stand in the Long Room of Trinity College, Dublin.','Dublin',f='longroom-0'),
 I('forecast'),
 P('edcastle-0','Edinburgh Kalesi · İskoçya','Edinburgh Kalesi, geceye karşı beyazca aydınlık — kaya üstünde sessiz bir siluet.','Edinburgh Castle, white against the night — a quiet silhouette on its rock.'),
 P('heidelberg-2','Alte Brücke · Heidelberg','Heidelberg’de Eski Köprü ve tepedeki şato — nehre yansıyan ışıklar.','Heidelberg’s Old Bridge and the castle above — lights reflected in the river.'),
 P('bratislava-0','Bratislava Kalesi · Slovakya','Bratislava Kalesi mavi gecede — Tuna’nın üstünde beyaz bir yapı.','Bratislava Castle in the blue night — a white building above the Danube.'),
 I('clocks',**CL(TZ,['Dublin','Europe/Dublin',0,'Dublin'],['Heidelberg','Europe/Berlin',1,'Heidelberg'],['Edinburgh','Europe/London',0,'Edinburgh'])),
 P('xmas-bokeh-0','Işık bokeh · Noel','Bir çam dalında bulanık ışıklar — sıcak ve yumuşak bir gece.','Blurred lights on a pine branch — a warm, soft night.'),
 P('lantern-snow-1','Karla örtülü fener','Bir fenerin üstünde biriken kar — gecenin en küçük ışığı.','Snow piled on a lantern — the smallest light of the night.'),
 P('moonrise-snow-0','Ay doğuyor · karlı dağlar','Karlı bir dağın üstünde ay yükseliyor — dünyayı mavi bir ışık kaplıyor.','The moon rises over a snowy mountain — a blue light settles over the land.'),
 P('salzburg-fort-0','Hohensalzburg Kalesi · Salzburg','Hohensalzburg Kalesi alacakaranlıkta — Avrupa’nın en büyük ortaçağ kalelerinden biri.','Hohensalzburg Fortress at dusk — one of Europe’s largest medieval castles.'),
 P('krumlov-1','Český Krumlov · Çekya','Gece Český Krumlov: kıvrılan nehir, çatılar ve tepedeki şato.','Český Krumlov at night: the winding river, the rooftops and the castle on the hill.'),
 P('rothenburg-0','Markus Kulesi · Rothenburg','Rothenburg ob der Tauber’de Markus Kulesi, alacakaranlıkta mavi bir gökyüzünün altında.','The Markus Tower in Rothenburg ob der Tauber under a blue twilight sky.'),
 P('lubeck-2','Holstentor · Lübeck','Lübeck’in ortaçağ kapısı Holstentor gece — iki yuvarlak kulesi ve sakin bir meydan.','Lübeck’s medieval Holstentor gate at night — two round towers and a quiet square.'),
 I('sunmoon'),
])

# 5 ── 23:00–00:15 Gece Gökyüzü · The Night Sky (calm)
S('night-sky','23:00','+00:15','Gece Gökyüzü · The Night Sky — yeni ay haftasında kış göğü',[
 P('crescent-1','Yeni ay haftası · Ay’ın ince hilali','Ay’ın ince hilali — karanlık kısmı Dünya’dan yansıyan ışıkla belli belirsiz parlar.','A thin crescent — its dark side glows faintly with light reflected from the Earth.',d=34),
 FACT('Küllü ışık','Hilal ayın karanlık kısmındaki hafif ışık, Dünya’dan yansıyan güneş ışığıdır. Buna “earthshine” denir.','The faint glow on the dark part of a crescent Moon is sunlight reflected from the Earth — called earthshine.','Ay · The Moon',f='crescent-1'),
 P('geminid-0','Geminid meteorları · Kitt Peak','Geminid meteor yağmuru bir gözlemevinin üstünde — gökyüzüne çizilen ince çizgiler.','The Geminid meteor shower over an observatory — fine lines drawn across the sky.'),
 FACT('13–14 Aralık','Geminidler yılın en zengin meteor yağmurlarından biridir: iyi koşullarda saatte yaklaşık 120 meteor. Kaynağı bir kuyruklu yıldız değil, 3200 Phaethon adlı bir asteroittir. Bu yıl ay ince bir hilal — gökyüzü karanlık.','The Geminids are one of the richest meteor showers of the year: about 120 an hour in good conditions. Their source is not a comet but an asteroid, 3200 Phaethon. This year the Moon is a thin crescent — the sky stays dark.','Geminidler · Geminids',f='geminid-0'),
 I('sunmoon'),
 P('orionneb-0','Orion Bulutsusu · Hubble','Orion Bulutsusu, Hubble Uzay Teleskobu’nun gözünden — yıldızların doğduğu gaz bulutu.','The Orion Nebula through the Hubble Space Telescope — a cloud of gas where stars are born.',d=34),
 P('pleiades-0','Ülker · Pleiades','Ülker yıldız kümesi (Pleiades): genç, mavi yıldızlar ve onları saran ince toz.','The Pleiades (Ülker) star cluster: young blue stars wrapped in fine dust.'),
 FACT('~444 ışık yılı','Ülker kümesi yaklaşık 444 ışık yılı uzakta ve yalnızca yaklaşık 100 milyon yaşında — yıldızlar için çok genç. Kış akşamlarında çıplak gözle görülür.','The Pleiades are about 444 light-years away and only about 100 million years old — very young for stars. They are visible to the naked eye on winter evenings.','Ülker · Pleiades',f='pleiades-0'),
 P('andromeda-0','Andromeda Galaksisi','Andromeda Galaksisi — 2,5 milyon ışık yıl ötede bir yıldız adası.','The Andromeda Galaxy — an island of stars 2.5 million light-years away.'),
 P('milkyway-alps-0','Samanyolu, La Silla · Şili','Karlı bir tepede Samanyolu ve gözlemevi kubbeleri — ESO’nun La Silla gözlemevi.','The Milky Way over a snowy ridge and observatory domes — ESO’s La Silla Observatory.'),
 I('clocks',**CL(TZ,['Santiago','America/Santiago',-3,'Santiago'],['Tokyo','Asia/Tokyo',9,'Tokyo'],['Reykjavik','Atlantic/Reykjavik',0,'Reykjavik'])),
 P('saturn-2','Satürn · Cassini','Satürn ve halkaları, Cassini uzay aracından — bu kış akşamları güney göğünde görülebilir.','Saturn and its rings, from the Cassini spacecraft — visible this winter in the southern evening sky.'),
 P('jupiter-0','Jüpiter’in bulutları · Juno','Jüpiter’in mavi girdapları, Juno uzay aracının gözünden.','Jupiter’s blue swirls, seen by the Juno spacecraft.'),
 P('moon-halo-1','Ay halesi · Manitoba','Ay’ın çevresinde 22 derecelik halka — yüksek bulutlardaki buz kristallerinin ışığı kırması.','A 22° ring around the Moon — high-cloud ice crystals bending its light.'),
 P('crescent2-1','Wawel Kalesi ve ay · Krakov','Krakov’da Wawel Kalesi’nin üstünde alacakaranlıkta bir hilal.','A crescent moon above Wawel Castle in Kraków at twilight.'),
 FACT('21 Aralık','Kuzey Yarımküre’de yılın en uzun gecesi 21 Aralık’ta — kış gündönümü. Ondan sonra günler yeniden uzamaya başlar.','The longest night of the year in the Northern Hemisphere is on 21 December — the winter solstice. After it the days begin to lengthen again.','Kış gündönümü · Winter solstice'),
 P('crescent-0','Hilal ve küllü ışık · Ay','Dünya’dan yansıyan ışıkla belirginleşen ince hilal.','A thin crescent, its dark side revealed by light reflected from the Earth.'),
 P('pillars-0','Işık sütunları · Kış gecesi','Soğuk havada buz kristalleri, şehir ışıklarını gökyüzüne doğru sütunlar gibi uzatıyor.','In the cold, ice crystals stretch lights into pillars reaching toward the sky.'),
])

# 6 ── 00:15–01:45 Kuzey Işıkları · Aurora (very calm)
S('aurora-night','+00:15','+01:45','Kuzey Işıkları ve Uyku Öncesi Sessizlik · Aurora and a Quiet Night',[
 P('aurora-ice-1','Kuzey ışıkları · İzlanda','İzlanda’da karlı ovanın üstünde yeşil kuzey ışıkları.','Green northern lights over a snowy plain in Iceland.',d=34),
 P('aurora-sky-2','Kulübe ve aurora','Karla örtülü bir kulübenin penceresinde ışık, üstünde yeşil kuzey ışıkları.','A lit window in a snow-covered cabin, green northern lights above.'),
 P('aurora-sweden-1','Abisko · İsveç','İsveç’te Abisko üzerinde yeşil bir ışık şeridi — dağın üstünden akıyor.','A ribbon of green light over Abisko in Sweden — flowing across the mountain.'),
 FACT('~100 km','Kuzey ışıkları yaklaşık 100 km yükseklikte oluşur: Güneş’ten gelen yüklü parçacıklar atmosferdeki oksijen ve azota çarpar. Yeşil renk oksijenden gelir.','Auroras form about 100 km up: charged particles from the Sun hit oxygen and nitrogen in the atmosphere. The green comes from oxygen.','Aurora',f='aurora-ice-1'),
 P('cabin-aurora-0','Kulübe ve aurora · Alaska','Alaska’da bir kulübenin üstünde kuzey ışıkları — kar, sessizlik ve yıldızlar.','Northern lights over a cabin in Alaska — snow, silence and stars.'),
 P('aurora-sky-3','Gölde aurora','Dağların ve göldeki yansımasının üstünde soluk yeşil bir kuzey ışığı.','A pale green aurora above the mountains and their reflection in the lake.'),
 I('now'),
 P('snowy-church-0','Işık kilisesi · İzlanda','İzlanda’da küçük bir beyaz kilisenin üstünde kuzey ışıkları.','Northern lights above a small white church in Iceland.'),
 P('aurora-sweden-3','Abisko Milli Parkı · İsveç','Abisko Milli Parkı’nda kıvrılan yeşil bir aurora — gökyüzünde yavaş bir dans.','A curling green aurora in Abisko National Park — a slow dance in the sky.'),
 P('aurora-tromso-0','Kış gecesi · Kuzey ışıkları','Kar, çıplak bir ağaç ve gökyüzünde dalgalanan yeşil ve mor ışık.','Snow, a bare tree and green and violet light rippling across the sky.'),
 I('forecast'),
 P('milkyway-alps-0','Samanyolu, La Silla · Şili','Karlı bir tepede Samanyolu ve gözlemevi kubbeleri — ESO’nun La Silla gözlemevi.','The Milky Way over a snowy ridge and observatory domes — ESO’s La Silla Observatory.'),
 I('sunmoon'),
 P('orionneb-0','Orion Bulutsusu · Hubble','Orion Bulutsusu, Hubble Uzay Teleskobu’nun gözünden — yıldızların doğduğu gaz bulutu.','The Orion Nebula through the Hubble Space Telescope — a cloud of gas where stars are born.'),
 P('moonrise-snow-0','Ay doğuyor · karlı dağlar','Karlı bir dağın üstünde ay yükseliyor — dünyayı mavi bir ışık kaplıyor.','The moon rises over a snowy mountain — a blue light settles over the land.'),
 P('pleiades-0','Ülker · Pleiades','Ülker yıldız kümesi (Pleiades): genç, mavi yıldızlar ve onları saran ince toz.','The Pleiades (Ülker) star cluster: young blue stars wrapped in fine dust.'),
 P('lantern-snow-1','Karla örtülü fener','Bir fenerin üstünde biriken kar — gecenin en küçük ışığı.','Snow piled on a lantern — the smallest light of the night.'),
 P('andromeda-0','Andromeda Galaksisi','Andromeda Galaksisi — 2,5 milyon ışık yıl ötede bir yıldız adası.','The Andromeda Galaxy — an island of stars 2.5 million light-years away.'),
])
json.dump(dict(_note='Thursday 10 Dec 2026 evening, Rev 121. M is alone (no name cards). A new December angle on the Lounge 777 penthouse jazz house: "Kış Işıkları" — 56 new d10-* Commons photos (nothing from 3–9 Dec): European Christmas-season squares (Helsinki, Strasbourg, Lyon, Tallinn, Colmar, Brussels, Salzburg, Bruges, Tivoli, Vienna, Münster), rivers and bridges at dusk (Budapest, London, Paris, Ghent, Lucerne, Florence, Bergen), warm windows in the snow (Shirakawa-gō, Tromsø, Reine, Namche Bazaar), stone and silence (Oxford, Cambridge, Dublin, Edinburgh, Heidelberg, Bratislava), the winter night sky in the new-moon week (earthshine, Geminids, Orion Nebula, Pleiades, Andromeda, Saturn) and auroras. Live info cards mixed in; calm generators from 21:45. No quizzes, no YouTube, no football, no name cards.',rev=REV,sets=sets),open('/workspace/tv-pages/days/%s.json'%DATE,'w'),ensure_ascii=False,indent=1)
n=sum(len(s['items']) for s in sets); print('sets',len(sets),'items',n)
for s in sets: print(s['id'],s['from'],s['until'],len(s['items']),sum(i['d'] for i in s['items'])//60,'min loop')
