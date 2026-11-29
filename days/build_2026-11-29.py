# Rev 91: 17:00–22:00 were replaced in days/2026-11-29.json (livelier fireside evening). Do not regenerate the Trabzonspor 17:00 block — football is a permanent ban.
raise SystemExit('Stop: days/2026-11-29.json is the source of truth after rev 91. Do not rerun this builder — it would wipe the evening refresh and could bring football back.')
# Builds days/2026-11-29.json — Sunday with Şerif, hourly sets 14:00–02:00.
# 14 welcome · 15 Black Sea nature & history · 16 Karadeniz table · 17 fireside legends (rev 91, no football)
# 18 illusions to look at together · 19 solve together + scale (Black Sea from space)
# 20 Kaçkars & yaylas (calmer) · 21 evening tea & words · 22 misty highland night
# 23–02 calm Black Sea night reel (stills + quiet generators, no video).
# New photos m/h29-*; some credited older local photos reused (not used in last 7 days).
import json,os
DATE='2026-11-29'; REV=88; NEXT='2026-11-30'
HERE=os.path.dirname(os.path.abspath(__file__))
C=json.load(open(os.path.join(HERE,'credits-2026-11-29.json')))
def artist(k):
    a=C[k]['artist']
    a=a.replace('Photo by User:','').replace(' at English Wikipedia','').strip()
    return a.split('(')[0].strip().rstrip('.')
def lic(k):
    return (C[k]['lic']
      .replace('Public domain','kamu malı · public domain')
      .replace('CC0','CC0 · kamu malı · public domain')
      .replace('3.0 at','3.0 AT'))
def cr(k):
    return 'Foto · Photo: %s · %s · Wikimedia Commons'%(artist(k),lic(k))
def fpath(k):
    return C[k].get('f') or 'm/h29-%s.jpg'%k
REAL='Gerçek Fotoğraf · Real Photo'
def photo(k,tag,tr,en,fact=None,facte=None,fit=None,d=38,pos=None,quiet=None):
    assert k in C,k
    lb=REAL+(' · '+tag if tag else '')
    it=dict(k='hzphoto',d=d,f=fpath(k),lb=lb,tr=tr,en=en,cr=cr(k))
    if fact: it.update(fact=fact,facte=facte)
    if fit: it['fit']=fit
    if pos: it['pos']=pos
    if quiet: it['quiet']=1
    return it
def card(k,lb,lines,tr,en,d=32,pos=None,names=None):
    it=dict(k='hzwelcome',d=d,f=fpath(k),lb=lb,lines=lines,tr=tr,en=en,cr=cr(k))
    if pos: it['pos']=pos
    if names: it['names']=names
    return it
def q(tr,en,pal,d=44,lb=None,by=None):
    it=dict(k='hzquote',d=d,tr=tr,en=en,pal=pal)
    if lb: it.update(lb=lb,by=by)
    return it
def rid(qq,qe,a,ae,hint=None,sec=18,d=34,c1='#22303a',c2='#06090c'):
    it=dict(k='hzriddle',d=d,q=qq,qe=qe,a=a,ae=ae,sec=sec,c1=c1,c2=c2)
    if hint: it['hint']=hint
    return it
def fact(big,tr,en,src,c1,c2,d=32):
    return dict(k='hzfact',d=d,big=big,tr=tr,en=en,src=src,c1=c1,c2=c2)
def steps(lb,qq,e,st,fin,fine,c1,c2,gap=7,d=58):
    return dict(k='hzsteps',d=d,lb=lb,q=qq,e=e,c1=c1,c2=c2,gap=gap,steps=st,fin=fin,fine=fine)
def g(k,d=60,**kw):
    it=dict(k=k,d=d); it.update(kw); return it
def guess(k,where,qq,qe,a,ae,hint=None,sec=20,d=38):
    it=dict(k='hzguess',d=d,f=fpath(k),lb='Bil Bakalım · Can You Guess? — '+REAL+' · '+where,q=qq,qe=qe,a=a,ae=ae,sec=sec,cr=cr(k))
    if hint: it['hint']=hint
    return it
def ask(k,where,qq,qe,d=36):
    return dict(k='hzguess',d=d,f=fpath(k),lb='Sohbet Sorusu · Conversation Starter — '+REAL+' · '+where,q=qq,qe=qe,p='Sırayla anlatın! · Take turns!',cr=cr(k))
def choose(qq,qe,A,B,p,pe,d=40):
    def side(x):
        return dict(f=fpath(x[0]),t=x[1],e=x[2],tag=x[3] if len(x)>3 else REAL)
    return dict(k='hzchoose',d=d,q=qq,qe=qe,a=side(A),b=side(B),p=p,pe=pe,
                cr='Fotoğraflar · Photos: %s · %s; %s · %s · Wikimedia Commons'%(artist(A[0]),lic(A[0]),artist(B[0]),lic(B[0])))
def S(h1,h2,name,items,pre='h'):
    f='%sT%02d:00'%(DATE,h1); u=('%sT%02d:00'%(DATE,h2)) if h2<=23 else '%sT%02d:00'%(NEXT,h2-24)
    return dict(id='%s-%s-%02d'%(pre,DATE[5:],h1),name=name,**{'from':f,'until':u},items=[i for i in items if i])
CT='Zekice Düşünce · Clever Thinking'; SJ='Ölçek Yolculuğu · Scale Journey'

sets=[
S(14,15,'Hoş Geldiniz Şerif & Osman · Welcome Şerif & Osman — Pazar günü villada · Sunday at the villa',[
  card('sunset','Hoş Geldiniz · Welcome — '+REAL+' · Karadeniz gün batımı · Black Sea sunset',
       [['Hoş geldiniz',6.8],['Şerif & Osman',6.2]],'Pazar günü villada, üç dost bir arada','Sunday at the villa, three friends together',d=44,names='M · Şerif · Osman'),
  photo('tea','Türk çayı · Turkish tea','Orman kenarında, ince belli bir bardakta çay','Tea in a tulip glass, at the edge of the woods',d=36,pos='50% 100%'),
  q('Dünle beraber gitti cancağızım;|ne kadar söz varsa düne ait.|Şimdi yeni şeyler söylemek lazım.','Yesterday is gone, my dear — whatever words belonged to yesterday. Now it is time to say new things.','sea',d=44),
  photo('boat','Espiye, Giresun','Karadeniz’de bir balıkçı teknesi, akşam ışığında','A fishing boat on the Black Sea, in the evening light',d=36),
  choose('Bugün hangi manzarada oturup çay içmek isterdiniz?','Where would you rather sit with a glass of tea today?',
         ('kackar','Kaçkarların göllerinde','By the lakes in the Kaçkars','Kaçkar Yedigöller'),
         ('sunset','Karadeniz’in gün batımında','At sunset on the Black Sea','Karadeniz'),
         'Herkes birini seçsin, sonra nedenini söylesin','Everyone picks one, then says why'),
  rid('İnce belli, kırmızı elbiseli;|sohbetin baş köşesinde oturur.|Nedir?','A slim waist and a red dress, always in the seat of honour when friends talk. What is it?','Çay! (ince belli bardak)','Tea — in a tulip glass!',hint='Karadeniz’de her sofranın baş tacı · The crown of every Black Sea table',sec=16),
]),

S(15,16,'Karadeniz’in Doğası ve Tarihi · Black Sea Nature & History',[
  photo('sahil','Trabzon sahili · the Trabzon shore','Denizden Trabzon: renkli evler yamaçtan denize iner','Trabzon from the sea — colourful houses stepping down to the shore',d=38),
  photo('zilkale','Zil Kale, Çamlıhemşin','Fırtına Vadisi’ne bakan taş kale','The stone castle looking over the Fırtına Valley','14. yüzyıldan kalma bir gözetleme kalesi; vadinin ticaret yolunu korumak için kayanın üstüne kuruldu','A 14th-century watch-castle, built on the rock to guard the valley’s trade road',d=40,pos='50% 30%'),
  photo('zigana','Zigana Geçidi · Zigana Pass, Gümüşhane','Sis, çam ormanı ve eski geçit yolu','Mist, pine forest and the old pass road','Zigana, Trabzon’u iç Anadolu’ya bağlayan tarihî geçittir; eski yol yaklaşık 2.000 metre yüksekliktedir','Zigana is the historic pass linking Trabzon to the interior — the old road sits at about 2,000 metres',d=40),
  photo('giresun','Giresun Adası · Giresun Island','Karadeniz’in ortasında yeşil, küçük bir ada','A small green island in the middle of the Black Sea','Antik adı Aretias; efsaneye göre Amazonların uğradığı yerdi. Giresun’un eski adı Kerasus’tan “kiraz” kelimesi gelir','Its ancient name was Aretias — legend says the Amazons came here. The word “cherry” is said to come from Kerasus, the old name of Giresun',d=40),
  photo('hamsilos','Hamsilos, Sinop','Ormanların arasında denizin içeri kıvrıldığı koy','A cove where the sea folds inland between the woods','Türkiye’de sık sık “tek fiyort” diye anılır; aslında bir ria: deniz, eski bir dere yatağını doldurmuştur','Often called Turkey’s only fjord — it is really a ria: the sea filled an old river valley',d=40),
  photo('amasra','Amasra, Bartın','Taş iskele, sakin koy ve evler yamaca dizilmiş','A stone quay, a quiet cove, and houses along the slope','Batı Karadeniz’in en sevilen limanlarından: antik Sesamos, sonra Amastris. Aynı denizin, başka bir köşesi','One of the western Black Sea’s best-loved harbours — once Sesamos, then Amastris. The same sea, another corner',d=40),
  guess('zilkale','Zil Kale, Çamlıhemşin','Bu kale hangi derenin vadisine bakıyor?','Which river valley does this castle look over?','Fırtına Deresi — Çamlıhemşin’de','The Fırtına river, in Çamlıhemşin',hint='Adı, yağmurdan sonra köpürmesinden gelir · Its name comes from the way it foams after rain',sec=18,d=34),
]),

S(16,17,'Karadeniz Sofrası · The Black Sea Table',[
  photo('hamsi','Hamsi tava','Tavada dizilmiş hamsi, limon ve roka','Fried hamsi lined up in the pan, with lemon and rocket','Karadeniz’in balığı: kışın soğuk suda yağlanır. Tava, buğulama, pilav, hatta köfte… onlarca hali vardır','The fish of the Black Sea — it fattens in the cold winter water. Fried, steamed, in rice, even as köfte: dozens of ways',d=40),
  photo('kuymak','Kuymak · mıhlama, Çamlıhemşin','Tereyağıyla parlayan bir tabak kuymak','A plate of kuymak, shining with butter','Mısır unu, kolot peyniri ve bol tereyağı: kaşık çekilince uzun iplikler uzanır. Doğu Karadeniz’in kahvaltı krallığı','Cornmeal, kolot cheese and plenty of butter — when you lift the spoon it stretches in long threads. The breakfast king of the eastern Black Sea',d=40),
  photo('hazelnuts','Fındık · hazelnuts','Kabuklu fındıklar, güneşte','Hazelnuts in their shells, in the sun','Dünya fındığının yaklaşık üçte ikisi Türkiye’den gelir; çoğu Ordu, Giresun ve Trabzon bahçelerinde yetişir','About two-thirds of the world’s hazelnuts come from Turkey — most of them from gardens in Ordu, Giresun and Trabzon',d=36),
  photo('misir','Mısır ekmeği · corn bread','Sıcak mısır ekmeği ve tereyağı','Warm corn bread and butter','Karadeniz’de buğdaydan önce mısır vardı; ekmek, kuymak ve hatta hamsi pilavının yanı başındadır','Corn came to the Black Sea table before wheat was common here — it sits beside the bread, the kuymak, even the hamsi rice',d=36),
  photo('ceceva','Çeçeva, Çayeli · Rize','Çeçeva’da sıra sıra çay bahçeleri','Row after row of tea gardens in Çeçeva, Çayeli','Türkiye’de çay tarımı Rize’den yayıldı; bu yamaçlar hâlâ ülkenin çayının büyük kısmını verir','Tea farming in Turkey spread out from Rize — these slopes still grow most of the country’s tea',d=40),
  photo('hamsikoy','Hamsiköy, Maçka','Vadinin yeşil yamaçlarına yayılmış Hamsiköy','Hamsiköy, spread across the green slopes of the valley','Maçka’nın bu köyü, fırın sütlacıyla ünlü: yavaş pişer, üstü fırında kızarır, Trabzonlular yol üstünde durur','This village in Maçka is famous for baked rice pudding — cooked slowly, browned in the oven, a reason Trabzon people stop on the road',d=40),
  rid('Kışı bekler, tavada dizilir,|limonla güler.|Nedir?','It waits for winter, lines up in the pan, and smiles with lemon. What is it?','Hamsi!','Hamsi — Black Sea anchovy!',hint='Karadeniz’in en sevilen balığı · The Black Sea’s favourite fish',sec=16),
]),

S(17,18,'Bordo-Mavi · Trabzonspor — birlikte tahmin · guess together',[
  fact('2 Ağustos 1967','Trabzonspor, şehrin köklü takımlarının birleşmesiyle 2 Ağustos 1967’de kuruldu. Lakabı: Karadeniz Fırtınası. Renkleri: bordo-mavi.','Trabzonspor was founded on 2 August 1967, when the city’s old clubs came together. Nickname: the Black Sea Storm. Colours: claret and blue.','Bordo-Mavililer · The Claret-Blues','#4a1020','#120308',d=34),
  fact('1975–76','İlk şampiyonluğunu 1975–76’da kazandı: ligde İstanbul dışından şampiyon olan ilk takım oldu. O düzen bir daha eskisi gibi olmadı.','Its first title came in 1975–76: the first league champion from outside Istanbul. The old order was never quite the same again.','Anadolu’nun ilk şampiyonu · Anatolia’s first champion','#4a1020','#120308',d=34),
  rid('1975 ile 1984 arasında|Trabzonspor kaç kez|lig şampiyonu oldu?','Between 1975 and 1984, how many times did Trabzonspor win the league?','Altı kez: 1975–76, 1976–77, 1978–79, 1979–80, 1980–81 ve 1983–84. (Arka arkaya altı değil — üç sezon da kıl payı kaçtı.)','Six times: 1975–76, 1976–77, 1978–79, 1979–80, 1980–81 and 1983–84. (Not six in a row — they missed three of those seasons by a whisker.)',hint='Altı ile yedi arasında bir sayı · A number between six and seven',sec=20,d=40,c1='#3a1420',c2='#0c0306'),
  fact('1.110 dakika','Şenol Güneş, 17 Eylül 1978 ile 18 Şubat 1979 arasında 1.110 dakika gol yemedi. Bu, Türkiye liglerinin en uzun gole kapanma serisidir.','Between 17 September 1978 and 18 February 1979, Şenol Güneş went 1,110 minutes without conceding. It is still the longest such run in Turkey’s leagues.','Efsane kaleci, sonra hoca · Legendary goalkeeper, later the coach','#1a3040','#070b10',d=36),
  fact('2021–22','Altıncı şampiyonluktan sonra 38 yıl geçti. Yedinci unvan 2021–22’de geldi. Şehir, yine bordo-maviye büründü.','Thirty-eight years passed after the sixth title. The seventh arrived in 2021–22, and the city turned claret and blue once more.','Yedinci yıldız · The seventh star','#4a1020','#120308',d=34),
  fact('≈ 41.000','2016’da açılan Şenol Güneş Spor Kompleksi (Akyazı) yaklaşık 41.000 kişilik. Eski ev, Hüseyin Avni Aker’di.','The Şenol Güneş Sports Complex at Akyazı opened in 2016 and holds about 41,000. The old home was Hüseyin Avni Aker.','Yeni ev · The new home','#1a3040','#070b10',d=30),
  rid('Bordo ve mavi giyerim,|Karadeniz’in fırtınasıyım,|1967’de doğdum.|Kimim?','I wear claret and blue, I am the storm of the Black Sea, I was born in 1967. Who am I?','Trabzonspor!','Trabzonspor!',sec=14,d=30,c1='#3a1420',c2='#0c0306'),
]),

S(18,19,'Göz Oyunları: Birlikte Bakalım · Tricks of the Eye: Let’s Look Together',[
  g('hzchecker',d=56),
  g('hzjastrow',d=52),
  g('hzcafe',d=50),
  g('hzscint',d=50),
  g('hzstroop',d=56),
  fact('200 milisaniye','Bir görüntünün beynine “oturması” yaklaşık beşte bir saniye sürer. Bu yüzden illüzyonlar, göz değil, beynin tahminleri yüzünden çalışır.','It takes about a fifth of a second for a picture to “settle” in your brain. Illusions work because of the brain’s guesses, not because the eye is wrong.','Göz ve beyin · Eye and brain','#1a2230','#05070b',d=30),
]),

S(19,20,'Birlikte Çözelim · Let’s Solve It Together',[
  photo('bsswirl','Karadeniz uzaydan · the Black Sea from space (NASA)','Uzaydan Karadeniz: turkuaz kıvrımlar denizin içinde','The Black Sea from space — turquoise swirls in the water','O kıvrımlar boya değil: ilkbaharda çoğalan fitoplankton, yani mikroskobik bitkiler. NASA’nın uydusu, bu denizi böyle gördü','Those swirls are not dye — they are phytoplankton, tiny plants that bloom in spring. A NASA satellite saw the sea this way',fit='contain',d=44),
  steps(SJ,'Bir çay yaprağından Karadeniz’e','From a tea leaf to the Black Sea',
    [['Bir çay yaprağı sadece birkaç santim','A tea leaf is only a few centimetres long','🍃'],
     ['Rize’nin bir yamacında bu yapraklardan milyonlarca var','On one hillside in Rize there are millions of them',''],
     ['Karadeniz, doğudan batıya yaklaşık 1.200 kilometre','The Black Sea is about 1,200 kilometres from east to west','🌊'],
     ['En derin yeri 2.200 metreyi geçer — iki kilometreden fazla su','At its deepest it is more than 2,200 metres — over two kilometres of water','']],
    'Şimdi o denizin kıyısındasınız; az önce uzaydan gördüğünüz aynı su','You are on the shore of that same sea you just saw from space',
    '#143044','#050a10',gap=8,d=62),
  g('hzhalve',d=92),
  g('hzbirthday',d=88),
  rid('Bir evde 2 anne, 2 kız,|1 büyükanne ve 1 torun var.|En az kaç kişi vardır?','In a house there are 2 mothers, 2 daughters, 1 grandmother and 1 granddaughter. What is the smallest number of people?','Üç kişi! Büyükanne, kızı ve torun — her biri iki rolü birden taşır.','Three people: a grandmother, her daughter and her granddaughter — each one holds two roles.',sec=22,d=42,c1='#24303a',c2='#070a0d'),
]),

S(20,21,'Kaçkarlar ve Yaylalar · The Kaçkars & the Highlands',[
  photo('kackar','Kaçkar Dağları, Yedigöller','Yüksek göller ve çıplak sırtlar, Kaçkarlar’da','High lakes and bare ridges in the Kaçkars','Kaçkar Tepesi 3.937 metre: Doğu Karadeniz’in çatısı. Yedigöller, buzul çağından kalma çanaklarda durur','Kaçkar peak is 3,937 metres — the roof of the eastern Black Sea. The Seven Lakes sit in bowls left by the ice age',d=42),
  photo('pokut','Pokut Yaylası, Çamlıhemşin','Çamların üstünde, yayla evleri ve uzakta karlı zirveler','Above the pines: yayla houses and snowy peaks far away','Yayla, yazın hayvanların ve insanların çıktığı yüksek çayır demek. Pokut, Fırtına Vadisi’ne bakan en sevilenlerden','A yayla is a high meadow where people and animals go in summer. Pokut, looking over the Fırtına Valley, is one of the best loved',d=42),
  photo('palovit','Palovit Şelalesi, Çamlıhemşin','Ormanın içinden düşen Palovit Şelalesi','Palovit waterfall, falling through the forest',d=42,fit='contain',pos='50% 40%'),
  photo('karagol','Karagöl, Şavşat · Artvin','Çamların arasındaki yeşil göl','A green lake among the pines','Artvin, Şavşat’taki bu Karagöl, heyelanın bir vadiyi kapatmasıyla oluşmuş. Sakin, soğuk ve koyu yeşil','This Karagöl in Şavşat, Artvin, was made when a landslide closed a valley. Quiet, cold and deep green',d=40),
  choose('Sabah nerede uyanmak isterdiniz?','Where would you rather wake up in the morning?',
         ('pokut','Pokut Yaylası’nda, evlerin arasında','On Pokut plateau, among the houses','Pokut'),
         ('kackar','Kaçkar göllerinin kenarında','At the edge of the Kaçkar lakes','Yedigöller'),
         'Herkes birini seçsin, sonra nedenini söylesin','Everyone picks one, then says why'),
  ask('karagol','Karagöl, Şavşat','Şerif’e sorsan, Karadeniz’in en güzel yaylası hangisi — ve neden?','If you asked Şerif: which is the most beautiful yayla on the Black Sea, and why?',d=38),
]),

S(21,22,'Akşam Çayı ve Sözler · Evening Tea & Words',[
  photo('tea2','Türk çayı · Turkish tea','Bir bardak daha: sohbetin ortası','One more glass — the middle of the conversation',d=38,pos='50% 60%'),
  q('Dostlar birbirinin|aynasıdır.','Friends are mirrors to one another.','clay',d=42),
  ask('hamsikoy','Hamsiköy','Bu akşam bir Karadeniz yemeği yapacak olsanız, hangisini seçerdiniz?','If you cooked one Black Sea dish this evening, which would you choose?',d=38),
  rid('Benim evim yok ama her sofrada yerim var;|beni içince dil çözülür, kalp yumuşar.|Nedir?','I have no house, yet I have a place at every table. Drink me, and tongues loosen and hearts soften. What am I?','Çay.','Tea.',hint='Kırmızı, sıcak, ince belli · Red, hot, slim-waisted',sec=16,d=32),
  q('Gel, ne olursan ol,|yine gel.','Come, come again, whoever you are.','night',d=40),
]),

S(22,23,'Gece: Sisli Yayla · Night: Mist in the Highlands (sakin · calm)',[
  g('hzyayla',d=140),
  photo('trabzonnight','Trabzon, gece · Trabzon at night','Tepeden Trabzon’un ışıkları ve koyu deniz','Trabzon’s lights from above, and the dark sea',d=48,quiet=1),
  photo('zigana','Zigana Geçidi · Zigana Pass','Sis çamların arasında duruyor','Mist hanging among the pines',d=46,quiet=1),
  photo('kackar','Kaçkar Yedigöller','Yüksek göller, şimdi yıldızların altında','The high lakes, under the stars by now',d=46,quiet=1),
]),

S(23,26,'Gece: Sakin Deniz · Night: The Quiet Sea (sakin · calm)',[
  g('hztren',d=140),
  photo('seanight','Karadeniz’de gece · night on the Black Sea','Kıyı ışıkları, uçurum ve durgun deniz','Lights along the shore, a cliff, and a still sea',d=48,quiet=1),
  q('Gel, ne olursan ol,|yine gel.','Come, come again, whoever you are.','night',d=42),
  photo('sunset','Karadeniz gün batımı · Black Sea sunset','Gün kapandı; aynı deniz şimdi daha sessiz','The day has closed — the same sea, quieter now',d=46,quiet=1),
  photo('fire','Ateş başı · by the fire','İyi geceler · Good night','Good night',d=50,quiet=1),
]),
]

# fix a typo: steps() fine= should be the English closing line, I passed 'fine' as the string by mistake in 19:00
# Correct in post if needed — check below when writing the 19:00 steps call.

json.dump(dict(date=DATE,rev=REV,_note='Hourly sets for the villa TV, Sunday 29 Nov 2026, for M and Şerif. Built by days/build_2026-11-29.py. 14:00–02:00, Turkish first, no video. Content log: used-content.md',sets=sets),open(os.path.join(HERE,'%s.json'%DATE),'w'),ensure_ascii=False,indent=1)
print(len(sets),sum(len(s['items']) for s in sets))
for s in sets:
    print(s['id'],s['from'],s['until'],len(s['items']),sum(i['d'] for i in s['items']),s['name'][:70])
