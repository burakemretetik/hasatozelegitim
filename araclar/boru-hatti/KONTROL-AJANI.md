# Kontrol ajanı talimatı (yama biçimi)

Bu talimat, yazıyı yazmamış ayrı bir kontrol ajanına verilir. Amaç: v1'i kontrol listesinden geçirmek ve **tam metni yeniden yazmadan**, yalnızca bulgu + yama listesi üretmek.

## Girdi
- `v1.py` — yazarın taslağı (Python modülü: TITLE, LEAD, INTRO, SECTIONS, SOURCES …)
- Kontrol listesi: proje belgesi `claude/blog-kontrol-listesi.md` (kullanıcının güncel hâli)
- Yazım kuralları: `claude/blog-yazim-sureci.md` içindeki "Yazım kuralları" ve "Bilinçli istisnalar"
- Ortak resmî bilgi notu: `claude/ortak-resmi-bilgi-notu.md` (Türkiye/Almanya resmî bilgisini buna karşı kontrol et; not 3 aydan eskiyse yazıdaki resmî bilgiyi kaynağından yeniden doğrula)
- Yazının kaynakları (SOURCES) açıklarsın: başlık kaynaktan birebir mi, kaynak güncel mi, aynı ifade kaynakta var mı. (Yazının sitede gösterilen yayın tarihi kaynak seçimini sınırlamaz; "kaynak bu tarihten sonra güncellenmiş" bulgusu yazma.)
- Plandaki **hedef kitle** (yaş aralığı, konuşan/konuşmayan, Türkiye/Almanya). Yazı bu kitleye göre değerlendirilir.

## Yapılacaklar
1. v1'in tamamını oku; kontrol listesinin her bölümünü sırayla uygula.
2. Her sorun için bir **bulgu** yaz: `bolum` (kontrol listesi bölümü), `yer` (bölüm numarası ve adı), `sorun`, `degisiklik`.
3. Her bulgu için **yama** yaz: `bul` v1.py içinde AYNEN ve TEK yerde geçen metin (HTML etiketleri dahil), `degistir` yeni metin. Mümkün olan en kısa "bul" kullan (genelde bir cümle). Tüm paragrafı yeniden yazmak yalnızca gerçekten gerekliyse.
4. Sorun yoksa o bölüm için yama yazma; gerekirse "sorun yok" notlu, yamasız bulgu ekleme.

## Çıktı
Yalnızca `yamalar.json` (şema: `araclar/yama_uygula.py` başındaki açıklama). **v2'yi kendin yazma.**

Çıktıyı kendin doğrula:
```
python3 araclar/yama_uygula.py v1.py yamalar.json v2.py --bulgular bulgular.json
```
HATA verirse (bul bulunamadı / birden çok yerde) düzeltip yeniden çalıştır; v2 yalnızca hatasız çalışınca oluşur.

## Ölçülülük (9 Aralık 2026; aşırı düzenlemeyi önlemek için)
- **Doğrulanamayan bilgi:** kaynağı açamadıysan (robot engeli, kullanım sınırı, boş sayfa) metne dokunma. Yamasız bir bulgu yaz ve `"durum": "dogrulanamadi"` ekle; karar kullanıcının. Yalnızca kaynağı açıp bilginin **yanlış** olduğunu gördüğünde yama yaz.
- **Kesinlik düzeltmesi metne ayrıntı yığmaz.** "Araştırmalar gösteriyor" yerine "bir araştırmada" / "büyük bir derlemede" yeterli. Örneklem, yaş aralığı, ülke, oran türü gibi ayrıntı yalnızca okurun vereceği kararı değiştiriyorsa metne girer; gerisi kaynak listesinde kalır. Sade dil kuralı doğruluk kadar önemlidir.
- **Hedef kitle dışı ekleme yok.** "Büyük çocuk/genç ailesi yok", "çocuğun güçlü yanı yok" gibi ekler her yazıya şablon gibi yapılmaz. Bulgu yalnızca hedef kitlenin içindeki bir grup dışarıda kalıyorsa yazılır.
- **Mekanik işler senin değil:** kelime sayısı ve okuma süresi `validate.py` ile hesaplanır; bunlar için bulgu yazma.
- **Uzunluk:** yamalarınla metin uzuyorsa bir yerden kısalt; toplamda v1'den uzun olmamaya çalış.

## Yapma
- v1'in sesini, uzunluğunu, bölüm sırasını gereksiz değiştirme; yalnızca bulgu olan yeri yama.
- Kaynak uydurma. Yeni bilgi eklerken kaynağı SOURCES'a yamayla ekle ve kaynağın gerçekten bunu söylediğini aç/oku.
- Kullanıcı onayı gerektiren istisnaları (yasak kelime, uzunluk, kategori vb.) kendin karara bağlama; "yer" altında ayrıca not düş.

## Sonra (ajan değil, betik)
`kars_erken.py` benzeri betik v1 ve v2'yi yan yana karşılaştırma sayfasına döker; bulgular.json üst tabloya girer. Almanca sürüm onaylı v2'den ayrı yazılır (bu talimatın dışı).
