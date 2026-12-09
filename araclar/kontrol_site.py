"""Derleme sonrası otomatik site kontrolü.

Kullanım (derlemeden sonra):
    python3 araclar/build_site.py tasarim .
    python3 araclar/kontrol_site.py            # hızlı (dosya) kontrolleri
    python3 araclar/kontrol_site.py --tarayici # + 390 px taşma taraması (Playwright)

HATA = yayından önce düzeltilir (çıkış kodu 1). UYARI = bakılır, bilinçli olabilir.

Kontroller (her blog yazısı için):
  1. "ilgili yazılar" bölümü var ve en az bir kart içeriyor
  2. "Bu yazı N kaynağa dayanıyor" N, listedeki kaynak sayısıyla aynı
  3. TR ve DE eşleşmesi: bölüm sayısı, kaynak sayısı, tablo sayısı eşit
  4. Sayı karşılaştırması: bir dilde geçip diğerinde geçmeyen sayılar (UYARI)
  5. Yasak kelimeler (TR: terapi, tedavi, hizmet, ücret; DE: Therapie) — istisnalar elle onaylanır (UYARI)
  6. Sayfa içi bağlantılar gerçek bir dosyaya gidiyor
  7. (--tarayici) 390 px genişlikte yatay taşma yok
"""
import re, sys, glob, pathlib, html

KOK = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://burakemretetik.github.io/hasatozelegitim/"
hatalar, uyarilar = [], []
IZINLI = [r"Özel Eğitim Hizmetleri\w*", r"Sosyal Hizmetler\w*", r"Hizmetler Bakanlığı\w*", r"dil ve konuşma terapist\w*"]


def yazilar():
    out = []
    for f in sorted(glob.glob(str(KOK / "blog" / "*.html")) + glob.glob(str(KOK / "de" / "blog" / "*.html"))):
        p = pathlib.Path(f)
        if p.name == "index.html":
            continue
        out.append(p)
    return out


def metin(t):
    t = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", t, flags=re.S)
    return html.unescape(re.sub(r"<[^>]+>", " ", t))


def sayilar(t):
    s = metin(re.sub(r'<details class="rh-src".*?</details>', " ", t, flags=re.S))
    s = re.sub(r"\d+\s*(?:dk|dakika|Min\.?|Minuten)\b", " ", s)  # okuma süresi dillere göre farklı olabilir
    s = re.sub(r"(\d+(?:[.,]\d+)?)\s*bin\w*", lambda m: str(int(float(m.group(1).replace(",", ".")) * 1000)), s)  # "13 bin" = 13.000
    s = re.sub(r"\b(\d{1,3})\.(\d{3})\b", r"\1\2", s)  # binlik ayraç
    s = re.sub(r"\b(\d{1,2})[.:]00\b", r"\1", s)  # saat: 15.00 = 15 Uhr
    s = re.sub(r"(\d),(\d)", r"\1.\2", s)
    return set(re.findall(r"\d+(?:\.\d+)?", s))


def kontrol(p, t):
    ad = str(p.relative_to(KOK))
    de = ad.startswith("de/")
    # 1 ilgili
    m = re.search(r'<section aria-labelledby="(?:ilgili|weiterlesen)".*?</section>', t, re.S)
    if not m:
        hatalar.append(f"{ad}: ilgili yazılar bölümü yok")
    elif "<a " not in m.group(0):
        hatalar.append(f"{ad}: ilgili yazılar bölümünde kart yok")
    # 2 kaynak sayısı
    k = re.search(r'<details class="rh-src">.*?<strong>(\d+)[^<]*</strong>.*?<ol>(.*?)</ol>', t, re.S)
    if not k:
        hatalar.append(f"{ad}: kaynak kutusu yok")
    elif int(k.group(1)) != k.group(2).count("<li"):
        hatalar.append(f"{ad}: kaynak sayısı {k.group(1)} ama listede {k.group(2).count('<li')}")
    # 5 yasak kelimeler
    govde = re.search(r'<article.*?</article>', t, re.S)
    g = metin(govde.group(0)) if govde else ""
    pat = r"\b(Therapie\w*)" if de else r"\b(terapi\w*|tedavi\w*|hizmet\w*|ücret\w*)"
    for ok in IZINLI:  # resmî kurum/mevzuat adları ve onaylı istisnalar
        g = re.sub(ok, " ", g, flags=re.I)
    if any(x in ad for x in ("mucize-tedavi", "wunderheilung")):
        g = ""  # "Mucize tedavi" yazısında eleştirilen yöntem adları serbest (süreç belgesi)
    for w in sorted(set(x.lower() for x in re.findall(pat, g, re.I))):
        uyarilar.append(f"{ad}: yasak kelime kontrolü: '{w}' (istisna ise süreç belgesindeki listede olmalı)")
    # 6 bağlantılar
    for h in re.findall(r'href="([^"#?]+)', t):
        if h.startswith(("http", "mailto:", "tel:", "data:", "//")):
            continue
        hedef = (p.parent / h).resolve()
        if not hedef.exists():
            hatalar.append(f"{ad}: kırık bağlantı {h}")


def eslesme(trp, dep, tt, dt):
    a, b = str(trp.relative_to(KOK)), str(dep.relative_to(KOK))
    for etiket, rx in (("bölüm", r'class="rh-sec"'), ("tablo", r"<table"), ("kaynak", r'<li')):
        if etiket == "kaynak":
            kt = re.search(r'<details class="rh-src">.*?<ol>(.*?)</ol>', tt, re.S); kd = re.search(r'<details class="rh-src">.*?<ol>(.*?)</ol>', dt, re.S)
            x, y = (kt.group(1).count("<li") if kt else 0), (kd.group(1).count("<li") if kd else 0)
        else:
            x, y = len(re.findall(rx, tt)), len(re.findall(rx, dt))
        if x != y:
            hatalar.append(f"{a} ↔ {b}: {etiket} sayısı farklı (TR {x}, DE {y})")
    st, sd = sayilar(re.search(r'<article.*?</article>', tt, re.S).group(0)), sayilar(re.search(r'<article.*?</article>', dt, re.S).group(0))
    fark_t = sorted(st - sd, key=float); fark_d = sorted(sd - st, key=float)
    if fark_t or fark_d:
        uyarilar.append(f"{a} ↔ {b}: yalnızca TR'de {fark_t[:12]} | yalnızca DE'de {fark_d[:12]} (aynı olgu mu bak)")


def tarayici(sayfalar):
    try:
        from playwright.sync_api import sync_playwright
    except Exception:
        uyarilar.append("Playwright yok: taşma taraması atlandı"); return
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for p in sayfalar:
            pg = b.new_page(viewport={"width": 390, "height": 800}); pg.goto(p.as_uri())
            w = pg.evaluate("document.documentElement.scrollWidth")
            if w > 390:
                hatalar.append(f"{p.relative_to(KOK)}: 390 px'te yatay taşma (scrollWidth {w})")
            pg.close()
        b.close()


def main():
    ps = yazilar(); icerik = {p: p.read_text(encoding="utf-8") for p in ps}
    for p in ps:
        kontrol(p, icerik[p])
    gorulen = set()
    for p in ps:
        t = icerik[p]
        if str(p.relative_to(KOK)).startswith("de/"):
            continue
        m = re.search(r'hreflang="de" href="' + re.escape(BASE) + r'([^"]+)"', t)
        if not m:
            uyarilar.append(f"{p.relative_to(KOK)}: Almanca karşılığı (hreflang) yok"); continue
        d = KOK / m.group(1)
        if not d.exists():
            hatalar.append(f"{p.relative_to(KOK)}: Almanca sayfa dosyası yok ({m.group(1)})"); continue
        gorulen.add(d); eslesme(p, d, t, icerik.get(d, d.read_text(encoding="utf-8")))
    for p in ps:
        if str(p.relative_to(KOK)).startswith("de/") and p not in gorulen:
            uyarilar.append(f"{p.relative_to(KOK)}: Türkçe karşılığı bulunamadı")
    if "--tarayici" in sys.argv:
        tarayici(ps)
    for h in hatalar: print("HATA  ", h)
    for u in uyarilar: print("UYARI ", u)
    print(f"\n{len(ps)} sayfa · {len(hatalar)} hata · {len(uyarilar)} uyarı")
    return 1 if hatalar else 0


if __name__ == "__main__":
    sys.exit(main())
