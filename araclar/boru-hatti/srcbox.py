"""Kaynaklar bölümü: kullanıcının seçtiği C tasarımı (kaynak notu + açılır liste)."""
import re, sys, pathlib
sys.path.insert(0, "/home/claude/hasatozelegitim/araclar")
import ortak_css
OLD_CSS = [".rh-src{margin:48px 0 0;padding-top:20px;border-top:1px solid #D9E0DC;font-size:15px;line-height:1.6;color:#3E5650}",
           ".rh-src ul{margin:8px 0 0;padding:0 0 0 18px;display:flex;flex-direction:column;gap:6px}",
           ".rh-src a{color:#3E5650}"]
NEW_CSS = (".rh-src{margin:48px 0 0;border-radius:16px;background:#E3ECE7;font-size:15px;line-height:1.6;color:#3E5650}"
 ".rh-src summary{display:flex;align-items:center;gap:14px;padding:16px 20px;cursor:pointer;list-style:none}"
 ".rh-src summary::-webkit-details-marker{display:none}"
 ".rh-src summary svg{flex:0 0 auto}"
 ".rh-src .rh-src-n{flex:1;min-width:0}"
 ".rh-src .rh-src-n strong{color:#12312B}"
 ".rh-src .rh-src-t{font-size:14px;font-weight:600;color:#12312B;text-decoration:underline;text-underline-offset:3px;white-space:nowrap}"
 ".rh-src[open] .rh-src-o,.rh-src:not([open]) .rh-src-c{display:none}"
 ".rh-src ol{margin:0;padding:0 20px 18px 40px;display:flex;flex-direction:column;gap:6px}"
 ".rh-src a{color:#3E5650}")
BOOK = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#3E5650" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"></path><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"></path></svg>'
TXT = {"tr": ("Bu yazı <strong>{n} kaynağa</strong> dayanıyor.", "Kaynakları gör", "Kaynakları gizle"),
       "de": ("Dieser Beitrag stützt sich auf <strong>{n} Quellen</strong>.", "Quellen anzeigen", "Quellen ausblenden")}

TBL_CSS = ("@media (max-width:700px){.rh-body table,.rh-body thead,.rh-body tbody,.rh-body tr,.rh-body td{display:block;width:auto}"
 ".rh-body thead{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}"
 ".rh-body tr{padding:14px 0;border-bottom:1px solid #D9E0DC}"
 ".rh-body td{padding:2px 0;border:0;white-space:normal!important}"
 ".rh-body td:first-child{font-weight:700;color:#12312B;font-size:15px}"
 ".rh-body td[data-label]:not(:first-child)::before{content:attr(data-label);display:block;margin-top:8px;font-size:12px;font-weight:600;letter-spacing:.04em;text-transform:uppercase;color:#3E5650}}")
OLD_TBL = re.compile(r"@media \(max-width:\d+px\)\{\.rh-body table\{display:block.*?min-width:9[46]px\}\}")

import html as _H
_EX = None
def _excerpts():
    global _EX
    if _EX is None:
        _EX = {"Otizm nedir? Ailelerin bilmesi gerekenler": "Otizmin ne olduğu, spektrum, iletişim, tekrarlayıcı davranışlar, duyusal farklılıklar, nedenler ve tanı: aileler için temel bilgiler tek sayfada.",
               "Was ist Autismus? Was Eltern wissen sollten": "Was Autismus ist, das Spektrum, Kommunikation, wiederholende Verhaltensweisen, Wahrnehmung, Ursachen und Diagnose: die Grundlagen für Eltern auf einer Seite."}
        for f in ("Blog.dc.html", "BlogDe.dc.html"):
            t = open("/home/claude/hasatozelegitim/tasarim/" + f, encoding="utf-8").read()
            for m in re.finditer(r"\{ cat: '([^']*)', title: '((?:[^'\\]|\\.)*)', excerpt: '((?:[^'\\]|\\.)*)'", t):
                _EX[m.group(2).replace("\\'", "'")] = m.group(3).replace("\\'", "'")
    return _EX

REL_CSS = (".rel-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:20px;margin-top:28px}"
 ".rel-grid:has(>a:nth-child(3)){grid-template-columns:repeat(3,1fr)}"
 ".rel-grid>a{display:flex;flex-direction:column;gap:14px;box-sizing:border-box;padding:clamp(22px,3vw,36px) clamp(22px,3vw,40px);border-radius:24px;background:#FFFFFF;border:1px solid #B7C6BF;color:#12312B;text-decoration:none}"
 ".rel-chip{align-self:flex-start;padding:6px 12px;border-radius:999px;background:#D6E2DB;font-size:13px;font-weight:600}"
 ".rel-grid>a h3{margin:0;font-family:'Bricolage Grotesque',sans-serif;font-weight:600;font-size:clamp(18px,1.7vw,22px);line-height:1.3;letter-spacing:-0.01em;display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:2;overflow:hidden}"
 ".rel-grid>a p{margin:0;font-size:16px;line-height:1.6;color:#3E5650;display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:3;overflow:hidden}"
 ".rel-more{margin-top:auto;padding-top:4px;font-size:15px;font-weight:600}"
 ".rel-grid:has(>a:only-child){grid-template-columns:1fr}"
 "@media (min-width:761px){.rel-grid>a:only-child{display:grid!important;grid-template-columns:1fr auto;grid-template-areas:'c m' 't m' 'e m';gap:12px 40px;align-items:center}"
 ".rel-grid>a:only-child .rel-chip{grid-area:c;justify-self:start}.rel-grid>a:only-child h3{grid-area:t}.rel-grid>a:only-child p{grid-area:e}.rel-grid>a:only-child .rel-more{grid-area:m;margin:0;padding:0;white-space:nowrap}}"
 "@media (max-width:760px){.rel-grid,.rel-grid:has(>a:nth-child(3)){grid-template-columns:1fr}.rel-grid>a{padding:22px}}")
_CL = "display: -webkit-box; -webkit-box-orient: vertical; -webkit-line-clamp: %d; overflow: hidden"
def related(t, lang):
    if "</article>" not in t: return t
    i = t.index("</article>"); head, tail = t[:i], t[i:]
    ex = _excerpts(); more = "Yazıyı oku →" if lang == "tr" else "Beitrag lesen →"
    def card(m):
        href, cat, title = m.group(1), m.group(2), m.group(3)
        e = ex.get(_H.unescape(title))
        more_ = ("Rehberi oku →" if lang == "tr" else "Ratgeber lesen →") if href.startswith("BlogRehber") else more
        if not e: return m.group(0)
        return (f'<a href="{href}" style="display: flex; flex-direction: column;">\n'
                f'<span class="rel-chip">{cat}</span>\n'
                f'<h3 title="{title}">{title}</h3>\n'
                f'<p>{_H.escape(e, quote=False)}</p>\n'
                f'<span class="rel-more">{more_}</span>\n</a>')
    tail = re.sub(r'<a href="(Blog[A-Za-z]+\.dc\.html)" style="display: flex[^>]*>\s*<span[^>]*>([^<]*)</span>\s*<h3[^>]*>([^<]*)</h3>(?:\s*<p[^>]*>[^<]*</p>)?\s*<span[^>]*>[^<]*</span>\s*</a>', card, tail)
    for g in ("display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 300px), 1fr)); gap: 20px; margin-top: 28px", "display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 300px), 1fr)); gap: 20px; margin-top: 28px"):
        tail = tail.replace('<div style="' + g + '">', '<div class="rel-grid">')
    return head + tail

def tables(t):
    def one(m):
        tb=m.group(0)
        heads=[re.sub(r"<[^>]+>","",h).strip() for h in re.findall(r"<th[^>]*>(.*?)</th>",tb,re.S)]
        if not heads: return tb
        def row(r):
            i=[0]
            def td(mm):
                k=i[0]; i[0]+=1
                if "data-label" in mm.group(0) or k>=len(heads): return mm.group(0)
                return "<td data-label=\""+heads[k].replace('"','&quot;')+"\""+mm.group(1)+">"
            return re.sub(r"<td([^>]*)>",td,r.group(0))
        return re.sub(r"<tr>.*?</tr>",row,tb,flags=re.S)
    return re.sub(r"<table.*?</table>",one,t,flags=re.S)

def apply(t, lang):
    """Kaynak kutusu, tablo etiketleri, ilgili kartlar; CSS araclar/ortak/yazi.css'ten gelir."""
    t = related(t, lang)
    if "<table" in t:
        t = tables(t)
    m = re.search(r'<div class="rh-src"><strong[^>]*>[^<]*</strong><ul>(.*?)</ul></div>', t, re.S)
    if m:
        items = m.group(1); n = items.count("<li")
        lead, o, c = TXT[lang]
        box = (f'<details class="rh-src"><summary>{BOOK}<span class="rh-src-n">{lead.format(n=n)}</span>'
               f'<span class="rh-src-t"><span class="rh-src-o">{o}</span><span class="rh-src-c">{c}</span></span></summary>'
               f'<ol>{items}</ol></details>')
        t = t[:m.start()] + box + t[m.end():]
    return ortak_css.inject(t)

if __name__ == "__main__":
    for f in sys.argv[1:]:
        p = pathlib.Path(f); lang = "de" if f.endswith("De.dc.html") else "tr"
        t = p.read_text(); t2 = apply(t, lang)
        print(f, "changed" if t2 != t else "UNCHANGED"); p.write_text(t2)
