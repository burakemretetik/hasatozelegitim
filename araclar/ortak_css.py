"""Yazı sayfalarının ortak CSS'i tek dosyada: araclar/ortak/yazi.css

Tasarımı değiştirmek için yalnızca yazi.css düzenlenir, sonra:
    python3 araclar/ortak_css.py          # tüm yazı sayfalarına uygular
    python3 araclar/ortak_css.py --kontrol  # eşitlik kontrolü (fark varsa 1 döner)
    python3 araclar/build_site.py tasarim .

Yazı sayfalarında ortak blok /* ORTAK:BASLA */ ... /* ORTAK:BITIS */ arasındadır.
Yeni yazılar (genlib/srcbox) bu işaretli bloğu otomatik alır.
"""
import re, sys, pathlib, glob

KOK = pathlib.Path(__file__).resolve().parent.parent
CSS = (KOK / "araclar" / "ortak" / "yazi.css").read_text(encoding="utf-8")
BAS, BIT = "/* ORTAK:BASLA */", "/* ORTAK:BITIS */"
BLOK = f"{BAS}\n{CSS.rstrip()}\n{BIT}\n"


def inject(t):
    """Sayfanın <helmet> CSS'indeki ortak bloğu yazi.css ile değiştirir (yoksa ekler)."""
    m = re.search(r"<helmet>.*?</helmet>", t, re.S)
    if not m or "</article>" not in t:
        return t
    h = m.group(0)
    if BAS in h:
        i = h.index(BAS); j = h.index(BIT) + len(BIT) + 1
    elif "/* rh */" in h:  # eski, işaretsiz blok: ilk /* rh */'dan stilin sonuna kadar
        i = h.index("/* rh */"); j = h.rfind("</style>")
    else:
        return t  # eski tasarımlı taslak sayfalar
    h2 = h[:i] + BLOK + h[j:]
    return t[:m.start()] + h2 + t[m.end():]


def main():
    kontrol = "--kontrol" in sys.argv
    degisen = []
    for f in sorted(glob.glob(str(KOK / "tasarim" / "Blog*.dc.html"))):
        p = pathlib.Path(f); t = p.read_text(encoding="utf-8"); t2 = inject(t)
        if t2 != t:
            degisen.append(p.name)
            if not kontrol:
                p.write_text(t2, encoding="utf-8")
    print(("FARKLI: " if kontrol else "güncellendi: ") + (", ".join(degisen) or "hiçbiri"))
    return 1 if (kontrol and degisen) else 0


if __name__ == "__main__":
    sys.exit(main())
