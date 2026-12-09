import sys,re,math,importlib.util,pathlib
from integrate import POSTS, load
G=pathlib.Path("/home/claude/work/gece")
EXIST={"BlogRehber":"2026-01-15","BlogOtizm":"2026-02-15","BlogEkran":"2026-02-20","BlogKonusma":"2026-02-25"}
DATES=dict(EXIST); DATES.update({v[0]:v[1] for v in POSTS.values()})
BAN=re.compile(r"terapi|tedavi|hizmet|ücret|Therapie|normal çocuk|muzdarip",re.I)
def text(m): return re.sub(r"<[^>]+>"," ",m.INTRO+" ".join(h+" "+k+" "+b for _,h,k,b in m.SECTIONS))
for f in sys.argv[1:]:
    art,date=POSTS[f][0],POSTS[f][1]
    for lang,fn in (("tr","tr.py"),("de","de.py")):
        p=G/f/fn
        if not p.exists(): print(f,lang,"YOK"); continue
        m=load(p); t=text(m); w=len(t.split())
        bans=sorted(set(x.lower() for x in BAN.findall(t+" ".join(s[1] for s in m.SOURCES)*0)))
        links=re.findall(r'href="([^"#]+)(?:#([^"]*))?"', m.INTRO+"".join(s[3] for s in m.SECTIONS))
        bad=[]
        for href,anc in links:
            if href.startswith("http"): continue
            a=href.replace(".dc.html","").removesuffix("De")
            if a not in DATES: bad.append(href+" (bilinmiyor)")
            elif DATES[a]>=date and a!=art: bad.append(href+" (sonraki tarih)")
            if (lang=="de")!=href.replace(".dc.html","").endswith("De"): bad.append(href+" (dil)")
        rel=[r[0] for r in m.RELATED]
        # okuma süresi ve uzunluk: kontrol ajanının değil bu betiğin işi
        dk=math.ceil(w/210); yazan=re.search(r"(\d+)\s*(dk|Min)",m.BYLINE[1])
        uyar=[]
        if not yazan or int(yazan.group(1))!=dk: uyar.append(f"okuma süresi {dk} olmalı (kelime {w}/210)")
        if lang=="tr" and w>2400: uyar.append(f"uzunluk {w} kelime (> 2.400, kullanıcıya sor)")
        print(f"{f:12} {lang} {w:5}w byline={m.BYLINE[1]!r} ban={bans} badlinks={bad} rel={rel}" + (" UYARI: "+"; ".join(uyar) if uyar else ""))
