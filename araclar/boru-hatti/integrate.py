"""Gece yazılarını siteye ekler. Kullanım: python3 integrate.py klasör1 klasör2 ...  (sıra önemsiz)"""
import sys, re, json, html as H, importlib.util, pathlib
sys.path.insert(0, "/home/claude/work")
import genlib

G = pathlib.Path("/home/claude/work/gece")
R = pathlib.Path("/home/claude/hasatozelegitim")
T = R / "tasarim"

POSTS = {  # klasör: (artboard, tarih, TR slug, DE slug)
    "erken-belirtiler": ("BlogOtizm", "2026-02-15", "blog/otizmde-erken-belirtiler.html", "de/blog/fruehe-anzeichen-autismus.html"),
    "iki-dilli": ("BlogIkiDilli", "2026-03-01", "blog/iki-dilli-buyumek-ve-otizm.html", "de/blog/zweisprachig-aufwachsen-autismus.html"),
    "kriz": ("BlogKriz", "2026-03-05", "blog/kriz-anlari.html", "de/blog/wutanfall-oder-overload.html"),
    "oyun": ("BlogOyun", "2026-03-12", "blog/evde-oyunla-ogrenme.html", "de/blog/spielend-lernen-zu-hause.html"),
    "gorsel": ("BlogGorsel", "2026-03-16", "blog/gorsel-destekler-ve-sosyal-oykuler.html", "de/blog/visuelle-hilfen-social-stories.html"),
    "akraba": ("BlogAkraba", "2026-04-14", "blog/akrabalara-otizmi-anlatmak.html", "de/blog/autismus-in-der-familie-erklaeren.html"),
    "yeme": ("BlogYeme", "2026-05-16", "blog/secici-yeme.html", "de/blog/waehlerisches-essen.html"),
    "uyku": ("BlogUyku", "2026-08-02", "blog/otizmde-uyku.html", "de/blog/schlaf-autistische-kinder.html"),
    "tuvalet": ("BlogTuvalet", "2026-08-17", "blog/tuvalet-egitimi.html", "de/blog/toilettentraining.html"),
    "mucize": ("BlogMucize", "2026-10-13", "blog/mucize-tedavi-vaatleri.html", "de/blog/wunderheilung-autismus.html"),
    "okul": ("BlogOkul", "2026-10-28", "blog/anaokulu-ve-okul.html", "de/blog/kita-und-schulstart.html"),
    "erken-egitim": ("BlogErkenEgitim", "2026-11-21", "blog/erken-egitim.html", "de/blog/fruehe-foerderung.html"),
}


def load(p):
    s = importlib.util.spec_from_file_location(p.stem + str(abs(hash(str(p)))), p)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m


def sub(path, a, b, n=1):
    t = path.read_text(encoding="utf-8")
    assert t.count(a) == n, (path.name, a[:60], t.count(a))
    path.write_text(t.replace(a, b), encoding="utf-8")


def words(m):
    txt = m.INTRO + " ".join(k + b for _, _, k, b in m.SECTIONS)
    return len(re.sub(r"<[^>]+>", " ", txt).split())


def main(folders):
    folders = sorted(folders, key=lambda f: POSTS[f][1])
    B = R / "araclar/build_site.py"
    canvas = json.loads((T / "canvas.json").read_text())
    x = max(v.get("x", 0) for v in canvas["boards"].values()) + 1600
    for f in folders:
        art, date, trslug, deslug = POSTS[f]
        tr, de = load(G / f / "tr.py"), load(G / f / "de.py")
        h_tr, h_de = int(words(tr) * 3.6) + 900, int(words(de) * 3.6) + 900
        genlib.make("BlogKonusma.dc.html", art + ".dc.html", tr, "tr", "BlogKonusmaDe.dc.html", art + "De.dc.html", "Blog.dc.html", "ilgili", h_tr)
        genlib.make("BlogKonusmaDe.dc.html", art + "De.dc.html", de, "de", "BlogKonusma.dc.html", art + ".dc.html", "BlogDe.dc.html", "weiterlesen", h_de)
        # build_site config
        trt, det = tr.TITLE.replace('"', '\\"'), de.TITLE.replace('"', '\\"')
        sub(B, '    "BlogKonusma.dc.html": "BlogKonusmaDe.dc.html",\n', f'    "BlogKonusma.dc.html": "BlogKonusmaDe.dc.html",\n    "{art}.dc.html": "{art}De.dc.html",\n')
        sub(B, '    "BlogKonusma.dc.html": "2026-02-25", "BlogKonusmaDe.dc.html": "2026-02-25",\n',
            f'    "BlogKonusma.dc.html": "2026-02-25", "BlogKonusmaDe.dc.html": "2026-02-25",\n    "{art}.dc.html": "{date}", "{art}De.dc.html": "{date}",\n')
        sub(B, 'ORG_AUTHORED = {', f'ORG_AUTHORED = {{"{art}.dc.html", "{art}De.dc.html", ')
        md_tr, md_de = tr.META_DESC.replace('"', '\\"'), de.META_DESC.replace('"', '\\"')
        sub(B, '    "Kunye.dc.html": ("kunye/index.html"',
            f'    "{art}.dc.html": ("{trslug}", "tr",\n        "{md_tr}"),\n    "{art}De.dc.html": ("{deslug}", "de",\n        "{md_de}"),\n    "Kunye.dc.html": ("kunye/index.html"')
        sub(B, 'REAL_TITLES = {\n', f'REAL_TITLES = {{\n    "{trt}",\n    "{det}",\n')
        sub(B, 'POST_PAGE = {\n', f'POST_PAGE = {{\n    "{trt}": "{art}.dc.html",\n    "{det}": "{art}De.dc.html",\n')
        ex_tr, ex_de = tr.EXCERPT.replace('"', '\\"'), de.EXCERPT.replace('"', '\\"')
        sub(B, '        "posts": [\n            ("Otizm",', f'        "posts": [\n            ("Otizm", "{trt}", "{ex_tr}"),\n            ("Otizm",')
        sub(B, '        "posts": [\n            ("Autismus",', f'        "posts": [\n            ("Autismus", "{det}", "{ex_de}"),\n            ("Autismus",')
        # canvas blog lists (newest first)
        js = lambda s: s.replace("\\", "\\\\").replace("'", "\\'")
        t = (T / "Blog.dc.html").read_text(); i = t.index("      { cat: 'Otizm', title:")
        (T / "Blog.dc.html").write_text(t[:i] + f"      {{ cat: 'Otizm', title: '{js(tr.TITLE)}', excerpt: '{js(tr.EXCERPT)}' }},\n" + t[i:])
        t = (T / "BlogDe.dc.html").read_text(); i = t.index("      { cat: 'Autismus', title:")
        (T / "BlogDe.dc.html").write_text(t[:i] + f"      {{ cat: 'Autismus', title: '{js(de.TITLE)}', excerpt: '{js(de.EXCERPT)}' }},\n" + t[i:])
        canvas["boards"][art + ".dc.html"] = {"x": x, "y": 0, "w": 1440, "h": h_tr, "title": f"Blog · {tr.TITLE}", "expand": "fill", "is_interactive": True}
        canvas["boards"][art + "De.dc.html"] = {"x": x, "y": h_tr + 120, "w": 1440, "h": h_de, "title": f"Blog · {de.TITLE} (DE)", "expand": "fill", "is_interactive": True}
        canvas["order"] += [art + ".dc.html", art + "De.dc.html"]
        x += 1600
        print("ok", f, art, words(tr), words(de))
    (T / "canvas.json").write_text(json.dumps(canvas, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main(sys.argv[1:])
