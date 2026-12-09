# Blog üretim hattı araçları

Yedek ve kalıcı kopya. Çalışma dizini `/home/claude/work` (oturum başında bu klasörü oraya kopyala; ephemeral). Asıl akış: `claude/blog-yazim-sureci.md`.

| Dosya | İş |
|---|---|
| `genlib.py` | Modülden (TITLE, SECTIONS …) artboard üretir (`make(...)`), kaynak kutusu ve ilgili kartlar için `srcbox` çağırır |
| `srcbox.py` | Kaynak kutusu, tablo etiketleri, ilgili yazı kartları; CSS'i `araclar/ortak_css.py` ile ortak dosyadan alır |
| `integrate.py` | Yeni yazıyı siteye ekler (artboard, build_site kayıtları, canvas) |
| `validate.py` | Yazı modülünü şemaya göre doğrular |
| `karslib.py`, `kars_erken.py` | v1/v2 yan yana karşılaştırma sayfası |
| `KONTROL-AJANI.md` | Kontrol ajanı talimatı (bulgu + yama; `araclar/yama_uygula.py`) |
| `BRIEF.md` | Yazar ajan bilgi notu (toplu gece üretimi için yazıldı; tek tek yazımda kısaltılmadı, kullanıcı kararı 9 Aralık) |
| `ornek/` | Örnek yazı ("Konuşmayan çocuk") ve v1/v2 örneği |

Üst klasördeki araçlar: `build_site.py` (derleme), `ortak_css.py` + `ortak/yazi.css` (ortak tasarım), `kontrol_site.py` (derleme sonrası kontrol), `yama_uygula.py` (v2 üretimi).

Dikkat: `srcbox.py` ve `genlib.py` kodda `/home/claude/hasatozelegitim` ve `/home/claude/work` yollarını kullanır; farklı bir yere kopyalanırsa yolları düzelt.
