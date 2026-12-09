# Hasat Özel Eğitim blogu: gece yazı üretimi, ortak bilgi notu

Bu notu baştan sona oku. Hem yazar hem kontrol ajanları için geçerlidir.

## Site ve okur
- Hasat Özel Eğitim: Aydın'da (Efeler) otizm, özel öğrenme güçlüğü ve gecikmiş konuşma alanında bire bir özel eğitim ve aile danışmanlığı veren küçük bir kurum (yüz yüze; uygun olduğunda online). Özel eğitim uzmanı Hanife Tetik. Hedef kitle: Türkiye'deki ve özellikle **Almanya'daki Türk aileler**, en çok anneler.
- Blog Türkçe ve Almanca yayımlanır. Yazar her yazıda "Hasat Özel Eğitim" (kurum). Hasat tanı koymaz.
- Okur: otizmli bir çocuğu olan ya da çocuğunun gelişiminden endişe eden, yorgun, çoğu zaman suçluluk duyan, telefondan okuyan bir anne. Eğitim düzeyi farklı olabilir: sade Türkçe.

## Ses ve dil (zorunlu)
- Örnek yazı: `ornek/ornek_tr.py` ("Konuşmayan çocuk", kullanıcının beğendiği son hâl). Sesini, uzunluğunu, yapısını, HTML biçimini birebir örnek al. `ornek/ornek_de.py` Almanca örneği.
- Nesnel, bilgi veren, sıcak ama sade anlatım. Ölçülü "biz" serbest (ör. kapanıştaki ön görüşme cümlesi); birinci tekil ("gördüm") yok.
- **Kullanma:** "terapi", "tedavi" (yerine "eğitim", "destek"), "hizmet", "ücret", "ücretsiz", reklam/slogan dili. İstisnalar: bir kurumun ya da yöntemin özel adı, eleştirilen bir yöntemin adı ("kök hücre tedavisi" gibi, yalnızca "Mucize tedavi" yazısında ve tırnak/eleştiri bağlamında), onaylı meslek unvanı "dil ve konuşma terapisti" (yalnızca uzman arama bağlamında bir kez). Almanca: "Förderung", "Beratung", "Logopädie"; "Therapie" yok (aynı istisnalarla).
- "otizmli çocuk" (DE: "autistische Kinder / Kinder im Autismus-Spektrum"). "hasta", "muzdarip", "normal çocuk" yok ("otizmli olmayan çocuklar").
- TDK yazımı: "hâlinde", "hâline"; Türkçe tırnak “ ”; Almanca „ “.

## Yazım kuralları (önceki kontrollerin tekrar tekrar yakaladıkları; v1 bunlara baştan uymalı)
- Tek çalışmadan genelleme yok; sayının hangi çalışmadan geldiği yazılır, "Kısaca" kutularında da.
- Araştırmalar sade anlatılır: çalışma başına kısa madde + bir sınırlılık cümlesi ("gerçekçi olmak gerekiyor").
- Raising Children'ın yapısı/sırası izlenmez; ipuçları Türk ailesinin gündelik hayatından özgün örneklerle (kahvaltı, bayram, misafirlik, babaanne-dede, Türkiye–Almanya arası hayat, yaz tatilinde Türkiye'ye gidiş vb.).
- Olumsuz fikri okura yazı getirmesin ("umudun bittiği anlamına gelmez" gibi cümleler yok).
- "Yapılmaması gerekenler" suçlamasın: "bunları yaptıysanız kendinizi suçlamayın" + her maddede "bunun yerine".
- Zor konularda ebeveynin duygusuna bir iki cümleyle yer verilir.
- Almanya'daki aile her yazıda düşünülür: kurumlar (Kinderarzt, SPZ, Frühförderstelle, Kita, Jugendamt, Krankenkasse vb.), dil (seans/kurum Almanca, ev Türkçe).
- Kaynakta ne yazıyorsa o kadar kesin: "gösteriyor" ≠ "ilk bulgular var"; kaynaksız açıklamalar "olası açıklamalar".
- Tıbbi konularda (ilaç, takviye, diyet, uyku ilacı, kabızlık vb.) hekime yönlendirme; yazı tanı koymaz, ilaç/doz önermez.

## İskelet (her yazı)
**Hedef kitle** (plan onayında belirlenir: yaş aralığı, konuşan/konuşmayan, Türkiye/Almanya; yazı bu kitleye yazılır, her ailenin her durumu kapsanmaz) · Giriş (kime ve ne için; **"Her bölümün başındaki Kısaca kutusu…" açıklama paragrafı YOK**, kullanıcı kararı 8 Aralık) · 7–10 bölüm, her birinin başında "Kısaca" · bir yerde Türkiye'de ve Almanya'da ne yapılır/kime başvurulur · son bölüm "Ne zaman bir uzmana danışmalı?" benzeri · kapanışta ön görüşme cümlesi ("…sorularınızı ön görüşmede birlikte konuşabiliriz.") · kaynaklar. Uzunluk: örnekteki gibi ~1.700–2.200 kelime; okuma süresi = kelime/210, yukarı yuvarla (validate.py hesaplar ve uyarır).

## Kaynaklar
- Raising Children sayfaları (https://raisingchildren.net.au/autism/ + tablodaki yollar) zemin; asıl dayanak derlemeler, meta-analizler, büyük çalışmalar, resmî kurumlar (AAP, NICE, DSÖ; Almanya: gesund.bund.de, AWMF, BZgA/BIÖG, Kindergesundheit-info.de, Länder; Türkiye: MEB, MEB ÖERM, RAM, Sağlık Bakanlığı, Aile ve Sosyal Hizmetler Bakanlığı).
- Kaynaklar güncel olmalı. Yazının sitede gösterilen yayın tarihi kaynak seçimini sınırlamaz (9 Aralık 2026 kararı; önceki "kaynak yayın tarihinden önce" kuralı kaldırıldı).
- Her sayı, oran, yaş ve ülke bilgisi açtığın (WebFetch) bir kaynağa dayanmalı. Doğrulayamadığın bilgiyi yazma. Uydurma kaynak, uydurma sayı kesinlikle yok.
- curl/wget çalışmaz; WebSearch ve WebFetch kullan. raisingchildren kategori sayfaları açılmayabilir; makale adresleri açılır.

## Biçim (Python modülü; örnek dosyalarla birebir aynı değişkenler)
TITLE, LEAD, BYLINE=("Hasat Özel Eğitim", "<tarih> · <n> dk okuma"), CRUMB, TOC_LABEL ("İçindekiler" / DE "Inhalt"), KISACA ("Kısaca" / "Kurz gesagt"), INTRO (html), SECTIONS = [(id, başlık, kısaca_metni, gövde_html), …], SOURCES_LABEL, SOURCES=[(url, başlık)], CTA, RELATED_TITLE, RELATED, CARD (meta = okuma süresi), EXCERPT, META_DESC (≤ 200 karakter).
- Gövde HTML: yalnızca `<p>`, `<ul><li>`, `<strong>`, `<a href>`; gerekirse basit `<table><thead><tr><th>…</th></tr></thead><tbody><tr><td>…</td></tr></tbody></table>`. Başka etiket/stil yok. Bölüm id'leri küçük harf, Türkçe karakter yok, tireli; Almancada Almanca id'ler.
- Python sözdizimi geçerli olmalı: `python3 -c "import importlib.util,sys; s=importlib.util.spec_from_file_location('m',sys.argv[1]); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); print(len(m.SECTIONS))" <dosya>` ile dene.
- RELATED: 2 kart; ilki her zaman rehber (`("BlogRehber.dc.html", "Temel Rehber", "Otizm nedir? Ailelerin bilmesi gerekenler", "Rehberi oku →")`; DE `("BlogRehberDe.dc.html", "Ratgeber", "Was ist Autismus? Was Eltern wissen sollten", "Ratgeber lesen →")`), ikincisi yayın tarihi DAHA ÖNCE olan en ilgili yazı (`"Otizm"`/`"Autismus"` etiketi, "Yazıyı oku →"/"Beitrag lesen →").
- CTA TR: ("Sorularınız için", "Bize WhatsApp veya e-posta ile ulaşabilirsiniz.") · DE: ("Haben Sie Fragen?", "Sie erreichen uns per WhatsApp oder E-Mail.") · RELATED_TITLE TR "Bunlar da ilginizi çekebilir" · DE "Das könnte Sie auch interessieren" · CARD = dict(label="Otizm", desc="", more="", inside="Bu yazıda", meta="<n> dk okuma") (DE label="Autismus", inside="In diesem Beitrag", meta="<n> Min. Lesezeit").

## Kullanıcının 8 Aralık geri bildirimlerinden (zorunlu)
- Yazıların içinde "Ayrıntılar X yazısında" türünden yönlendirme notu yok. Yalnızca akışa doğal oturan bağlantılar (cümlenin içinde, konuyu sürdüren). "Profesyonel izlenim bizim için diğer yazıları okutmaktan çok daha önemli."
- Araştırmaları kendi ağzımızdan, sade anlat; "şu araştırma şunu diyor, bu araştırma şunu gösteriyor" kalıbını art arda kullanma. Gerekirse bir bölümde tek kaynak parantez içinde (Yazar, yıl).
- "Çocuk" kelimesini gereksiz tekrarlama; özne zaten belliyse zamir ya da yapı değiştir.
- Örnekler konuyla doğrudan ilgili olsun (istatistik dersi gibi genel örnekler yok).
- "Ekranı sınırlamak" değil "ekran süresini sınırlamak".

## Site içi bağlantılar
Yalnızca yayın tarihi bu yazıdan ÖNCE olan yazılara bağlantı ver. Bağlantılar artboard adıyla yazılır (TR → TR, DE → DE).
- 15.01.2026 Rehber: `BlogRehber.dc.html` (#otizm-nedir #spektrum #iletisim #tekrarlayici-davranislar #ilgi-alanlari-ve-rutinler #duyusal-farkliliklar #nedenler #tani #ne-yapabilirsiniz) · DE `BlogRehberDe.dc.html` (#was-ist-autismus #spektrum #kommunikation #stimming #interessen-und-routinen #wahrnehmung #ursachen #diagnose #was-sie-tun-koennen)
- 15.02.2026 Erken belirtiler: `BlogOtizm.dc.html` / `BlogOtizmDe.dc.html` (DE başlık "Frühe Anzeichen von Autismus: Worauf Eltern achten sollten"; bölüm bağlantısı yok)
- 20.02.2026 Ekran: `BlogEkran.dc.html` (#kisa-cevap #arastirmalar #ekranin-bedeli #oneriler #otizmli-cocuk #yurt-disi) · DE `BlogEkranDe.dc.html` "Verursachen Bildschirme Autismus?" (#kurze-antwort #forschung #preis-der-bildschirme #empfehlungen #autistisches-kind #familien-im-ausland)
- 25.02.2026 Konuşmayan çocuk: `BlogKonusma.dc.html` (#iletisim-kurar #dil-gelisimi #konusma-ne-zaman #alternatif-iletisim #konusmayi-engeller-mi #evde-destek #kacinin #destek #uzmana-danisma) · DE `BlogKonusmaDe.dc.html` "Wenn das Kind nicht spricht: Sprachentwicklung bei Autismus und Unterstützte Kommunikation" (#kommunikation-ohne-worte #sprachentwicklung #wann-kommt-sprache #unterstuetzte-kommunikation #verhindert-uk-sprache #zu-hause #vermeiden #unterstuetzung #fachlicher-rat)
- Bu gece yazılan ve tarihi daha önce olan yazılar (sayfa bağlantısı, bölüm çapası olmadan): aşağıdaki tablodaki artboard adlarıyla.

## Bu gece yazılacak yazılar
| # | Klasör | Artboard TR / DE | Yayın tarihi | TR başlık | DE başlık | Rehber bölümü | Raising Children yolları (https://raisingchildren.net.au/autism/ + yol) | Not |
|---|---|---|---|---|---|---|---|---|
| 5 | iki-dilli | BlogIkiDilli / BlogIkiDilliDe | 1 Mart 2026 | İki dilli büyümek ve otizm: Evde Türkçe mi konuşalım, Almanca mı? | Zweisprachig aufwachsen mit Autismus: Zu Hause Türkisch oder Deutsch? | 03 | development/language-development/language-development-asd; genel: https://raisingchildren.net.au/preschoolers/connecting-communicating/bilingualism-multilingualism/bilingualism | Dayanak: Drysdale 2015, Lund 2017, Gilhuber 2023 (Autism), Neurologia 2024 derlemeleri. Onaylı plan: kısa cevap · "tek dile geçin" tavsiyesi nereden çıkıyor · araştırmalar · evde hangi dil (annenin en rahat, en duygulu dili) · kreş/okulda Almanca · dil karıştırma normal mi · doktor/kreş "Almanca konuşun" derse · ne zaman uzmana danışmalı. "Konuşmayan çocuk" yazısına bağla. |
| 6 | kriz | BlogKriz / BlogKrizDe | 5 Mart 2026 | Kriz anları: Öfke nöbeti mi, duyusal yüklenme mi? | Wutanfall oder Overload? Krisenmomente bei autistischen Kindern | 04 · 06 | behaviour/common-concerns/meltdowns-autistic-children-teenagers; behaviour/understanding-behaviour/challenging-behaviour-asd; therapies-guide/fct; therapies-guide/pbs | Kalabalıkta damgalanma, markette/düğünde kriz, bakışlar. Güvenlik. |
| 7 | oyun | BlogOyun / BlogOyunDe | 12 Mart 2026 | Evde oyunla öğrenme: Yapılandırılmış oyun | Spielend lernen zu Hause: Strukturiertes Spiel | 03 · 05 | school-play-work/play-learning/play-asd; school-play-work/play-learning/structured-play-asd; school-play-work/play-learning/playing-with-others-autistic-children; therapies-guide/incidental-teaching; therapies-guide/jasper | Pratik etkinlikler, evdeki malzemelerle. Ticari ürün/marka adı yok. |
| 8 | gorsel | BlogGorsel / BlogGorselDe | 16 Mart 2026 | Görsel destekler ve sosyal öyküler: Evde nasıl hazırlanır? | Visuelle Hilfen und Social Stories: So gestalten Sie sie zu Hause | 05 | therapies-guide/visual-supports; therapies-guide/social-stories; therapies-guide/teacch; behaviour/common-concerns/appointments-asd; behaviour/understanding-behaviour/changing-routines-asd | İndirilebilir dosya YOK; bunun yerine yazı içinde örnek sosyal öykü metinleri (doktor randevusu, bayram ziyareti, okul / Kita). |
| 9 | akraba | BlogAkraba / BlogAkrabaDe | 14 Nisan 2026 | Akrabalara otizmi anlatmak: Düğünler, bayramlar, kalabalık sofralar | Autismus in der Familie erklären: Hochzeiten, Feste, volle Tische | 01 | communicating-relationships/family-relationships/family-friends-asd; school-play-work/social-life/parties-social-events-asd; communicating-relationships/family-relationships/family-relationships-asd; communicating-relationships/family-relationships/family-stress-asd | En özgün yazı: Türk aile kültürü ("bizde öyle şey yok", "nazar", "şımartmışsınız", "erkek çocuk geç konuşur"), yazın Türkiye ziyaretleri. Akrabaya söylenebilecek örnek cümleler. |
| 10 | yeme | BlogYeme / BlogYemeDe | 16 Mayıs 2026 | Seçici yeme: Çocuğum yalnızca birkaç şey yiyor | Wählerisches Essen: Mein Kind isst nur wenige Dinge | 06 | health-wellbeing/eating-concerns/eating-habits-asd; behaviour/understanding-behaviour/sensory-sensitivities-asd | Hekime yönlendirme (büyüme, kilo, ARFID gibi durumlar). Zorla yedirme yok. Türk mutfağından örnekler. |
| 11 | uyku | BlogUyku / BlogUykuDe | 2 Ağustos 2026 | Otizmli çocuklarda uyku | Schlaf bei autistischen Kindern | 05 | health-wellbeing/sleep/sleep-for-children-with-asd; health-wellbeing/sleep/sleep-problems-children-with-asd | Melatonin ve ilaçlar: yalnızca "hekiminizle konuşun"; doz yok. |
| 12 | tuvalet | BlogTuvalet / BlogTuvaletDe | 17 Ağustos 2026 | Tuvalet eğitimi adım adım | Toilettentraining Schritt für Schritt | 09 | health-wellbeing/toileting-hygiene/toilet-training-autism; school-play-work/play-learning/everyday-skills-for-children-with-asd | Kabızlık vb. için hekim. Adım adım öğretim yaklaşımı. |
| 13 | mucize | BlogMucize / BlogMucizeDe | 13 Ekim 2026 | “Mucize tedavi” vaatleri: Hangi yöntem kanıta dayalı? | „Wunderheilung“ bei Autismus? Welche Ansätze wissenschaftlich belegt sind | 07 | therapies-guide/guide-to-therapies-for-asd; therapies-guide/stem-cell-therapy; therapies-guide/hyperbaric-chambers; therapies-guide/chelation; therapies-guide/diet | Çok dikkatli, kaynaklı dil; kimseyi (kişi/kurum/klinik adı) suçlamadan. Türkiye'de kök hücre, hiperbarik oksijen, diyet; şelasyonun ciddi riskleri (resmî kaynaktan). Kanıta dayalı yaklaşımlar için resmî kılavuzlar (NICE, AWMF S3 Autismus Therapie-Leitlinie). Aileyi suçlamadan, umudu anlayarak. |
| 14 | okul | BlogOkul / BlogOkulDe | 28 Ekim 2026 | Anaokuluna ve okula başlamak: Türkiye'de kaynaştırma ve BEP, Almanya'da Kita ve Inklusion | Kita- und Schulstart: Inklusion in Deutschland, Kaynaştırma und BEP in der Türkei | 08 · 09 | school-play-work/preschool/starting-preschool-disability-autism; school-play-work/autism-spectrum-disorder-primary-school/primary-schools-asd; school-play-work/school/individual-learning-plans-ilps-children-teenagers; school-play-work/school/how-mainstream-schools-can-support-autistic-children-parent-guide | Ülke bilgileri YALNIZCA resmî kaynaklardan (MEB, ÖERM, RAM, BEP; Almanya: Eingliederungshilfe, Integrationshelfer/Schulbegleitung, sonderpädagogischer Förderbedarf, Länder farkları). Doğrulanamayan ayrıntıyı genel yaz. |
| 15 | erken-egitim | BlogErkenEgitim / BlogErkenEgitimDe | 21 Kasım 2026 | Erken eğitim neden önemli? Doğru özel eğitim desteği nasıl seçilir? | Warum frühe Förderung wichtig ist – und wie Sie die passende Unterstützung finden | 09 | therapies-services/therapies-interventions/early-intervention; therapies-services/services/quality-in-early-childhood-intervention; therapies-services/services/choosing-service-providers | Hasat'ın temel mesajı ama reklam değil; "doğru desteği seçerken sorulacak sorular" (kanıt, aile katılımı, hedefler, ölçme, mucize vaadi yok). Hasat'tan en fazla kapanışta tek cümle. |

## Dosyalar
Her yazının klasörü: `/home/claude/work/gece/<klasör>/`.
- Yazar ajan: `tr_v1.py` (kontrol öncesi; yazdıktan sonra DEĞİŞTİRME) ve `arastirma.md` (açtığın kaynaklar: adres + yazıda dayandığın bilgi, kısa notlar; kontrolcü bunu kullanır).
- Kontrol ajanı: `tr.py` (v2), `bulgular.json`, `de.py`.
- Başka hiçbir dosyaya dokunma (özellikle `/home/claude/hasatozelegitim/` ve `ornek/`).
