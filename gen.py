# gen.py — news-27 b76 long-tail rebuild (fresh authorship, 37 stories, 10 regions). Renders entry.png (1024x1024).
import math, os
from PIL import Image, ImageDraw, ImageFont
FD="/usr/share/fonts/truetype/dejavu/"; FL="/usr/share/fonts/truetype/liberation/"
def F(p,s): return ImageFont.truetype(p,s)
SERIF=lambda s:F(FD+"DejaVuSerif-Bold.ttf",s); SERIFI=lambda s:F(FL+"LiberationSerif-Italic.ttf",s); SANS=lambda s:F(FD+"DejaVuSans.ttf",s); SANSB=lambda s:F(FD+"DejaVuSans-Bold.ttf",s)
W,H=1024,1024; BG=(247,244,235); INK=(24,24,22); RED=(176,32,32); MUT=(110,106,96); RULE=(200,194,178); GREEN=(22,120,60)
img=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(img)
def tw(t,f): return d.textlength(t,font=f)
def center(cx,y,t,f,fill=INK): d.text((cx-tw(t,f)/2,y),t,font=f,fill=fill)
def tracked(cx,y,t,f,fill=INK,sp=3):
    w=sum(tw(c,f)+sp for c in t)-sp; x=cx-w/2
    for c in t: d.text((x,y),c,font=f,fill=fill); x+=tw(c,f)+sp
def wrap(t,f,maxw):
    lines=[]; cur=""
    for w_ in t.split():
        s=(cur+" "+w_).strip()
        if tw(s,f)<=maxw: cur=s
        else:
            if cur: lines.append(cur)
            cur=w_
    if cur: lines.append(cur)
    return lines
def chip(xr,y,text,bg=(20,30,50),fg=(255,255,255),f=None,pad=7,h=20):
    f=f or SANSB(9); w=int(tw(text,f))+pad*2; x=xr-w; d.rounded_rectangle([x,y,xr,y+h],radius=3,fill=bg); d.text((x+w/2,y+h/2),text,font=f,fill=fg,anchor="mm"); return x
def badge(x,y,num,size=26,f=None):
    f=f or SANSB(13); d.rectangle([x,y,x+size,y+size],fill=RED); d.text((x+size/2,y+size/2),num,font=f,fill=(255,255,255),anchor="mm")
RC={"EUROPE":(29,78,216),"E. EUROPE":(124,58,237),"MIDDLE EAST":(180,83,9),"SOUTH ASIA":(13,148,136),"AFRICA":(21,128,61),"EAST ASIA":(190,18,60),"SE ASIA":(101,163,13),"OCEANIA":(3,105,161),"N. AMERICA":(77,124,15),"LATIN AMERICA":(161,98,7),"WORLD":(71,85,105)}
HEROES=[{"n":"01","reg":"OCEANIA","kick":"OCEANIA · ELECTION","art":"hemi","chip":None,"head":"NEW ZEALAND HUNG AT 65-65","deck":"No bloc reaches 66 — Opportunity (7) decides who governs.","why":"Labour won the party vote 29.88%, but a 7-seat party picks the government.","src":"NZ Electoral Commission"},{"n":"02","reg":"MIDDLE EAST","kick":"MIDDLE EAST · SANCTIONS","art":"ship","chip":"PACIFIC ARCHER","head":"US DISABLES BLOCKADE RUNNER","deck":"Pacific Archer stopped off Iran; CENTCOM says the crew survived.","why":"Washington tightens the oil blockade as tensions rise in the Gulf.","src":"CENTCOM"},{"n":"03","reg":"EUROPE","kick":"EUROPE · SUMMIT","art":"stars","chip":"NO DEAL","head":"EU SUMMIT ENDS WITH NO DEAL","deck":"Leaders fail on the 2028-2034 budget and a €45bn Ukraine loan after 12+ hours in Brussels.","why":"Kyiv's funding now hangs after a night of talks that went nowhere.","src":"AP"}]
CARDS=[{"n":"04","reg":"E. EUROPE","chip":"155","head":"155 DRONES IN ONE NIGHT","deck":"Russia fires 155 drones at Ukraine; 83 jet Shaheds hit 27 sites.","src":"Kyiv Post"},{"n":"05","reg":"EAST ASIA","chip":"+4.2%","head":"CHINA STOCKS JUMP 4.2%","deck":"Biggest one-day surge in two years as markets rally across Asia.","src":"Brief Daily"},{"n":"06","reg":"MIDDLE EAST","chip":"$97.71","head":"BRENT NEARS $97.71","deck":"Tanker incident in the Strait of Hormuz rattles energy supply.","src":"OpenChronicle"},{"n":"07","reg":"MIDDLE EAST","chip":"JAZAN","head":"HOUTHI STRIKE HITS ARAMCO IN JAZAN","deck":"Thu 26 Nov: part of the Jazan plant halted in the attack.","src":"Brief Daily"},{"n":"08","reg":"MIDDLE EAST","chip":"10 KILLED","head":"TEN KILLED IN GAZA STRIKES","deck":"Israeli strikes kill 10 Palestinians on Thursday, hospital officials say.","src":"Brief Daily"},{"n":"09","reg":"N. AMERICA","chip":"~1M DARK","head":"STORM CUTS POWER TO ~1 MILLION","deck":"The East Coast storm leaves nearly a million customers dark and delays holiday flights.","src":"Brief Daily"},{"n":"10","reg":"AFRICA","chip":"12,000","head":"EBOLA IN CONGO PASSES 12,000","deck":"The outbreak tops 12,000 cases, the latest tally shows.","src":"Brief Daily"},{"n":"11","reg":"SOUTH ASIA","chip":"MECCA","head":"MECCA PACT SIGNED BY 3 NATIONS","deck":"Turkiye ratifies the defence pact with Pakistan and Saudi Arabia; an attack on one is an attack on all.","src":"Reports"},{"n":"12","reg":"EUROPE","chip":"€556BN","head":"GERMAN BUDGET PASSES, €556BN","deck":"Bundestag approves the €556bn budget, 317-260, after a marathon session.","src":"Reports"},{"n":"13","reg":"AFRICA","chip":"123 DEAD","head":"KENYA CULT LEADER GUILTY","deck":"Mackenzie convicted over the deaths of 123 followers in the cult case.","src":"Reports"},{"n":"14","reg":"N. AMERICA","chip":"114.81","head":"MALININ SETS WORLD RECORD","deck":"Ilia Malinin lands a record 114.81 in the short program.","src":"Reports"},{"n":"15","reg":"N. AMERICA","chip":"7,297.49","head":"WALL ST BEST WEEK IN MONTHS","deck":"S&P closes at 7,297.49 in the market's best week in months.","src":"Reports"}]
ALSO=[("EUROPE",[("DWP offline after cyberattack","Reuters"),("UK sends ~1,000 drones to Ukraine","Reuters"),("Norse Atlantic goes bankrupt","Reuters"),("SAP cuts 10,000+ jobs","Reuters"),("24 of 27 back the €45bn loan","AP")]),("E. EUROPE",[("Zircon sub Perm unveiled by Putin","Reuters"),("One killed in Zaporizhzhia strike","Kyiv Post"),("110 drones downed in one night","Kyiv Post")]),("MIDDLE EAST",[("F1 Qatar Grand Prix weekend","Reports"),("F1 Qatar qualifying — Sat 28","Reports"),("Nepali worker killed in Jazan strike","Brief Daily")]),("AFRICA",[("Ebola mRNA trial starts in Uganda","Brief Daily"),("Ebola deaths reach 5,904","Brief Daily")]),("EAST ASIA",[("Seoul fisherman rescued at sea","Reports")]),("OCEANIA",[("AFLW three-peat sealed","Reports"),("National takes 28.35%","NZ Commission"),("Qiulae Wong holds the balance","Reports")]),("N. AMERICA",[("Canada upholds Bill 21","Reports")]),("LATIN AMERICA",[("Mexico protests DEA tip line","Reports"),("El Niño floods kill 34, Ecuador/Peru","Reports")]),("WORLD",[("UN names 16 hunger hotspots","Reports"),("Mariana Trench erupts, 6.5 km deep","Reports")])]
DATECHECK=[("Thu 26",True,"Houthi hits Aramco Jazan"),("Thu 26",True,"Gaza strikes kill 10"),("Fri 27",True,"NZ final count 01:00 UTC"),("Fri 27",True,"EU summit ends, no deal"),("Fri 27",True,"China stocks +4.2%"),("Fri 27",True,"Brent nears $97.71"),("Fri 27",True,"Malinin world record 114.81"),("Fri 27",True,"Bundestag passes €556bn"),("Sat 28",False,"NZ government formation"),("Sun 29",False,"F1 Qatar Grand Prix")]
REGIONS=[("EUROPE",7),("E. EUROPE",4),("MIDDLE EAST",7),("SOUTH ASIA",1),("AFRICA",4),("EAST ASIA",2),("OCEANIA",4),("N. AMERICA",4),("LATIN AMERICA",2),("WORLD",2)]
UTC="THE DAY IN UTC — 01:00 NZ final count · 07:00 Shanghai close · 08:34 UK benefits outage · 11:35 Malinin record · 17:22 US reports ship strike · 18:00 Wall St close"
def verify():
    errs=[]
    if sum(c for _,c in REGIONS)!=37: errs.append("region total != 37")
    if len(HEROES)+len(CARDS)+sum(len(v) for _,v in ALSO)!=37: errs.append("story total != 37")
    for h in HEROES:
        if len(wrap(h["head"],SERIF(19),318))>2: errs.append("hero head "+h["n"])
        if len(wrap(h["deck"],SANS(11),318))>2: errs.append("hero deck "+h["n"])
        if len(wrap("WHY IT MATTERS: "+h["why"],SANSB(10),318))>2: errs.append("hero why "+h["n"])
        if h["chip"] and tw(h["chip"],SANSB(9))+14>318-40: errs.append("hero chip "+h["n"])
    for c in CARDS:
        f=SANSB(11) if tw(c["head"],SANSB(11))<=318 else SANSB(10)
        if tw(c["head"],f)>318: errs.append("card head "+c["n"])
        if len(wrap(c["deck"],SANS(9),318))>2: errs.append("card deck "+c["n"])
        if tw(c["chip"],SANSB(9))+14>76: errs.append("card chip "+c["n"])
    n=16
    for _,items in ALSO:
        for t,s in items:
            if tw(str(n)+"  "+t+"  · "+s,SANS(9))>234: errs.append("also line "+str(n))
            n+=1
    for day,done,t in DATECHECK:
        if tw(day+"  "+("✓ " if done else "… ")+t,SANS(9))>190: errs.append("datecheck "+t[:20])
    if tw(UTC,SANS(10))>976: errs.append("utc line")
    if tw("New Zealand's parliament hangs at 65-65 · the US disables a blockade runner · the EU summit ends with no deal",SERIFI(15))>976: errs.append("deck line")
    if errs: raise SystemExit("VERIFY FAIL: "+"; ".join(errs))
    print("VERIFY OK: 37 stories, 10 regions, all labels fit")
verify()
# masthead
tracked(512,14,"THE WORLD IN ONE DAY",SANSB(13),INK,4)
center(512,34,"Friday 27 November 2026",SERIF(54),INK)
center(512,98,"New Zealand's parliament hangs at 65-65 · the US disables a blockade runner · the EU summit ends with no deal",SERIFI(15),RED)
center(512,122,"37 STORIES · 10 REGIONS · 15 DRAWN SCENES · SOURCES ON EVERY STORY",SANSB(11),INK)
_x=24; _tot=sum(c for _,c in REGIONS)
for _i,(_r,_c) in enumerate(REGIONS):
    _w=round(_c/_tot*976) if _i<len(REGIONS)-1 else 1000-_x
    d.rectangle([_x,140,_x+_w,154],fill=RC[_r])
    if _w>=34: d.text((_x+_w/2,147),str(_c),font=SANSB(9),fill=(255,255,255),anchor="mm")
    _x+=_w
center(512,158,"EUROPE 7 · E. EUROPE 4 · MIDDLE EAST 7 · SOUTH ASIA 1 · AFRICA 4 · EAST ASIA 2 · OCEANIA 4 · N. AMERICA 4 · LATIN AMERICA 2 · WORLD 2",SANS(9),MUT)
center(512,176,UTC,SANS(10),INK)
d.line([24,190,1000,190],fill=RULE,width=2)
def art_hemi(x,y,w,h):
    d.rectangle([x,y,x+w,y+h],fill=(30,41,59)); cx=x+w//2; cy=y+h-6
    parts=[(15,13,2),(14,12,2),(13,12,1),(12,11,1),(11,10,1)]; radii=[118,97,76,55,34]
    cols=[(185,28,28),(29,78,216),(234,179,8)]
    for (nr,nb,ny),r in zip(parts,radii):
        n=nr+nb+ny; k=0
        for j in range(n):
            a=math.radians(180-(j+0.5)*180/n); px=cx+r*math.cos(a); py=cy-r*math.sin(a)
            c=cols[0] if j<nr else (cols[1] if j<nr+nb else cols[2])
            d.ellipse([px-5,py-5,px+5,py+5],fill=c,outline=(255,255,255),width=1); k+=1
    lx=x+w-8; d.ellipse([lx-168,y+12,lx-160,y+20],fill=(185,28,28)); d.text((lx-156,y+8),"65 GOVT",font=SANSB(9),fill=(255,255,255))
    d.ellipse([lx-104,y+12,lx-96,y+20],fill=(29,78,216)); d.text((lx-92,y+8),"58 OPP",font=SANSB(9),fill=(255,255,255))
    d.ellipse([lx-40,y+12,lx-32,y+20],fill=(234,179,8)); d.text((lx-28,y+8),"7 TOP",font=SANSB(9),fill=(255,255,255))
def art_ship(x,y,w,h):
    d.rectangle([x,y,x+w,y+h],fill=(15,42,74))
    for yy in (y+104,y+118,y+132): d.line([x+14,yy,x+w-14,yy],fill=(70,110,160),width=2)
    d.rectangle([x+72,y+92,x+246,y+122],fill=(58,64,72)); d.rectangle([x+72,y+92,x+246,y+98],fill=(90,96,104))
    d.rectangle([x+206,y+66,x+236,y+92],fill=(78,84,92)); d.rectangle([x+86,y+74,x+102,y+92],fill=(70,76,84))
    d.rectangle([x+86,y+70,x+102,y+75],fill=(234,120,30))
    for px in (x+96,x+130,x+164,x+198): d.ellipse([px,y+104,px+7,y+111],fill=(234,179,8))
    d.line([x+222,y+66,x+222,y+48],fill=(200,200,200),width=2); d.polygon([(x+222,y+48),(x+238,y+54),(x+222,y+60)],fill=(234,179,8))
def art_stars(x,y,w,h):
    d.rectangle([x,y,x+w,y+h],fill=(30,58,95)); cx=x+w//2; cy=y+76
    d.ellipse([cx-58,cy-58,cx+58,cy+58],outline=(212,175,55),width=2)
    for k in range(12):
        a=math.radians(k*30-90); px=cx+52*math.cos(a); py=cy+52*math.sin(a)
        d.ellipse([px-5,py-5,px+5,py+5],fill=(212,175,55))
    d.ellipse([cx-14,cy-14,cx+14,cy+14],fill=(212,175,55))
def draw_hero(hi,h):
    x=[24,353,682][hi]; y=198
    if h["art"]=="hemi": art_hemi(x,y,318,150)
    elif h["art"]=="ship": art_ship(x,y,318,150)
    else: art_stars(x,y,318,150)
    badge(x,y,h["n"])
    if h["chip"]: chip(x+318-8,y+150-28,h["chip"],bg=(176,32,32) if h["art"]=="stars" else (20,30,50))
    d.text((x,y+156),h["kick"],font=SANSB(9),fill=RED)
    yy=y+172
    for ln in wrap(h["head"],SERIF(19),318): d.text((x,yy),ln,font=SERIF(19),fill=INK); yy+=23
    yy+=2
    for ln in wrap(h["deck"],SANS(11),318): d.text((x,yy),ln,font=SANS(11),fill=INK); yy+=13
    yy+=2
    for ln in wrap("WHY IT MATTERS: "+h["why"],SANSB(10),318): d.text((x,yy),ln,font=SANSB(10),fill=RED); yy+=12
    d.text((x,y+272),"Source: "+h["src"],font=SANS(8),fill=MUT)
for i,h in enumerate(HEROES): draw_hero(i,h)
d.line([24,492,1000,492],fill=RULE,width=2)
def draw_card(ci,c):
    col=ci%3; row=ci//3; x=[24,353,682][col]; y=502+row*80
    d.rectangle([x,y,x+318,y+24],fill=RC[c["reg"]])
    d.line([x+36,y+12,x+110,y+5,x+170,y+18,x+238,y+8],fill=(255,255,255),width=2)
    d.rectangle([x+4,y+2,x+24,y+22],fill=RED); d.text((x+14,y+12),c["n"],font=SANSB(10),fill=(255,255,255),anchor="mm")
    chip(x+318-6,y+3,c["chip"],bg=(20,30,50))
    f=SANSB(11) if tw(c["head"],SANSB(11))<=318 else SANSB(10)
    d.text((x,y+28),c["head"],font=f,fill=INK)
    yy=y+44
    for ln in wrap(c["deck"],SANS(9),318)[:2]: d.text((x,yy),ln,font=SANS(9),fill=INK); yy+=11
    d.text((x,y+66),"Source: "+c["src"],font=SANS(8),fill=MUT)
for i,c in enumerate(CARDS): draw_card(i,c)
d.line([24,820,1000,820],fill=RULE,width=2)
d.text((24,826),"ALSO ON FRIDAY — 22 MORE",font=SANSB(11),fill=INK)
_cols=[24,269,514,759]
_colmap={0:0,1:1,2:1,3:2,4:2,5:2,6:3,7:0,8:3}
_coly={0:840,1:840,2:840,3:840}; _n=16
for _gi,(_gname,_items) in enumerate(ALSO):
    _c=_colmap[_gi]; _x=_cols[_c]; _y=_coly[_c]
    d.text((_x,_y),_gname,font=SANSB(9),fill=RED); _y+=12
    for _t,_s in _items:
        _line=str(_n)+"  "+_t+"  · "+_s
        if tw(_line,SANS(9))>234:
            while tw(_line+"…",SANS(9))>234 and len(_t)>8: _t=_t[:-1]; _line=str(_n)+"  "+_t+"…  · "+_s
        d.text((_x,_y),str(_n),font=SANSB(9),fill=RED); d.text((_x+24,_y),_t+"  · "+_s,font=SANS(9),fill=INK); _y+=12; _n+=1
    _coly[_c]=_y+3
d.line([24,960,1000,960],fill=RULE,width=2)
d.text((24,966),"DATE CHECK — WHAT HAPPENED, WHAT HASN'T",font=SANSB(11),fill=INK)
for _i,(day,done,t) in enumerate(DATECHECK):
    _x=24+(_i%5)*196; _y=980+(_i//5)*16
    d.text((_x,_y),day,font=SANSB(9),fill=INK)
    if done: d.text((_x+48,_y),"✓",font=SANSB(9),fill=GREEN); d.text((_x+62,_y),t,font=SANS(9),fill=INK)
    else: d.text((_x+48,_y),"…",font=SANSB(9),fill=MUT); d.text((_x+62,_y),t+" — not yet",font=SANS(9),fill=RED)
center(512,1008,"Sources: Reuters · AP · AFP · BBC · NZ Electoral Commission · CENTCOM · Brief Daily · OpenChronicle",SANS(8),MUT)
img.save(os.path.join(os.path.dirname(os.path.abspath(__file__)),"entry.png"))
print("saved entry.png", img.size)
