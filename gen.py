#!/usr/bin/env python3
# Midnight Rail edition: dark masthead, 3 heroes, 12 small cards,
# map bottom-left, dark ALSO ledger bottom-right. Friday 4 Dec 2026.
from PIL import Image, ImageDraw, ImageFont
import math, os
W = H = 1024
INK=(16,20,32); NAVY=(10,24,54); NAVY2=(16,38,78); PAPER=(252,250,244)
CREAM=(246,240,224); RED=(192,26,38); TEAL=(10,112,108); GOLD=(198,140,24)
GREY=(92,96,108); SKY=(206,226,240)
SER="/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERr="/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SAN="/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANB="/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
def F(p,s): return ImageFont.truetype(p,int(s))
img=Image.new("RGB",(W,H),CREAM); d=ImageDraw.Draw(img)
M=12; CW=W-2*M
def tw(t,f): return d.textlength(t,font=f)
def wrap(t,f,mw):
    out=[]; cur=""
    for w in t.split():
        s=(cur+" "+w).strip()
        if tw(s,f)<=mw or not cur: cur=s
        else: out.append(cur); cur=w
    if cur: out.append(cur)
    return out
def T(x,y,t,f,fill=INK,anchor=None): d.text((x,y),t,font=f,fill=fill,anchor=anchor)
BADGE={"OFFICIAL":NAVY2,"REPORTED":TEAL,"CLAIM":RED,"CONFIRMED":(24,108,54),"TODAY":(150,102,10)}
# n, kicker, status, source, headline, deck, chip, scene, lon, lat
CARDS=[
(1,"INDONESIA · PAPUA","OFFICIAL","Reuters · AP","Papua death toll 62, plus 2 in Kendari","Police said Friday: 69 injured, 11,111 displaced; Wamena 39 dead. Main unrest was 1–2 Dec.","62 DEAD","mount",138,-4),
(2,"IRAN · HORMUZ","CLAIM","AP · Arab News","CLAIM: 3 tankers hit mines, burned","IRGC claimed Friday 3 tankers struck mines overnight — 2 north of Khasab, 1 near Musandam. Unverified; no names or casualties.","3 TANKERS","ship",56.5,26.5),
(3,"UNITED STATES · JOBS","OFFICIAL","Reuters · BLS","US payrolls fall 6,000 in November","Far below the +90,000 Reuters forecast. Jobless rate 4.1% → 4.0% as workforce shrank; October revised to +144,000.","−6,000","chart",-77,39),
(4,"RUSSIA · SAROV","OFFICIAL","Reuters · AP","5 dead at Sarov weapons centre","Thu-night blast disclosed Fri: gunpowder self-detonated in conventional ammo plant. Radiation normal.","5 DEAD","plant",43,55),
(5,"UKRAINE · WAR","REPORTED","Reuters · Ukraine Gen. Staff","Ukraine hits Sverdlov explosives plant","Overnight into Fri at Dzerzhinsk; 53rd GRAU Arsenal also targeted. Governor: 2 sites damaged.","DRONES","drone",43.5,56.2),
(6,"GAZA · AID","REPORTED","Anadolu · ANTARA","Gaza camps called 'disaster zones'","Winter committee Fri urged move to higher ground. 22,500 flooded tents announced Thu.","DISASTER ZONES","tent",34.3,31.5),
(7,"RUSSIA · UK/FRANCE","CONFIRMED","Reuters · AP","Transcript row: UK envoy says 'fake'","Nigel Casey at Russia MFA Fri; France summoned senior Russian official. Alleged call 16 Oct.","FAKE?","doc",37.6,55.7),
(8,"INDIA · RATES","OFFICIAL","RBI · Reuters","RBI raises repo rate to 6.00%","Friday +50bp from 5.50%, MPC 5–1. Oct inflation 6.09%, above 6% cap; calibrated tightening.","6.00%","bank",77,28.6),
(9,"MARKETS · CRYPTO","TODAY","CoinDesk · Reuters","Bitcoin tests $50,000 Friday","Snapshot ~$51,100, lowest since Aug 2024 — not a close. Spot ETFs lost $715.6m Thu.","~$51,100","coin",-74,40.7),
(10,"TECH · OPENAI","REPORTED","WSJ · Investopedia","OpenAI revenue ~$50bn, flat 2 months","WSJ Fri: annualised to end-Nov, ~20% under Q4 target. Nvidia ~−4% early; AI shares pressured.","$50bn","chip",-122,37.7),
(11,"S. KOREA · COURTS","CONFIRMED","Reuters · Yonhap","Yoon sentence cut 30 → 23 years","Seoul appeal court Fri, N. Korea drone case. Kim Yong-hyun 23 yrs; Yeo In-hyung 10 yrs.","30→23","court",127,37.5),
(12,"N. KOREA · SUBMARINE","REPORTED","Reuters · Yonhap","Nuclear sub nears final build stage","S. Korean intel disclosed Fri: 8,700-ton boat's exterior nearly done; reactor unclear.","8,700t","sub",125.7,39.5),
(13,"SAUDI · HOUTHI","REPORTED","Al Jazeera · SPA","Saudi downs Houthi cruise missile","Toward Riyadh region Fri, 2nd straight night. Debris injuring 4 was Thursday.","2ND NIGHT","missile",46.7,24.6),
(14,"UKRAINE · KYIV","REPORTED","Reuters · SRN News","Kyiv day of mourning; power rationed","Mayor declared Fri mourning; city sometimes gets 700MW of 1,600MW needed.","700MW","city",30.5,50.4),
(15,"S. AMERICA · MERCOSUR","REPORTED","Reuters · CNA","Mercosur leaders meet in Montevideo","Friday summit amid Milei–Lula tension and row over collective vs solo trade deals.","MONTEVIDEO","globe",-56,-35),
]
ALSO=[
"OECD lifts world growth to 3.2% in 2026, 3.3% in 2027–28 — OECD · Reuters",
"EU 5-yr anti-subsidy duties: China tyres 23.89–24.01%, thermal paper 28.8–70.5% — Reuters · MLex",
"Abby Choi ex-husband + 2 ex-in-laws guilty in Hong Kong, life terms — AP · BBC",
"Ethiopia: amended constitution effective 8 Dec (approved 3 Dec) — Abay Times · EBC",
"France + UK lead Paris talks, ~40 nations, on Russia 'shadow fleet' — Reuters · Le Monde",
"Estonia FM: would close Baltic to Russia if it attacks EU/NATO — RND · DW",
"4 Syrian officers' bodies reach Damascus Fri; died Thu in Saudi — SANA · MEE",
"Trump: Putin not expected at G20 Florida 14–15 Dec — AP · NY Post",
"Bolton sentencing Fri 09:30 EST; prosecutors seek 5 yrs + $2.25m — Reuters · AP",
"Japan weighs ¥70tn ($439bn) 5-yr defence budget; undecided — Reuters · Traders Union",
"France backs EU Tesla assisted-driving authorisation; vote 15 Dec — Reuters · CryptoBriefing",
"Six EU public banks plan ≥€500m defence funds, maybe 2027 — Reuters · Euronext",
"Tesla assisted-driving upgrade to some China models Fri — Reuters · CarNewsChina",
"Kioxia files draft US listing; buyback up to 25%, ¥2.2tn — Reuters · Morningstar",
"AirAsia carbon surcharge RM2–RM15 from 15 Jan — Reuters · AFP",
"Sensex +429.57 (0.52%) to 83,796.94; Nifty +50.40 — Hindu BL · TradeBrains",
"STOXX 600 −0.25% to 654.91 at 08:00 GMT Fri — Reuters · Sharecast",
"Brent ~$93, gold ~$3,735/oz Friday snapshot — Moneycontrol · Hindu BL",
"Verstappen fastest Abu Dhabi FP1 1:26.381 Fri — BBC · F1i",
"Real Madrid extend Fede Valverde to 30 June 2031 — Real Madrid · Reuters",
"Andhra 204/5 beat Punjab 203/8, first Syed Mushtaq Ali final — IANS · UniqueScores",
"KL Rahul India ODI vice-captain vs Sri Lanka 13–27 Dec — Reuters · ESPNcricinfo",
"Amarinder Singh quits BJP, rejoins Congress after 5 yrs — Hindu BL · Devdiscourse",
"Esther Muthoni back in Kenya with baby Fri — People Daily · PS Sing'Oei",
"M5.3 quake 12:47 UTC Fri, 113 km NW of Lata, Solomon Is. — USGS · Earth Alerts",
"Baroda 167/3 beat Vidarbha 162 by 7 wkts; final vs Andhra Sun — Hollywoodbets · TechWordNews",
]
# compact one-line ledger (same 26 stories, sources kept)
ALSO=[
"OECD: world growth 3.2% 2026, 3.3% 2027–28 — OECD · Reuters",
"EU duties: China tyres 23.89–24.01% 5 yrs — Reuters · MLex",
"Abby Choi ex-husband, 2 ex-in-laws: life — AP · BBC",
"Ethiopia constitution effective 8 Dec — Abay Times · EBC",
"Paris 'shadow fleet' talks, ~40 nations — Reuters · Le Monde",
"Estonia FM: close Baltic if Russia attacks — RND · DW",
"4 Syrian officers' bodies reach Damascus — SANA · MEE",
"Trump: Putin not expected at G20 Florida — AP · NY Post",
"Bolton sentencing Fri; 5 yrs + $2.25m sought — Reuters · AP",
"Japan weighs ¥70tn defence budget — Reuters · Traders Union",
"France backs Tesla driving authorisation — Reuters · CryptoBriefing",
"EU banks plan ≥€500m defence funds — Reuters · Euronext",
"Tesla driving upgrade, some China models — Reuters · CarNewsChina",
"Kioxia draft US listing; ¥2.2tn buyback — Reuters · Morningstar",
"AirAsia carbon surcharge RM2–RM15 — Reuters · AFP",
"Sensex +429.57 to 83,796.94 Fri — Hindu BL · TradeBrains",
"STOXX 600 −0.25% to 654.91, 08:00 GMT — Reuters · Sharecast",
"Brent ~$93, gold ~$3,735/oz Fri — Moneycontrol · Hindu BL",
"Verstappen fastest Abu Dhabi FP1 1:26.381 — BBC · F1i",
"Valverde extends at Real Madrid to 2031 — Real Madrid · Reuters",
"Andhra 204/5 beat Punjab, reach final — IANS · UniqueScores",
"KL Rahul India ODI vice-captain — Reuters · ESPNcricinfo",
"Amarinder Singh rejoins Congress — Hindu BL · Devdiscourse",
"Esther Muthoni back in Kenya with baby — People Daily",
"M5.3 quake 12:47 UTC, Solomon Islands — USGS · Earth Alerts",
"Baroda beat Vidarbha; final vs Andhra — Hollywoodbets",
]
BG=[(210,228,242),(242,222,198),(224,234,212),(244,228,204),(202,228,238),(234,222,238),(242,216,216),(220,238,220),(248,232,196),(216,226,244),(238,230,210),(204,222,234),(244,224,204),(226,220,240),(214,238,228)]
def scene(x,y,w,h,kind,i):
    d.rectangle([x,y,x+w,y+h],fill=BG[i%len(BG)])
    cx,cy=x+w//2,y+h//2
    if kind=="mount":
        d.polygon([(x+14,y+h),(x+w*.36,y+4),(x+w*.58,y+h)],fill=(66,108,78))
        d.polygon([(x+w*.46,y+h),(x+w*.7,y+8),(x+w-16,y+h)],fill=(42,82,58))
        for tx in (x+w*.28,x+w*.56,x+w*.8):
            d.polygon([(tx-13,y+h),(tx,y+h-18),(tx+13,y+h)],fill=(246,240,220),outline=INK)
    elif kind=="ship":
        d.rectangle([x,y+h-9,x+w,y+h],fill=(36,106,158))
        d.polygon([(cx-66,y+h-10),(cx+66,y+h-10),(cx+48,y+h-24),(cx-48,y+h-24)],fill=(38,42,54))
        d.rectangle([cx-42,y+h-36,cx+26,y+h-24],fill=RED)
        d.rectangle([cx+34,y+h-42,cx+50,y+h-24],fill=PAPER,outline=INK)
        d.polygon([(cx-8,y+2),(cx+2,y+16),(cx-20,y+16)],fill=(242,150,28))
    elif kind=="chart":
        for bx,bh in [(-58,20),(-36,16),(-14,12),(10,7)]:
            d.rectangle([cx+bx,y+h-6-bh,cx+bx+14,y+h-6],fill=NAVY2)
        d.line([cx-66,y+6,cx-20,y+12,cx+16,y+h-14,cx+64,y+h-10],fill=RED,width=4)
        d.polygon([(cx+64,y+h-10),(cx+48,y+h-12),(cx+56,y+h-24)],fill=RED)
    elif kind=="plant":
        d.rectangle([cx-56,y+h-20,cx+28,y+h],fill=(122,124,134))
        d.rectangle([cx+34,y+4,cx+48,y+h],fill=(92,94,104))
        for k in range(3): d.ellipse([cx+28+k*10,y+1,cx+44+k*10,y+13],fill=(172,174,180))
        d.polygon([(cx-56,y+h-20),(cx-32,y+h-34),(cx-8,y+h-20),(cx+16,y+h-34),(cx+28,y+h-20)],fill=NAVY)
    elif kind=="drone":
        d.rectangle([cx-60,y+h-16,cx+6,y+h],fill=(132,126,114))
        d.polygon([(cx-60,y+h-16),(cx-38,y+h-30),(cx-16,y+h-16),(cx+6,y+h-30),(cx+6,y+h-16)],fill=(92,86,76))
        for dx,dy in [(cx+58,y+8),(cx+42,y+16)]:
            d.ellipse([dx-4,dy-4,dx+4,dy+4],fill=INK); d.line([dx-12,dy-6,dx+12,dy-6],fill=INK,width=2)
        d.line([cx+52,y+14,cx+16,y+h-18],fill=RED,width=2)
    elif kind=="tent":
        d.rectangle([x,y+h-8,x+w,y+h],fill=(92,152,192))
        for k,tx in enumerate([x+w*.24,x+w*.5,x+w*.76]):
            d.polygon([(tx-26,y+h-7),(tx,y+5),(tx+26,y+h-7)],fill=PAPER if k%2==0 else (198,216,232),outline=INK)
            d.polygon([(tx-7,y+h-7),(tx,y+h-22),(tx+7,y+h-7)],fill=NAVY)
    elif kind=="doc":
        d.rectangle([cx-27,y+3,cx+27,y+h-3],fill=PAPER,outline=INK,width=2)
        for k in range(3): d.line([cx-18,y+11+k*8,cx+18,y+11+k*8],fill=GREY,width=2)
        d.line([cx-18,y+9,cx+18,y+h-9],fill=RED,width=3); d.line([cx+18,y+9,cx-18,y+h-9],fill=RED,width=3)
        d.rectangle([cx-80,y+7,cx-42,y+h-7],fill=(28,58,140)); d.rectangle([cx+42,y+7,cx+80,y+h-7],fill=(200,40,50))
        d.rectangle([cx+54,y+7,cx+67,y+h-7],fill=PAPER)
    elif kind in ("bank","court"):
        col=NAVY if kind=="bank" else (112,86,58)
        d.polygon([(cx-60,y+13),(cx,y+2),(cx+60,y+13)],fill=col)
        for k in range(5):
            bx=cx-50+k*23; d.rectangle([bx,y+15,bx+10,y+h-8],fill=(246,240,224),outline=INK)
        d.rectangle([cx-60,y+h-7,cx+60,y+h-2],fill=col)
    elif kind=="coin":
        r=min(h-6,44); d.ellipse([cx-66,y+3,cx-66+r,y+3+r],fill=(246,172,30),outline=(160,100,10),width=3)
        T(cx-66+r//2,y+5,"B",F(SER,20),(120,70,0),anchor="ma")
        d.line([cx-8,y+8,cx+24,y+14,cx+56,y+h-12,cx+76,y+h-9],fill=RED,width=4)
    elif kind=="chip":
        d.rectangle([cx-25,y+5,cx+25,y+h-5],fill=NAVY); d.rectangle([cx-14,y+12,cx+14,y+h-12],fill=(92,162,222))
        for k in range(4):
            px=cx-18+k*12; d.line([px,y+5,px,y],fill=INK,width=3); d.line([px,y+h-5,px,y+h],fill=INK,width=3)
        T(cx-58,cy-11,"AI",F(SANB,16),NAVY,anchor="ma"); T(cx+62,cy-11,"$50bn",F(SANB,15),RED,anchor="ma")
    elif kind=="sub":
        d.rectangle([x,y+h-7,x+w,y+h],fill=(38,102,152))
        d.rounded_rectangle([cx-68,y+h-24,cx+56,y+h-9],radius=7,fill=(44,54,70))
        d.rectangle([cx-12,y+h-37,cx+16,y+h-24],fill=(44,54,70))
        d.polygon([(cx+56,y+h-16),(cx+76,y+h-26),(cx+76,y+h-7)],fill=(44,54,70))
        for k in range(4): d.ellipse([cx-50+k*22,y+h-20,cx-42+k*22,y+h-12],fill=(202,226,242))
    elif kind=="missile":
        d.rectangle([x,y+h-6,x+w,y+h],fill=(216,192,150))
        for bx in (cx-72,cx-38,cx+46): d.rectangle([bx,y+h-24,bx+22,y+h-6],fill=(172,152,122),outline=INK)
        d.line([cx-64,y+5,cx+28,y+h-18],fill=RED,width=4)
        d.arc([cx+16,y+1,cx+80,y+h-1],start=90,end=270,fill=TEAL,width=4)
    elif kind=="city":
        for bx,bh in [(-66,26),(-40,36),(-12,22),(14,32),(42,20)]:
            d.rectangle([cx+bx,y+h-bh,cx+bx+22,y+h],fill=(70,80,104),outline=INK)
            for wy in range(y+h-bh+5,y+h-4,8): d.rectangle([cx+bx+4,wy,cx+bx+9,wy+4],fill=(250,220,120))
        d.ellipse([cx+52,y+3,cx+72,y+23],fill=(60,60,70))
    else: # globe
        r=min(h-4,46); d.ellipse([cx-r//2,y+2,cx+r//2,y+2+r],fill=(120,180,220),outline=NAVY,width=2)
        d.arc([cx-r//2,y+2,cx+r//2,y+2+r],start=0,end=360,fill=NAVY,width=1)
        d.line([cx-r//2,cy,cx+r//2,cy],fill=NAVY,width=1); d.line([cx,y+2,cx,y+2+r],fill=NAVY,width=1)
        d.polygon([(cx-40,y+h-4),(cx-24,y+8),(cx-8,y+h-4)],fill=(66,140,84))
        d.polygon([(cx+12,y+h-4),(cx+30,y+10),(cx+46,y+h-4)],fill=(66,140,84))
def card(x,y,w,h,c,lead=False):
    n,kick,st,src,head,deck,chip,kind,lon,lat=c
    d.rectangle([x,y,x+w,y+h],fill=PAPER,outline=(58,62,74),width=1)
    sh=52 if lead else 30
    scene(x+1,y+1,w-2,sh,kind,n)
    d.ellipse([x+5,y+5,x+29,y+29],fill=RED,outline=PAPER,width=2)
    T(x+17,y+8,str(n),F(SANB,13),PAPER,anchor="ma")
    bf=F(SANB,10); bw=tw(st,bf)+12
    d.rectangle([x+w-bw-5,y+5,x+w-5,y+21],fill=BADGE[st])
    T(x+w-bw/2-5,y+7,st,bf,PAPER,anchor="ma")
    cf=F(SANB,11 if lead else 9); cw2=tw(chip,cf)+10
    chx=x+w-cw2-5 if lead else x+36
    d.rectangle([chx,y+sh-19,chx+cw2,y+sh-3],fill=INK)
    T(chx+cw2/2,y+sh-17,chip,cf,(255,224,140),anchor="ma")
    cy=y+sh+4
    T(x+7,cy,kick,F(SANB,10 if lead else 9),RED); cy+=14 if lead else 12
    hf=F(SER,19 if lead else 13)
    for ln in wrap(head,hf,w-14)[:2]:
        T(x+7,cy,ln,hf,INK); cy+=22 if lead else 16
    bf2=F(SAN,11.5 if lead else 10)
    for ln in wrap(deck,bf2,w-14)[:4 if lead else 3]:
        T(x+7,cy,ln,bf2,(32,34,42)); cy+=14 if lead else 12
    T(x+7,y+h-15,src,F(SANB,9.5),GREY)
# masthead (dark)
d.rectangle([0,0,W,86],fill=NAVY)
T(M,8,"THE WORLD IN ONE PAGE",F(SANB,12),(255,224,140))
T(W-M,8,"41 STORIES · 15 PICTURED · TIMES AS LABELLED",F(SANB,11),PAPER,anchor="ra")
T(W//2,24,"FRIDAY 4 DECEMBER 2026",F(SER,46),PAPER,anchor="ma")
# ticker
d.rectangle([M,90,W-M,112],fill=RED)
T(M+8,94,"LATEST >",F(SANB,13),PAPER)
T(M+88,95,"PAPUA 62 DEAD  •  HORMUZ CLAIM: 3 TANKERS  •  US PAYROLLS −6,000  •  RBI 6.00%  •  BITCOIN ~$51,100  •  YOON 23 YEARS",F(SANB,13),PAPER)
# KPI strip
kpi=[("62","Papua dead\n(+2 Kendari)"),("11,111","displaced\nin Papua"),("−6,000","US Nov\npayrolls"),("6.00%","RBI repo\nrate"),("~$51,100","Bitcoin Fri\nsnapshot"),("30→23","Yoon sentence\nyears"),("700MW","Kyiv power\nof 1,600MW")]
y=116; bw=CW/7
for i,(n,l) in enumerate(kpi):
    x=M+i*bw; d.rectangle([x+1,y,x+bw-2,y+44],fill=PAPER,outline=NAVY,width=1)
    T(x+bw/2,y+1,n,F(SER,19),RED if i%2==0 else NAVY,anchor="ma")
    for j,ln in enumerate(l.split("\n")): T(x+bw/2,y+24+j*9,ln,F(SAN,9),INK,anchor="ma")
# timeline
y=164; d.rectangle([M,y,W-M,y+19],fill=(232,222,196))
T(M+6,y+3,"TIMELINE",F(SANB,11),NAVY)
T(M+80,y+3,"OVERNIGHT Ukraine hits Sverdlov  •  FRI Gaza 'disaster zones'  •  08:00 GMT STOXX −0.25%  •  09:30 EST Bolton sentencing  •  12:47 UTC M5.3 Solomon Is.",F(SAN,11),INK)
# heroes + small grid
lw=(CW-12)/3
for i in range(3): card(M+i*(lw+6),188,lw,182,CARDS[i],lead=True)
sw=(CW-18)/4
for r in range(3):
    for i in range(4): card(M+i*(sw+6),376+r*120,sw,114,CARDS[3+r*4+i])
# bottom: map left, ALSO dark right
by=736; mapw=302; ax=M+mapw+8; aw=W-M-ax
d.rectangle([M,by,M+mapw,by+214],fill=NAVY2,outline=NAVY,width=1)
T(M+7,by+4,"WHERE IT HAPPENED — pins 1–15",F(SANB,11),(255,224,140))
POLYS=[
[(-168,66),(-140,70),(-120,71),(-100,69),(-85,66),(-78,72),(-65,50),(-56,47),(-66,44),(-72,41),(-75,38),(-77,34),(-81,31),(-81,26),(-85,30),(-90,29),(-96,28),(-97,23),(-94,18),(-87,21),(-86,15),(-83,9),(-79,9),(-84,15),(-91,14),(-97,16),(-105,20),(-111,24),(-115,30),(-118,34),(-123,40),(-124,47),(-131,55),(-151,60),(-166,60)],
[(-79,9),(-71,12),(-61,10),(-52,5),(-44,-3),(-35,-8),(-39,-15),(-40,-22),(-48,-26),(-53,-33),(-58,-39),(-63,-42),(-66,-47),(-68,-54),(-71,-54),(-74,-46),(-73,-37),(-71,-30),(-70,-19),(-75,-15),(-79,-8),(-80,-4),(-77,4)],
[(-6,35),(10,37),(20,32),(30,31),(34,28),(38,22),(41,15),(44,11),(49,11),(51,12),(47,4),(41,-3),(40,-11),(36,-20),(33,-26),(28,-33),(20,-35),(17,-30),(14,-22),(12,-15),(13,-8),(9,-1),(9,4),(-3,5),(-9,5),(-14,8),(-17,15),(-16,22),(-15,28),(-10,31)],
[(-9,43),(-2,49),(0,51),(6,54),(9,56),(13,56),(19,55),(22,60),(26,66),(31,70),(46,68),(62,69),(76,72),(92,75),(106,77),(121,73),(141,72),(161,70),(178,66),(170,60),(160,55),(156,51),(142,50),(141,45),(135,35),(129,33),(122,31),(120,25),(110,20),(108,12),(104,8),(100,6),(98,10),(94,17),(92,21),(88,22),(80,15),(77,8),(72,20),(66,25),(61,25),(57,27),(52,26),(50,29),(48,30),(44,29),(43,12),(40,15),(38,22),(34,28),(36,36),(30,36),(27,37),(23,36),(19,40),(15,38),(12,44),(7,44),(3,43),(-2,37),(-9,37)],
[(113,-22),(115,-33),(118,-35),(125,-33),(131,-32),(136,-35),(139,-37),(145,-38),(150,-37),(153,-31),(153,-26),(150,-22),(146,-19),(143,-14),(142,-11),(141,-14),(136,-12),(135,-15),(132,-11),(126,-14),(122,-17),(118,-20)]]
def inside(lon,lat,poly):
    c=False; j=len(poly)-1
    for i in range(len(poly)):
        xi,yi=poly[i]; xj,yj=poly[j]
        if ((yi>lat)!=(yj>lat)) and (lon<(xj-xi)*(lat-yi)/(yj-yi)+xi): c=not c
        j=i
    return c
mx0,my0,mx1,my1=M+6,by+22,M+mapw-6,by+210
def proj(lon,lat): return (mx0+(lon+180)/360*(mx1-mx0), my0+(82-lat)/140*(my1-my0))
lon=-178
while lon<180:
    lat=80
    while lat>-58:
        if any(inside(lon,lat,p) for p in POLYS):
            px,py=proj(lon,lat); d.ellipse([px-1.6,py-1.6,px+1.6,py+1.6],fill=(150,190,225))
        lat-=3.4
    lon+=3.8
for lon,lat in [(130,31),(134,34),(138,36),(141,40),(142,43),(96,4),(101,0),(106,-6),(111,-7),(116,-8),(121,-2),(132,-3),(140,-4),(146,-6),(122,14),(173,-41),(177,-38),(169,-46)]:
    px,py=proj(lon,lat); d.ellipse([px-2,py-2,px+2,py+2],fill=(150,190,225))
OFF={1:(11,7),2:(12,8),3:(-5,12),4:(-14,-12),5:(13,-13),6:(-14,3),7:(-15,5),8:(0,12),9:(12,-10),10:(-7,-13),11:(12,7),12:(11,-12),13:(-13,9),14:(13,-4),15:(4,12)}
for c in CARDS:
    px,py=proj(c[8],c[9]); ox,oy=OFF[c[0]]
    d.line([px,py,px+ox,py+oy],fill=RED,width=1); d.ellipse([px-2,py-2,px+2,py+2],fill=RED)
    d.ellipse([px+ox-8,py+oy-8,px+ox+8,py+oy+8],fill=RED,outline=PAPER,width=1)
    T(px+ox,py+oy-6,str(c[0]),F(SANB,9),PAPER,anchor="ma")
# ALSO dark ledger
d.rectangle([ax,by,ax+aw,by+214],fill=(252,246,228),outline=NAVY,width=1)
T(ax+8,by+4,"ALSO TODAY — 16–41",F(SANB,13),NAVY)
T(ax+aw-8,by+5,"26 more verified Friday stories · sources right",F(SAN,9.5),GREY,anchor="ra")
d.line([ax+8,by+22,ax+aw-8,by+22],fill=RED,width=2)
colw=(aw-24)/2; af=F(SAN,8.7)
for i,s in enumerate(ALSO):
    col=i//13; row=i%13; x=ax+8+col*(colw+8); yy=by+27+row*14.3
    T(x,yy,f"{16+i}.",F(SANB,8.7),RED)
    lines=wrap(s,af,colw-26)
    assert len(lines)<=2,(16+i,s)
    for j,ln in enumerate(lines): T(x+26,yy+j*9.5,ln,af,INK)
# date check + footer
dy=by+218
d.rectangle([M,dy,W-M,dy+34],fill=(253,238,238),outline=RED,width=2)
T(M+7,dy+3,"DATE CHECK — NOT Friday news:",F(SANB,11),RED)
T(M+212,dy+3,"Thu 3 Dec Kyiv mall attack (4 dead) · Nepal 3,915 · Kim train home · González Caracas · Huang Senate · ONE-tanker Hormuz claim · Gaza 22,500 tents (Thu)",F(SAN,10.5),INK)
T(M+7,dy+18,"Held out so Friday stays Friday. Pre-Friday events on cards keep real dates (Papua 1–2 Dec, Sarov Thu night).",F(SAN,10),GREY)
T(W-M,dy+18,"status labelled · illustrations, not photos · times UTC",F(SAN,9.5),GREY,anchor="ra")
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),"entry.png")
img.save(out,optimize=True); print(out,os.path.getsize(out))
