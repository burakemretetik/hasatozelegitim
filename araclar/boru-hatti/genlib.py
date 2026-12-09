"""Generate BlogRehber(.De).dc.html artboards and add the guide card to Blog(.De).dc.html."""
import re, sys, html as H
sys.path.insert(0, "/home/claude/work")
import icerik_tr, icerik_de

D = "/home/claude/hasatozelegitim/tasarim/"
FONT_H = "font-family: 'Bricolage Grotesque', sans-serif"

CSS = """/* rh */
.rh-grid{max-width:808px;margin:0 auto;padding:0 24px}
.rh-body .rh-toc{margin:8px 0 8px;padding:24px 28px 12px;border-radius:20px;background:#E3ECE7}
.rh-toc-head{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;gap:4px 12px;margin-bottom:12px}
.rh-toc-head b{font-size:13px;font-weight:600;letter-spacing:0.08em;text-transform:uppercase;color:#12312B}
.rh-toc-head span{font-size:14px;color:#3E5650}
.rh-body .rh-toc ol{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));column-gap:24px;row-gap:0;counter-reset:rh}
.rh-toc li{counter-increment:rh}
.rh-toc a{display:flex;gap:12px;height:100%;box-sizing:border-box;padding:12px 0;border-top:1px solid #C9D3CE;color:#12312B;text-decoration:none;font-size:16px;line-height:1.35}
.rh-toc a::before{content:counter(rh, decimal-leading-zero);flex:0 0 20px;font-size:13px;font-weight:600;color:{{accent}};padding-top:2px}
.rh-toc a:hover span{text-decoration:underline;text-underline-offset:3px}
@media (max-width: 860px){.rh-body .rh-toc ol{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width: 560px){.rh-body .rh-toc{padding:18px 18px 6px;border-radius:18px}.rh-body .rh-toc ol{grid-template-columns:1fr}.rh-toc a{padding:10px 0;font-size:15px}}
.rh-body{font-size:clamp(17px,1.3vw,19px);line-height:1.7}
.rh-body p{margin:0 0 22px}
.rh-body ul,.rh-body ol{margin:0 0 24px;padding:0 0 0 22px;display:flex;flex-direction:column;gap:10px}
.rh-body h3{margin:32px 0 10px;FONTH;font-weight:600;font-size:clamp(18px,1.6vw,21px);line-height:1.3}
.rh-sec{scroll-margin-top:20px;padding-top:28px}
.rh-sec h2{margin:0 0 16px;FONTH;font-weight:600;font-size:clamp(22px,2.3vw,30px);line-height:1.22;letter-spacing:-0.01em}
.rh-sec h2 span{display:block;margin-bottom:6px;font-family:Inter,system-ui,sans-serif;font-size:13px;font-weight:600;letter-spacing:0.08em;color:#8A9C96}
.rh-kisa{margin:0 0 24px;padding:18px 22px;border-radius:16px;background:#E3ECE7;border-left:4px solid {{accent}}}
.rh-kisa b{display:block;margin-bottom:4px;font-size:13px;font-weight:600;letter-spacing:0.08em;text-transform:uppercase;color:#3E5650}
.rh-kisa p{margin:0!important;font-size:clamp(16px,1.25vw,18px);line-height:1.6}
@media (max-width:700px){.rh-body table{display:block;max-width:100%;overflow-x:auto;-webkit-overflow-scrolling:touch}.rh-body table td,.rh-body table th{min-width:130px;overflow-wrap:break-word;hyphens:auto}.rh-body table td:first-child,.rh-body table th:first-child{min-width:96px}}.rh-src{margin:48px 0 0;padding-top:20px;border-top:1px solid #D9E0DC;font-size:15px;line-height:1.6;color:#3E5650}
.rh-src ul{margin:8px 0 0;padding:0 0 0 18px;display:flex;flex-direction:column;gap:6px}
.rh-src a{color:#3E5650}
@media (max-width: 640px){.rh-card-toc{display:none}}
.rh-body table{width:100%;margin:8px 0 24px;border-collapse:collapse;font-size:15px;line-height:1.45}
.rh-body th,.rh-body td{padding:10px 12px;border-bottom:1px solid #D9E0DC;text-align:left;vertical-align:top}
.rh-body thead th{background:#E3ECE7;font-weight:600}
.rh-body thead th span{font-weight:400;font-size:13px;color:#3E5650}
.rh-body tbody td:first-child{font-weight:600;white-space:nowrap}
@media (max-width: 560px){.rh-body table{font-size:14px}.rh-body th,.rh-body td{padding:8px 6px}}
/* /rh */""".replace("FONTH", FONT_H)

MARK = ('<svg width="26" height="26" viewBox="0 0 40 40" aria-hidden="true"><path d="M20 38.5 V13.5" fill="none" stroke="#F4F6F3" stroke-width="1.6" stroke-linecap="round"></path>'
        + "".join(f'<path transform="translate({x} {y}) rotate({r})" d="M0 -6 C 2.4 -3, 2.4 3, 0 6 C -2.4 3, -2.4 -3, 0 -6 Z" fill="{{{{accent}}}}"></path>'
                  for x, y, r in [(20, 6.5, 0), (16.2, 12.9, -32), (23.8, 12.9, 32), (16.2, 19.4, -32), (23.8, 19.4, 32), (16.2, 25.9, -32), (23.8, 25.9, 32)])
        + '</svg>')
CHEV = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#12312B" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="m6 9 6 6 6-6"></path></svg>'


def toc(c):
    items = "".join(f'<li><a href="#{sid}"><span>{h}</span></a></li>' for sid, h, _, _ in c.SECTIONS)
    meta = (f"{len(c.SECTIONS)} bölüm · " + c.CARD["meta"]) if c.TOC_LABEL == "İçindekiler" else (f"{len(c.SECTIONS)} Abschnitte · " + c.CARD["meta"])
    return f'<nav class="rh-toc" aria-label="{c.TOC_LABEL}"><div class="rh-toc-head"><b>{c.CARD["inside"]}</b><span>{meta}</span></div><ol>{items}</ol></nav>'


def article(c, blog_page, cta_link, lang):
    secs = []
    for i, (sid, h, kisa, body) in enumerate(c.SECTIONS, 1):
        secs.append(f'<section id="{sid}" class="rh-sec" aria-labelledby="{sid}-b">\n'
                    f'<h2 id="{sid}-b"><span>{i:02d}</span>{h}</h2>\n'
                    f'<div class="rh-kisa"><b>{c.KISACA}</b><p>{kisa}</p></div>\n{body}\n</section>')
    src = "".join(f'<li><a href="{u}">{H.escape(t)}</a></li>' for u, t in c.SOURCES)
    crumb_aria = "Konum" if lang == "tr" else "Brotkrümelnavigation"
    return f"""<article>
<div class="rh-grid">
<header style="padding: clamp(48px, 6vw, 88px) 0 0">
<nav aria-label="{crumb_aria}" style="display: flex; gap: 8px; font-size: 15px; color: #3E5650">
<a href="{blog_page}" style="display: inline-block; padding: 10px 0; margin: -10px 0; text-decoration: none; color: #3E5650">Blog</a><span aria-hidden="true">/</span><span>{c.CRUMB}</span>
</nav>
<h1 style="margin: 20px 0 0; {FONT_H}; font-weight: 650; font-size: clamp(30px, 4.4vw, 54px); line-height: 1.1; letter-spacing: -0.03em">{c.TITLE}</h1>
<p style="margin: 20px 0 0; font-size: clamp(18px, 1.5vw, 21px); line-height: 1.55; color: #3E5650">{c.LEAD}</p>
<div style="display: flex; align-items: center; gap: 14px; margin-top: 32px; padding: 20px 0; border-top: 1px solid #D9E0DC; border-bottom: 1px solid #D9E0DC">
<div style="width: 48px; height: 48px; border-radius: 50%; background: #12312B; display: flex; align-items: center; justify-content: center" aria-hidden="true">{MARK}</div>
<div style="font-size: 15px; line-height: 1.4">
<div style="font-weight: 600">{c.BYLINE[0]}</div>
<div style="color: #3E5650">{c.BYLINE[1]}</div>
</div>
</div>
</header>
<div class="rh-body" style="padding: 28px 0 0">
{c.INTRO}
{toc(c)}
{chr(10).join(secs)}
<div class="rh-src"><strong style="color: #12312B">{c.SOURCES_LABEL}</strong><ul>{src}</ul></div>
</div>
</div>

<div style="max-width: 808px; margin: 0 auto; padding: 48px 24px 0">
{cta_link}
</div>
</article>
"""


def related(c, sec_id):
    cards = "".join(f"""
<a href="{p}" style="display: flex; flex-direction: column; gap: 14px; box-sizing: border-box; padding: clamp(22px, 3vw, 32px); border-radius: 24px; background: #FFFFFF; border: 1px solid #B7C6BF; color: #12312B; text-decoration: none">
<span style="align-self: flex-start; padding: 6px 12px; border-radius: 999px; background: #D6E2DB; font-size: 13px; font-weight: 600">{cat}</span>
<h3 style="margin: 0; {FONT_H}; font-weight: 600; font-size: clamp(18px, 1.5vw, 20px); line-height: 1.3; display: -webkit-box; -webkit-box-orient: vertical; -webkit-line-clamp: 2; overflow: hidden">{t}</h3>
<span style="font-size: 15px; font-weight: 600">{more}</span>
</a>""" for p, cat, t, more in c.RELATED)
    return f"""<section aria-labelledby="{sec_id}" style="padding: clamp(64px, 8vw, 104px) 24px">
<div style="max-width: 1200px; margin: 0 auto">
<h2 id="{sec_id}" style="margin: 0; {FONT_H}; font-weight: 600; font-size: clamp(22px, 2.6vw, 32px); letter-spacing: -0.02em">{c.RELATED_TITLE}</h2>
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 300px), 1fr)); gap: 20px; margin-top: 28px">{cards}
</div>
</div>
</section>
"""


def make(src_name, out_name, c, lang, other_src, other_out, blog_page, rel_id, height):
    s = open(D + src_name, encoding="utf-8").read()
    s = re.sub(r"<title>.*?</title>", f"<title>{c.TITLE} · Hasat Özel Eğitim</title>", s, count=1)
    s = s.replace(f'href="{other_src}"', f'href="{other_out}"', 1)  # language switch
    s = s.replace("</style>\n</helmet>", CSS + "\n</style>\n</helmet>", 1)
    a0, a1 = s.index("<article>"), s.index("</article>") + len("</article>")
    old_art = s[a0:a1]
    cta = re.search(r'<div style="padding: clamp\(2[48]px, 4vw, 40px\); border-radius: 24px; background: #12312B.*?</a>\n</div>', old_art, re.S).group(0)
    r0 = s.index("<section aria-labelledby=", a1)
    r1 = s.index("</section>", r0) + len("</section>\n")
    s = s[:a0] + article(c, blog_page, cta, lang) + "\n" + related(c, rel_id) + s[r1:]
    s = re.sub(r'"\$preview":\{"width":1440,"height":\d+\}', f'"$preview":{{"width":1440,"height":{height}}}', s)
    import srcbox
    s = srcbox.apply(s, lang)
    open(D + out_name, "w", encoding="utf-8").write(s)
    print("wrote", out_name, len(s))


def blog_card(c, target):
    items = "".join(f'<li style="display: flex; gap: 10px; padding: 6px 0; border-top: 1px solid #C9D3CE"><span style="flex: 0 0 22px; font-size: 13px; font-weight: 600; color: #6B807A; padding-top: 2px">{i:02d}</span><span>{h}</span></li>'
                    for i, (_, h, _, _) in enumerate(c.SECTIONS, 1))
    return f"""<section data-rehber>
<div style="max-width: 1200px; margin: 0 auto; padding: 8px 24px 20px">
<a href="{target}" style="display: flex; flex-wrap: wrap; gap: clamp(24px, 4vw, 56px); align-items: stretch; padding: clamp(28px, 4vw, 48px); border-radius: 28px; background: #E3ECE7; border: 1px solid #C9D3CE; color: #12312B; text-decoration: none">
<div style="flex: 1 1 440px; min-width: 0; display: flex; flex-direction: column; gap: 18px">
<span style="align-self: flex-start; padding: 6px 12px; border-radius: 999px; background: {{{{accent}}}}; font-size: 13px; font-weight: 600; color: #FFFFFF">{c.CARD["label"]}</span>
<h2 style="margin: 0; {FONT_H}; font-weight: 600; font-size: clamp(24px, 3vw, 40px); line-height: 1.15; letter-spacing: -0.02em">{c.TITLE}</h2>
<p style="margin: 0; max-width: 560px; font-size: clamp(16px, 1.3vw, 18px); color: #3E5650">{c.CARD["desc"]}</p>
<span style="margin-top: auto; display: flex; flex-wrap: wrap; gap: 6px 18px; align-items: baseline"><span style="font-weight: 600">{c.CARD["more"]}</span><span style="font-size: 15px; color: #3E5650">{c.CARD["meta"]}</span></span>
</div>
<div class="rh-card-toc" style="flex: 1 1 300px; min-width: 0; max-width: 420px">
<p style="margin: 0 0 8px; font-size: 13px; font-weight: 600; letter-spacing: 0.08em; text-transform: uppercase; color: #3E5650">{c.CARD["inside"]}</p>
<ol style="list-style: none; margin: 0; padding: 0; font-size: 15px; line-height: 1.4">{items}</ol>
</div>
</a>
</div>
</section>

"""


def patch_blog(name, c, target):
    s = open(D + name, encoding="utf-8").read()
    s = re.sub(r"<section data-rehber>.*?</section>\n\n", "", s, flags=re.S)
    if "/* rh-card */" not in s:
        s = s.replace("</style>\n</helmet>", "/* rh-card */@media (max-width: 640px){.rh-card-toc{display:none}}/* /rh-card */\n</style>\n</helmet>", 1)
    # insert before the dark featured card section
    i = s.index('<section>\n<div style="max-width: 1200px; margin: 0 auto; padding: 16px 24px 0">')
    s = s[:i] + blog_card(c, target) + s[i:]
    open(D + name, "w", encoding="utf-8").write(s)
    print("patched", name)

