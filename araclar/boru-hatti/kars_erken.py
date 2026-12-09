import sys, html, json, re, pathlib
sys.path.insert(0,"/home/claude/work/gece")
from karslib import load, blocks, diff
from collections import Counter
G=pathlib.Path("/home/claude/work/gece")
from integrate import POSTS
folders=["erken-belirtiler"]
nav=""; body=""; total=0; allcnt=Counter()
for f in folders:
    v1=blocks(load(str(G/f/"tr_v1.py"))); m2=load(str(G/f/"tr.py")); v2=blocks(m2)
    F=json.load(open(G/f/"bulgular.json")); total+=len(F); allcnt.update(x["bolum"] for x in F)
    nav+=f'<a href="#{f}">{html.escape(m2.TITLE.split(":")[0])} <b>{len(F)}</b></a>'
    frows="".join(f'<tr><td>{html.escape(x["bolum"])}</td><td>{html.escape(x["yer"])}</td><td>{html.escape(x["sorun"])}</td><td>{html.escape(x["degisiklik"])}</td></tr>' for x in F)
    # align blocks by heading order; pad if section count differs
    n=max(len(v1),len(v2)); rows=""
    for i in range(n):
        a=v1[i] if i<len(v1) else ("—","");b=v2[i] if i<len(v2) else ("—","")
        L,Rr,r=diff(a[1],b[1]); t=0 if r==1 else (1 if r>0.9 else 2)
        rows+=f'<details class="blk"{" open" if t==2 else ""}><summary>{html.escape(b[0] if b[0]!="—" else a[0])} <span class="tag t{t}">{["değişmedi","küçük değişiklik","değişti"][t]}</span></summary><div class="cols"><div class="col"><div class="lab">v1</div>{L}</div><div class="col"><div class="lab">v2</div>{Rr}</div></div></details>'
    body+=f'<section class="post" id="{f}"><h2>{html.escape(m2.TITLE)}</h2><p class="meta">{html.escape(m2.BYLINE[1])} · {len(F)} bulgu</p><table><thead><tr><th>Kontrol listesi</th><th>Yer</th><th>v1\'deki sorun</th><th>v2\'deki değişiklik</th></tr></thead><tbody>{frows}</tbody></table><h3>Bölüm bölüm</h3>{rows}</section>'
chips="".join(f'<span class="chip">{html.escape(k)} <b>{v}</b></span>' for k,v in sorted(allcnt.items()))
page=f'''<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Otizmde erken belirtiler · kontrol öncesi ve sonrası</title><style>
:root{{--g:#12312B;--g2:#3E5650;--o:#E8A33D;--bg:#F4F6F3}}*{{box-sizing:border-box}}body{{margin:0;font:16px/1.6 system-ui,-apple-system,"Segoe UI",sans-serif;color:var(--g);background:var(--bg)}}
main{{max-width:1240px;margin:0 auto;padding:32px 20px 80px}}h1{{font-size:clamp(24px,3vw,34px);line-height:1.2;margin:0 0 8px}}h2{{font-size:24px;margin:0 0 4px;line-height:1.25}}h3{{font-size:17px;margin:24px 0 10px}}
.lead{{color:var(--g2);max-width:840px}}.chip{{display:inline-block;background:#fff;border:1px solid #D5DED9;border-radius:999px;padding:4px 12px;font-size:14px;margin:0 6px 6px 0}}.chip b{{color:var(--o)}}
nav.toc{{display:flex;flex-wrap:wrap;gap:8px;margin:18px 0 28px}}nav.toc a{{background:#E3ECE7;color:var(--g);text-decoration:none;border-radius:999px;padding:6px 14px;font-size:14px}}nav.toc b{{color:var(--o)}}
.post{{background:#fff;border-radius:18px;padding:24px;margin:0 0 28px;border:1px solid #E4EAE6;scroll-margin-top:12px}}.meta{{color:var(--g2);margin:0 0 14px;font-size:14px}}
table{{width:100%;border-collapse:collapse;font-size:14px}}th,td{{text-align:left;vertical-align:top;padding:8px 10px;border-bottom:1px solid #E4EAE6}}th{{background:#E3ECE7}}td:first-child{{white-space:nowrap;font-weight:600}}
ins{{background:#DCEFE3;text-decoration:none;border-radius:3px}}del{{background:#F8DEDA;color:#7A2E22;border-radius:3px}}
details.blk{{border:1px solid #E4EAE6;border-radius:12px;padding:10px 14px;margin:0 0 8px}}summary{{cursor:pointer;font-weight:600}}.cols{{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:10px;font-size:15px}}.lab{{font-size:12px;font-weight:600;color:var(--g2);text-transform:uppercase}}
.tag{{font-size:12px;border-radius:999px;padding:2px 10px;margin-left:6px}}.t0{{background:#EEF1EF;color:#6B7C76}}.t1{{background:#FBEBD0;color:#8A5A12}}.t2{{background:var(--o);color:#fff}}
@media(max-width:760px){{.cols{{grid-template-columns:1fr}}td:first-child{{white-space:normal}}}}
</style></head><body><main><h1>Otizmde erken belirtiler · yeniden yazım, kontrolün etkisi</h1>
<p class="lead">Yeniden yazılan yazının kontrol listesinden geçmeden önceki (v1) ve sonraki (v2) hâli. v1'i bir ajan yazdı, kontrolü yazmamış ayrı bir ajan yaptı. <strong>Plandan bir sapma:</strong> kontrol, 10. bölümü (\"Değerlendirmeyi beklerken: Evde yapabilecekleriniz ve size destek\") \"Ne zaman beklemeden bir uzmana danışmalı?\" yaptı; evde yapılabilecekler 9. bölüme kısaltılarak taşındı, aile desteği 10. bölümde kaldı. Toplam {total} bulgu. Değişen bölümler açık, değişmeyenler kapalı gelir.</p>
<div>{chips}</div><nav class="toc">{nav}</nav>{body}</main></body></html>'''
open(G/"erken-belirtiler/karsilastirma.html","w").write(page); print("ok",len(folders),total)
