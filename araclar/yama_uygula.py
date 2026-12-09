"""Kontrol ajanının bulgu + yama listesinden v2 üretir (tam metni yeniden yazmak yerine).

Kullanım:
    python3 araclar/yama_uygula.py v1.py yamalar.json v2.py [--bulgular bulgular.json]

yamalar.json biçimi:
{
  "bulgular": [
    {
      "bolum":       "3 · Sade Türkçe",                 # kontrol listesi bölümü
      "yer":         "04 · Ne zaman uzmana danışılır",   # yazıda yeri
      "sorun":       "v1'deki sorun (bir iki cümle)",
      "degisiklik":  "v2'deki değişiklik (bir iki cümle)",
      "yama": [ {"bul": "v1'de aynen geçen metin", "degistir": "yeni metin"} ]
    }
  ]
}

Kurallar (bozulursa araç HATA verir, v2 yazılmaz):
  - "bul" v1 dosyasında TAM OLARAK BİR kez geçmeli (HTML etiketleriyle birlikte, aynen).
  - Yamalar sırayla uygulanır; bir yama öncekinin çıktısına dayanabilir.
  - "degistir" boş olabilir (silme). Birden çok yer aynı metni içeriyorsa "bul"u bağlamla uzat.
  - Bulgusu olup yaması olmayan kayıt serbest (ör. "değişiklik gerekmedi" notu): yalnızca rapora girer.
  - Ajan bir bilgiyi kaynağı açamadığı için doğrulayamadıysa metne dokunmaz: yamasız bulgu yazar ve
    "durum": "dogrulanamadi" ekler. Araç bunları ayrıca listeler; karar kullanıcıya bırakılır.

Çıktı: v2.py (yamalı modül) ve --bulgular verilirse karşılaştırma sayfasının beklediği
bulgular.json (bolum, yer, sorun, degisiklik).
"""
import json, sys, difflib, pathlib


def main(argv):
    if len(argv) < 4:
        print(__doc__); return 2
    v1p, yp, v2p = map(pathlib.Path, argv[1:4])
    bp = pathlib.Path(argv[argv.index("--bulgular") + 1]) if "--bulgular" in argv else None
    metin = v1p.read_text(encoding="utf-8")
    veri = json.loads(yp.read_text(encoding="utf-8"))
    hata, n_yama = [], 0
    for i, b in enumerate(veri["bulgular"], 1):
        for k, y in enumerate(b.get("yama", []), 1):
            bul, yeni = y["bul"], y.get("degistir", "")
            say = metin.count(bul)
            if say == 1:
                metin = metin.replace(bul, yeni, 1); n_yama += 1
            else:
                ad = f"bulgu {i} yama {k} ({b.get('yer','?')})"
                if say == 0:
                    yakin = difflib.get_close_matches(bul[:80], [l.strip() for l in metin.splitlines() if l.strip()], n=1, cutoff=0.5)
                    hata.append(f"{ad}: 'bul' v1'de yok. {'En yakın satır: ' + yakin[0][:140] if yakin else ''}")
                else:
                    hata.append(f"{ad}: 'bul' {say} yerde geçiyor; bağlamla uzat")
    if hata:
        print("HATA: yamalar uygulanamadı, v2 yazılmadı"); [print(" -", h) for h in hata]; return 1
    compile(metin, str(v2p), "exec")  # söz dizimi bozulmamış olmalı
    v2p.write_text(metin, encoding="utf-8")
    if bp:
        bp.write_text(json.dumps([{k: b.get(k, "") for k in ("bolum", "yer", "sorun", "degisiklik", "durum")} for b in veri["bulgular"]],
                                 ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(veri['bulgular'])} bulgu, {n_yama} yama uygulandı → {v2p}")
    acik = [b for b in veri["bulgular"] if b.get("durum") == "dogrulanamadi"]
    if acik:
        print(f"DOĞRULANAMADI ({len(acik)}) — metne dokunulmadı, kullanıcı karar verir:")
        for b in acik: print(f" - {b.get('yer','?')}: {b.get('sorun','')[:160]}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
