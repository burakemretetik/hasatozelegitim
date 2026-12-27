"""Convert the Design canvas .dc.html artboards into a static site for GitHub Pages.

Usage: python3 build_site.py <project_dir> <out_dir>
"""
import html
import json
import os
import re
import sys

SRC, OUT = sys.argv[1], sys.argv[2]
ACCENT = "#E8A33D"

# ---------------------------------------------------------------- domain / SEO
# The custom domain is prepared but not active yet. When the DNS records are in place
# (see README), set CUSTOM_DOMAIN = "hasatozelegitim.com" and rebuild: canonical URLs,
# hreflang links, sitemap and share images then use the domain and a CNAME file is written.
CUSTOM_DOMAIN = "hasatozelegitim.com"
DEFAULT_URL = "https://burakemretetik.github.io/hasatozelegitim/"
SITE_URL = f"https://{CUSTOM_DOMAIN}/" if CUSTOM_DOMAIN else DEFAULT_URL
LASTMOD = "2026-12-06"
SITE_NAME = "Hasat Özel Eğitim"

# Turkish page -> German counterpart (for hreflang and the sitemap)
PAIRS = {
    "Main.dc.html": "Deutsch.dc.html",
    "Blog.dc.html": "BlogDe.dc.html",
    "BlogOtizm.dc.html": "BlogOtizmDe.dc.html",
    "BlogRehber.dc.html": "BlogRehberDe.dc.html",
    "BlogEkran.dc.html": "BlogEkranDe.dc.html",
    "BlogKonusma.dc.html": "BlogKonusmaDe.dc.html",
    "BlogErkenEgitim.dc.html": "BlogErkenEgitimDe.dc.html",
    "BlogBeslenme.dc.html": "BlogBeslenmeDe.dc.html",
    "BlogOkul.dc.html": "BlogOkulDe.dc.html",
    "BlogMucize.dc.html": "BlogMucizeDe.dc.html",
    "BlogTuvalet.dc.html": "BlogTuvaletDe.dc.html",
    "BlogUyku.dc.html": "BlogUykuDe.dc.html",
    "BlogYeme.dc.html": "BlogYemeDe.dc.html",
    "BlogAkraba.dc.html": "BlogAkrabaDe.dc.html",
    "BlogGorsel.dc.html": "BlogGorselDe.dc.html",
    "BlogOyun.dc.html": "BlogOyunDe.dc.html",
    "BlogKriz.dc.html": "BlogKrizDe.dc.html",
    "BlogIkiDilli.dc.html": "BlogIkiDilliDe.dc.html",
    "HanifeTetik.dc.html": "HanifeTetikDe.dc.html",
    "Kunye.dc.html": "Impressum.dc.html",
    "Gizlilik.dc.html": "Datenschutz.dc.html",
}
COUNTERPART = {**PAIRS, **{v: k for k, v in PAIRS.items()}}
# blog articles and their publication dates
ARTICLE_DATES = {
    "BlogRehber.dc.html": "2026-01-15", "BlogRehberDe.dc.html": "2026-01-15",
    "BlogOtizm.dc.html": "2026-02-15", "BlogOtizmDe.dc.html": "2026-02-15",
    "BlogEkran.dc.html": "2026-02-20", "BlogEkranDe.dc.html": "2026-02-20",
    "BlogKonusma.dc.html": "2026-02-25", "BlogKonusmaDe.dc.html": "2026-02-25",
    "BlogErkenEgitim.dc.html": "2026-11-21", "BlogErkenEgitimDe.dc.html": "2026-11-21",
    "BlogBeslenme.dc.html": "2026-12-12", "BlogBeslenmeDe.dc.html": "2026-12-12",
    "BlogOkul.dc.html": "2026-10-28", "BlogOkulDe.dc.html": "2026-10-28",
    "BlogMucize.dc.html": "2026-10-13", "BlogMucizeDe.dc.html": "2026-10-13",
    "BlogTuvalet.dc.html": "2026-08-17", "BlogTuvaletDe.dc.html": "2026-08-17",
    "BlogUyku.dc.html": "2026-08-02", "BlogUykuDe.dc.html": "2026-08-02",
    "BlogYeme.dc.html": "2026-05-16", "BlogYemeDe.dc.html": "2026-05-16",
    "BlogAkraba.dc.html": "2026-04-14", "BlogAkrabaDe.dc.html": "2026-04-14",
    "BlogGorsel.dc.html": "2026-03-16", "BlogGorselDe.dc.html": "2026-03-16",
    "BlogOyun.dc.html": "2026-03-12", "BlogOyunDe.dc.html": "2026-03-12",
    "BlogKriz.dc.html": "2026-03-05", "BlogKrizDe.dc.html": "2026-03-05",
    "BlogIkiDilli.dc.html": "2026-03-01", "BlogIkiDilliDe.dc.html": "2026-03-01",
}
# articles written in the organisation's voice ("biz"), not by a named author
# every article is published under the organisation's name (user decision, 6 Dec 2026)
ORG_AUTHORED = {"BlogBeslenme.dc.html", "BlogBeslenmeDe.dc.html", "BlogErkenEgitim.dc.html", "BlogErkenEgitimDe.dc.html", "BlogOkul.dc.html", "BlogOkulDe.dc.html", "BlogMucize.dc.html", "BlogMucizeDe.dc.html", "BlogTuvalet.dc.html", "BlogTuvaletDe.dc.html", "BlogUyku.dc.html", "BlogUykuDe.dc.html", "BlogYeme.dc.html", "BlogYemeDe.dc.html", "BlogAkraba.dc.html", "BlogAkrabaDe.dc.html", "BlogGorsel.dc.html", "BlogGorselDe.dc.html", "BlogOyun.dc.html", "BlogOyunDe.dc.html", "BlogKriz.dc.html", "BlogKrizDe.dc.html", "BlogIkiDilli.dc.html", "BlogIkiDilliDe.dc.html", "BlogRehber.dc.html", "BlogRehberDe.dc.html", "BlogEkran.dc.html", "BlogEkranDe.dc.html", "BlogOtizm.dc.html", "BlogOtizmDe.dc.html", "BlogKonusma.dc.html", "BlogKonusmaDe.dc.html"}
HOME_PAGES = {"Main.dc.html", "Deutsch.dc.html"}

# source artboard -> output path, language, description
PAGES = {
    "Main.dc.html": ("index.html", "tr",
        "Aydın'da (Efeler) otizm, özel öğrenme güçlüğü ve gecikmiş konuşma alanında bire bir özel eğitim ve aile danışmanlığı; uygun olduğunda online. Özel eğitim uzmanı Hanife Tetik ile."),
    "Deutsch.dc.html": ("de/index.html", "de",
        "Sonderpädagogische Einzelförderung und Elternberatung in Aydın (Türkei) bei Autismus, Lernstörungen und verzögerter Sprachentwicklung – vor Ort, bei Eignung auch online. Mit der Sonderpädagogin Hanife Tetik."),
    "Blog.dc.html": ("blog/index.html", "tr",
        "Otizm ve çocuk gelişimi üzerine, araştırmalara dayanan ve sade bir dille anlatılan, ailelere yol gösteren yazılar."),
    "BlogDe.dc.html": ("de/blog/index.html", "de",
        "Beiträge zu Autismus und kindlicher Entwicklung – fundiert und in einfacher Sprache für Eltern erklärt."),
    "BlogOtizm.dc.html": ("blog/otizmde-erken-belirtiler.html", "tr",
        "Otizmde erken belirtiler: yaşa göre gelişim tablosu, sosyal iletişim işaretleri, beceri kaybı, kızlarda gözden kaçan işaretler, Türkiye ve Almanya'da tarama ve atılacak adımlar."),
    "BlogOtizmDe.dc.html": ("de/blog/fruehe-anzeichen-autismus.html", "de",
        "Frühe Anzeichen von Autismus: Entwicklung nach Alter, soziale Kommunikation, Verlust von Fähigkeiten, Anzeichen bei Mädchen, U-Untersuchungen und erste Schritte in Deutschland und der Türkei."),
    "HanifeTetik.dc.html": ("ekip/hanife-tetik/index.html", "tr",
        "Hanife Tetik, Ankara Üniversitesi Özel Eğitim Bölümü mezunu özel eğitim uzmanı: eğitim, mesleki deneyim ve aldığı eğitimler."),
    "BlogRehber.dc.html": ("blog/otizm-nedir.html", "tr",
        "Otizm nedir? Spektrum, iletişim, tekrarlayıcı davranışlar, duyusal farklılıklar, otizmin nedenleri ve tanı süreci: ailelerin bilmesi gereken temel bilgiler tek sayfada."),
    "BlogRehberDe.dc.html": ("de/blog/was-ist-autismus.html", "de",
        "Was ist Autismus? Spektrum, Kommunikation, wiederholende Verhaltensweisen, Wahrnehmung, Ursachen und Diagnose: die wichtigsten Grundlagen für Eltern auf einer Seite."),
    "BlogEkran.dc.html": ("blog/ekran-ve-otizm.html", "tr",
        "Ekran otizme neden olur mu? Araştırmaların gerçekte ne bulduğu, “sanal otizm” kavramı, yaşa göre önerilen ekran süreleri ve otizmli çocuklar için evde uygulanabilir öneriler."),
    "BlogEkranDe.dc.html": ("de/blog/bildschirme-und-autismus.html", "de",
        "Verursachen Bildschirme Autismus? Was Studien tatsächlich zeigen, was „virtueller Autismus“ bedeutet, empfohlene Bildschirmzeiten nach Alter und praktische Tipps für autistische Kinder."),
    "BlogKonusma.dc.html": ("blog/konusmayan-cocuk.html", "tr",
        "Konuşmayan otizmli çocuk: Otizmde dil gelişimi, konuşmanın ne zaman geldiğine dair araştırmalar, resim kartları ve diğer alternatif iletişim yolları, evde uygulanabilir öneriler."),
    "BlogKonusmaDe.dc.html": ("de/blog/kind-spricht-nicht.html", "de",
        "Wenn das Kind nicht spricht: Sprachentwicklung bei Autismus, was Studien über das Sprechenlernen zeigen, Bildkarten und andere Formen der Unterstützten Kommunikation, Tipps für zu Hause."),
    "BlogIkiDilli.dc.html": ("blog/iki-dilli-buyumek-ve-otizm.html", "tr",
        "Otizm ve iki dillilik: Araştırmalar iki dilin otizmli çocuğa zarar verdiğini göstermiyor. Evde Türkçe mi Almanca mı, dil karıştırma, Kita ve uzmanlarla iş birliği."),
    "BlogIkiDilliDe.dc.html": ("de/blog/zweisprachig-aufwachsen-autismus.html", "de",
        "Autismus und Zweisprachigkeit: Studien zeigen keinen Schaden durch zwei Sprachen. Türkisch oder Deutsch zu Hause, Sprachen mischen, Zusammenarbeit mit Kita und Fachleuten."),
    "BlogKriz.dc.html": ("blog/kriz-anlari.html", "tr",
        "Otizmli çocuklarda kriz anları: öfke nöbeti ile duyusal yüklenmenin farkı, kriz anında güvenlik, kalabalıkta bakışlar, krizleri azaltmanın yolları ve kimden destek alınır."),
    "BlogKrizDe.dc.html": ("de/blog/wutanfall-oder-overload.html", "de",
        "Krisen bei autistischen Kindern: Wutanfall und Überlastung unterscheiden, Sicherheit in der Krise, Blicke in der Öffentlichkeit, Krisen verringern und wer weiterhilft."),
    "BlogOyun.dc.html": ("blog/evde-oyunla-ogrenme.html", "tr",
        "Otizmli çocuklarda oyunla öğrenme: Yapılandırılmış oyun nedir, araştırmalar ne söylüyor, evdeki malzemelerle kurulabilecek oyunlar ve kardeşlerle birlikte oynamak."),
    "BlogOyunDe.dc.html": ("de/blog/spielend-lernen-zu-hause.html", "de",
        "Lernen im Spiel bei autistischen Kindern: Was strukturiertes Spiel ist, was die Forschung sagt, Spielideen mit Dingen aus dem Haushalt und gemeinsames Spielen mit Geschwistern."),
    "BlogGorsel.dc.html": ("blog/gorsel-destekler-ve-sosyal-oykuler.html", "tr",
        "Otizmli çocuklar için görsel destekler ve sosyal öyküler: araştırmalar ne söylüyor, evde görsel program nasıl hazırlanır; doktor, bayram ve Kita için örnek öyküler."),
    "BlogGorselDe.dc.html": ("de/blog/visuelle-hilfen-social-stories.html", "de",
        "Visuelle Hilfen und Social Stories für autistische Kinder: was die Forschung sagt, wie Sie zu Hause einen Tagesplan gestalten, Beispielgeschichten für Arzt, Bayram und Kita."),
    "BlogAkraba.dc.html": ("blog/akrabalara-otizmi-anlatmak.html", "tr",
        "Akrabalara otizmi anlatmak: sık duyulan sözlere örnek cevaplar, büyükanne ve büyükbabalar, düğün, bayram ve Türkiye ziyaretlerine hazırlık, Türkiye ve Almanya'da destek."),
    "BlogAkrabaDe.dc.html": ("de/blog/autismus-in-der-familie-erklaeren.html", "de",
        "Autismus in der Familie erklären: Antworten auf häufige Sätze, Großeltern, Vorbereitung auf Hochzeiten, Feste und Türkeibesuche, Unterstützung in Deutschland und der Türkei."),
    "BlogYeme.dc.html": ("blog/secici-yeme.html", "tr",
        "Otizmli çocuklarda seçici yeme: nedenleri, araştırmalar, hekime danışılması gereken durumlar ve Türk mutfağından örneklerle evde baskısız uygulanabilecek öneriler."),
    "BlogYemeDe.dc.html": ("de/blog/waehlerisches-essen.html", "de",
        "Wählerisches Essen bei autistischen Kindern: Gründe, Studien, wann ärztlicher Rat nötig ist und Tipps für entspannte Mahlzeiten ohne Druck – mit Beispielen aus der türkischen Küche."),
    "BlogUyku.dc.html": ("blog/otizmde-uyku.html", "tr",
        "Otizmli çocuklarda uyku: Uyku sorunlarının nedenleri, araştırmalar, yatma rutini, uyku ortamı, bayram ve tatilde düzen, melatonin hakkında bilinenler ve hekime ne zaman danışılmalı."),
    "BlogUykuDe.dc.html": ("de/blog/schlaf-autistische-kinder.html", "de",
        "Schlaf bei autistischen Kindern: Ursachen von Schlafproblemen, Forschung, Zubettgeh-Routine, Schlafumgebung, Feiertage und Urlaub, was über Melatonin bekannt ist und wann ärztlicher Rat nötig ist."),
    "BlogTuvalet.dc.html": ("blog/tuvalet-egitimi.html", "tr",
        "Otizmli çocuklarda tuvalet eğitimi: hazır olma işaretleri, beceriyi adım adım öğretmek, duyusal zorluklar, kabızlık, Türkiye ve Almanya'da destek."),
    "BlogTuvaletDe.dc.html": ("de/blog/toilettentraining.html", "de",
        "Toilettentraining bei autistischen Kindern: Zeichen der Bereitschaft, Schritt für Schritt üben, Wahrnehmungsbesonderheiten, Verstopfung, Unterstützung in Deutschland und der Türkei."),
    "BlogMucize.dc.html": ("blog/mucize-tedavi-vaatleri.html", "tr",
        "Otizmde “mucize” vaatleri: kök hücre, hiperbarik oksijen, glutensiz-kazeinsiz diyet ve şelasyon hakkında araştırmalar ve kılavuzlar ne diyor, bir yöntem nasıl değerlendirilir?"),
    "BlogMucizeDe.dc.html": ("de/blog/wunderheilung-autismus.html", "de",
        "„Wunderheilung“ bei Autismus? Was Studien und Leitlinien zu Stammzellen, hyperbarem Sauerstoff, glutenfreier Diät und Chelation sagen und wie Sie ein Verfahren prüfen können."),
    "BlogOkul.dc.html": ("blog/anaokulu-ve-okul.html", "tr",
        "Otizmli çocuk okula başlarken: Türkiye'de RAM, kaynaştırma, BEP ve destek eğitim odası; Almanya'da Kita, Eingliederungshilfe, Schulbegleitung ve ilk güne hazırlık."),
    "BlogOkulDe.dc.html": ("de/blog/kita-und-schulstart.html", "de",
        "Kita- und Schulstart mit Autismus: Inklusion, Eingliederungshilfe, Schulbegleitung und Nachteilsausgleich in Deutschland; RAM, Kaynaştırma und BEP in der Türkei; Tipps für den ersten Tag."),
    "BlogErkenEgitim.dc.html": ("blog/erken-egitim.html", "tr",
        "Otizmde erken eğitim: neden erken başlamalı, araştırmalar ne söylüyor, kaç saat gerekir, ailenin rolü ve doğru desteği seçerken sorulacak sorular. Türkiye ve Almanya için yol haritası."),
    "BlogErkenEgitimDe.dc.html": ("de/blog/fruehe-foerderung.html", "de",
        "Frühe Förderung bei Autismus: warum früh beginnen, was die Forschung sagt, wie viele Stunden nötig sind, die Rolle der Familie und Fragen für die Auswahl. Wegweiser für Deutschland und die Türkei."),
    "BlogBeslenme.dc.html": ("blog/otizm-ve-beslenme.html", "tr",
        "Otizm ve beslenme: bağırsak-beyin bağlantısı, otizmde mide-bağırsak sorunları, sorun çıkarabilecek ve destekleyici besinler, glütensiz-kazeinsiz diyet, probiyotikler ve takviyeler hakkında bilinenler."),
    "BlogBeslenmeDe.dc.html": ("de/blog/autismus-und-ernaehrung.html", "de",
        "Autismus und Ernährung: Darm-Hirn-Achse, Magen-Darm-Beschwerden, Lebensmittel, die Probleme machen oder unterstützen können, glutenfreie Diät, Probiotika und Nahrungsergänzungsmittel."),
    "Kunye.dc.html": ("kunye/index.html", "tr", "Hasat Özel Eğitim künye bilgileri."),
    "Gizlilik.dc.html": ("gizlilik/index.html", "tr", "Hasat Özel Eğitim gizlilik ve kişisel verilerin korunması metni (KVKK ve GDPR)."),
    "HanifeTetikDe.dc.html": ("de/team/hanife-tetik/index.html", "de",
        "Hanife Tetik, Sonderpädagogin (Universität Ankara): Ausbildung, Berufserfahrung und Fortbildungen."),
    "Impressum.dc.html": ("de/impressum/index.html", "de", "Impressum von Hasat Özel Eğitim."),
    "Datenschutz.dc.html": ("de/datenschutz/index.html", "de", "Datenschutzerklärung von Hasat Özel Eğitim (DSGVO und KVKK)."),
}

# Only these articles exist. Cards for other titles are left out of the home page and
# the "related" block; on the blog page they are listed under "posts in preparation".
REAL_TITLES = {
    "Otizm ve beslenme: Bağırsak, besinler ve çocuğunuzun iyi hissetmesi",
    "Autismus und Ernährung: Darm, Lebensmittel und das Wohlbefinden Ihres Kindes",
    "Erken eğitim neden önemli? Doğru özel eğitim desteği nasıl seçilir?",
    "Warum frühe Förderung wichtig ist – und wie Sie die passende Unterstützung finden",
    "Anaokuluna ve okula başlamak: Türkiye'de kaynaştırma ve BEP, Almanya'da Kita ve Inklusion",
    "Kita- und Schulstart: Inklusion in Deutschland, Kaynaştırma und BEP in der Türkei",
    "“Mucize tedavi” vaatleri: Hangi yöntem kanıta dayalı?",
    "„Wunderheilung“ bei Autismus? Welche Ansätze wissenschaftlich belegt sind",
    "Tuvalet eğitimi adım adım",
    "Toilettentraining Schritt für Schritt",
    "Otizmli çocuklarda uyku",
    "Schlaf bei autistischen Kindern",
    "Seçici yeme: Çocuğum yalnızca birkaç şey yiyor",
    "Wählerisches Essen: Mein Kind isst nur wenige Dinge",
    "Akrabalara otizmi anlatmak: Düğünler, bayramlar, kalabalık sofralar",
    "Autismus in der Familie erklären: Hochzeiten, Feste, volle Tische",
    "Görsel destekler ve sosyal öyküler: Evde nasıl hazırlanır?",
    "Visuelle Hilfen und Social Stories: So gestalten Sie sie zu Hause",
    "Evde oyunla öğrenme: Yapılandırılmış oyun",
    "Spielend lernen zu Hause: Strukturiertes Spiel",
    "Kriz anları: Öfke nöbeti mi, duyusal yüklenme mi?",
    "Wutanfall oder Overload? Krisenmomente bei autistischen Kindern",
    "İki dilli büyümek ve otizm: Evde Türkçe mi konuşalım, Almanca mı?",
    "Zweisprachig aufwachsen mit Autismus: Zu Hause Türkisch oder Deutsch?",
    "Otizmde erken belirtiler: Ailelerin dikkat etmesi gerekenler",
    "Frühe Anzeichen von Autismus: Worauf Eltern achten sollten",
    "Otizm nedir? Ailelerin bilmesi gerekenler",
    "Was ist Autismus? Was Eltern wissen sollten",
    "Ekran otizme neden olur mu?",
    "Verursachen Bildschirme Autismus?",
    "Konuşmayan çocuk: Otizmde dil gelişimi ve alternatif iletişim",
    "Wenn das Kind nicht spricht: Sprachentwicklung bei Autismus und Unterstützte Kommunikation",
}
# artboard of each published article, used for links on the blog list page
POST_PAGE = {
    "Otizm nedir? Ailelerin bilmesi gerekenler": "BlogRehber.dc.html",
    "Was ist Autismus? Was Eltern wissen sollten": "BlogRehberDe.dc.html",
    "Otizm ve beslenme: Bağırsak, besinler ve çocuğunuzun iyi hissetmesi": "BlogBeslenme.dc.html",
    "Autismus und Ernährung: Darm, Lebensmittel und das Wohlbefinden Ihres Kindes": "BlogBeslenmeDe.dc.html",
    "Erken eğitim neden önemli? Doğru özel eğitim desteği nasıl seçilir?": "BlogErkenEgitim.dc.html",
    "Warum frühe Förderung wichtig ist – und wie Sie die passende Unterstützung finden": "BlogErkenEgitimDe.dc.html",
    "Anaokuluna ve okula başlamak: Türkiye'de kaynaştırma ve BEP, Almanya'da Kita ve Inklusion": "BlogOkul.dc.html",
    "Kita- und Schulstart: Inklusion in Deutschland, Kaynaştırma und BEP in der Türkei": "BlogOkulDe.dc.html",
    "“Mucize tedavi” vaatleri: Hangi yöntem kanıta dayalı?": "BlogMucize.dc.html",
    "„Wunderheilung“ bei Autismus? Welche Ansätze wissenschaftlich belegt sind": "BlogMucizeDe.dc.html",
    "Tuvalet eğitimi adım adım": "BlogTuvalet.dc.html",
    "Toilettentraining Schritt für Schritt": "BlogTuvaletDe.dc.html",
    "Otizmli çocuklarda uyku": "BlogUyku.dc.html",
    "Schlaf bei autistischen Kindern": "BlogUykuDe.dc.html",
    "Seçici yeme: Çocuğum yalnızca birkaç şey yiyor": "BlogYeme.dc.html",
    "Wählerisches Essen: Mein Kind isst nur wenige Dinge": "BlogYemeDe.dc.html",
    "Akrabalara otizmi anlatmak: Düğünler, bayramlar, kalabalık sofralar": "BlogAkraba.dc.html",
    "Autismus in der Familie erklären: Hochzeiten, Feste, volle Tische": "BlogAkrabaDe.dc.html",
    "Görsel destekler ve sosyal öyküler: Evde nasıl hazırlanır?": "BlogGorsel.dc.html",
    "Visuelle Hilfen und Social Stories: So gestalten Sie sie zu Hause": "BlogGorselDe.dc.html",
    "Evde oyunla öğrenme: Yapılandırılmış oyun": "BlogOyun.dc.html",
    "Spielend lernen zu Hause: Strukturiertes Spiel": "BlogOyunDe.dc.html",
    "Kriz anları: Öfke nöbeti mi, duyusal yüklenme mi?": "BlogKriz.dc.html",
    "Wutanfall oder Overload? Krisenmomente bei autistischen Kindern": "BlogKrizDe.dc.html",
    "İki dilli büyümek ve otizm: Evde Türkçe mi konuşalım, Almanca mı?": "BlogIkiDilli.dc.html",
    "Zweisprachig aufwachsen mit Autismus: Zu Hause Türkisch oder Deutsch?": "BlogIkiDilliDe.dc.html",
    "Konuşmayan çocuk: Otizmde dil gelişimi ve alternatif iletişim": "BlogKonusma.dc.html",
    "Wenn das Kind nicht spricht: Sprachentwicklung bei Autismus und Unterstützte Kommunikation": "BlogKonusmaDe.dc.html",
    "Ekran otizme neden olur mu?": "BlogEkran.dc.html",
    "Verursachen Bildschirme Autismus?": "BlogEkranDe.dc.html",
    "Otizmde erken belirtiler: Ailelerin dikkat etmesi gerekenler": "BlogOtizm.dc.html",
    "Frühe Anzeichen von Autismus: Worauf Eltern achten sollten": "BlogOtizmDe.dc.html",
}

# fonts are served from this site (no request to Google's servers)
FONT_LINK_RE = re.compile(r'<link rel="stylesheet" href="https://fonts\.googleapis\.com/[^"]*">')
def font_css(prefix):
    return ("<style>"
            f"@font-face{{font-family:'Bricolage Grotesque';src:url('{prefix}assets/fonts/bricolage-grotesque.woff2') format('woff2');font-weight:500 700;font-style:normal;font-display:swap}}"
            f"@font-face{{font-family:'Inter';src:url('{prefix}assets/fonts/inter.woff2') format('woff2');font-weight:400 600;font-style:normal;font-display:swap}}"
            "</style>")
UPCOMING = {
    "tr": ("Hazırlanan yazılar", "Bu yazılar hazırlanıyor; yakında burada yayımlanacak."),
    "de": ("Beiträge in Vorbereitung", "Diese Beiträge werden gerade vorbereitet und erscheinen in Kürze hier."),
}
CARD_RE = re.compile(r'<a ((?:data-cat="[^"]*" )?)href="[^"]+" (style="display: flex; flex-direction: column;[^"]*")>(.*?)</a>\n?', re.S)

MENU_SCRIPT = """<script>
document.querySelectorAll('.mob-menu a').forEach(function (a) {
  a.addEventListener('click', function () { a.closest('details').removeAttribute('open'); });
});
(function () {
  // contact door: stays closed until the band scrolls into view, then opens once and stays open
  var s = document.querySelector('svg.door-band');
  if (!s || !s.pauseAnimations) return;
  s.pauseAnimations();
  if (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) { s.setCurrentTime(10); return; }
  s.setCurrentTime(0);
  if (!('IntersectionObserver' in window)) { s.unpauseAnimations(); return; }
  var io = new IntersectionObserver(function (e) {
    if (e[0].isIntersecting) { s.setCurrentTime(0); s.unpauseAnimations(); io.disconnect(); }
  }, { threshold: 0.35 });
  io.observe(s);
})();
</script>"""

# Category filter buttons are hidden until a category system is settled (user decision,
# 6 Dec 2026). Set to True to show them again; cards keep their category labels.
SHOW_FILTERS = True  # five categories approved by the user (8 Dec 2026)

POSTS = {
    "tr": {
        "all": "Tümü",
        "cats": ["Otizmi anlamak", "İletişim ve dil", "Günlük yaşam", "Aile hayatı", "Eğitim ve okul"],
        "group": "Kategoriye göre filtrele",
        "suffix": ("yazı", "yazı"),
        "posts": [
            ("Eğitim ve okul", "Erken eğitim neden önemli? Doğru özel eğitim desteği nasıl seçilir?", "Erken başlamak neden önemli, araştırmalar ne söylüyor ve çocuğunuz için bir eğitim desteği seçerken hangi soruları sormalısınız?"),
            ("Eğitim ve okul", "Anaokuluna ve okula başlamak: Türkiye'de kaynaştırma ve BEP, Almanya'da Kita ve Inklusion", "Otizmli çocuğunuz anaokuluna, Kita'ya ya da okula mı başlıyor? Türkiye'de ve Almanya'da hangi haklar var, kime başvurulur ve çocuğunuzu ilk güne nasıl hazırlayabilirsiniz?"),
            ("Otizmi anlamak", "“Mucize tedavi” vaatleri: Hangi yöntem kanıta dayalı?", "Kök hücre, oksijen kabini, özel diyetler, “arındırma” ürünleri: Araştırmalar ve resmî sağlık kurumları bu yöntemler hakkında ne söylüyor, kanıta dayalı destek neye benzer?"),
            ("Günlük yaşam", "Tuvalet eğitimi adım adım", "Otizmli çocuklarda tuvalet eğitimi neden daha uzun sürebilir, çocuğunuzun hazır olduğunu nasıl anlarsınız ve bu beceriyi küçük adımlarla nasıl öğretebilirsiniz?"),
            ("Günlük yaşam", "Otizmli çocuklarda uyku", "Otizmli çocuklarda uyku sorunları neden sık görülür, evde neler yapabilirsiniz ve ne zaman bir hekime danışmalısınız?"),
            ("Günlük yaşam", "Seçici yeme: Çocuğum yalnızca birkaç şey yiyor", "Otizmli çocuklarda seçici yeme neden sık görülür, ne zaman bir hekime danışmak gerekir ve sofrada baskı kurmadan neler yapabilirsiniz?"),
            ("Aile hayatı", "Akrabalara otizmi anlatmak: Düğünler, bayramlar, kalabalık sofralar", "“Bizde öyle şey yok”, “Şımartmışsınız”… Akrabalara otizmi nasıl anlatabilirsiniz, düğünlere, bayramlara ve yaz tatilindeki Türkiye ziyaretlerine nasıl hazırlanabilirsiniz?"),
            ("İletişim ve dil", "Görsel destekler ve sosyal öyküler: Evde nasıl hazırlanır?", "Resimli günlük programlar, adım adım çizelgeler ve sosyal öyküler otizmli çocuğun gününü daha öngörülebilir kılabilir. Evde nasıl hazırlanır, araştırmalar ne söylüyor?"),
            ("Günlük yaşam", "Evde oyunla öğrenme: Yapılandırılmış oyun", "Otizmli çocuklar oyunla nasıl öğrenir, yapılandırılmış oyun nedir ve evdeki sıradan malzemelerle neler yapabilirsiniz?"),
            ("Aile hayatı", "Kriz anları: Öfke nöbeti mi, duyusal yüklenme mi?", "Otizmli çocuğunuz markette, düğünde ya da evde birden kontrolünü kaybettiğinde neler oluyor, o anda ne yapabilirsiniz ve krizler nasıl azaltılabilir?"),
            ("İletişim ve dil", "İki dilli büyümek ve otizm: Evde Türkçe mi konuşalım, Almanca mı?", "İki dil otizmli çocuğun kafasını karıştırır mı? Araştırmalar ne söylüyor, evde hangi dili konuşmalı ve biri “Evde Almanca konuşun” derse ne yapabilirsiniz?"),
            ("İletişim ve dil", "Konuşmayan çocuk: Otizmde dil gelişimi ve alternatif iletişim", "Konuşmayan ya da çok az konuşan otizmli çocuklar nasıl iletişim kurar, konuşma ne zaman gelir ve evde neler yapabilirsiniz?"),
            ("Otizmi anlamak", "Ekran otizme neden olur mu?", "Araştırmalar ne söylüyor, “sanal otizm” ne demek ve evde ekranla ilgili neler yapabilirsiniz?"),
            ("Otizmi anlamak", "Otizmde erken belirtiler: Ailelerin dikkat etmesi gerekenler", "Otizmin ilk işaretleri neler, yaşa göre nelere bakmalı ve endişelendiğinizde Türkiye'de ve Almanya'da hangi adımları atabilirsiniz?"),
            ("Otizmi anlamak", "Otizm nedir? Ailelerin bilmesi gerekenler", "Otizmin ne olduğu, spektrum, iletişim, tekrarlayıcı davranışlar, duyusal farklılıklar, nedenler ve tanı: aileler için temel bilgiler tek sayfada."),
        ],
    },
    "de": {
        "all": "Alle",
        "cats": ["Autismus verstehen", "Kommunikation & Sprache", "Alltag", "Familienleben", "Förderung & Schule"],
        "group": "Nach Kategorie filtern",
        "suffix": ("Beitrag", "Beiträge"),
        "posts": [
            ("Förderung & Schule", "Warum frühe Förderung wichtig ist – und wie Sie die passende Unterstützung finden", "Warum ist ein früher Beginn wichtig, was sagt die Forschung und welche Fragen sollten Sie stellen, wenn Sie eine Förderung für Ihr Kind auswählen?"),
            ("Förderung & Schule", "Kita- und Schulstart: Inklusion in Deutschland, Kaynaştırma und BEP in der Türkei", "Ihr autistisches Kind kommt in die Kita, den Kindergarten oder die Schule? Welche Rechte gibt es in Deutschland und in der Türkei, wo stellen Sie Anträge und wie bereiten Sie Ihr Kind auf den ersten Tag vor?"),
            ("Autismus verstehen", "„Wunderheilung“ bei Autismus? Welche Ansätze wissenschaftlich belegt sind", "Stammzellen, Sauerstoffkammer, Spezialdiäten, „Entgiftungs“-Produkte: Was sagen Forschung und offizielle Gesundheitsstellen zu diesen Verfahren, und wie sieht wissenschaftlich belegte Förderung aus?"),
            ("Alltag", "Toilettentraining Schritt für Schritt", "Warum dauert das Toilettentraining bei autistischen Kindern oft länger, woran erkennen Sie, dass Ihr Kind bereit ist, und wie können Sie diese Fähigkeit in kleinen Schritten vermitteln?"),
            ("Alltag", "Schlaf bei autistischen Kindern", "Warum haben autistische Kinder so oft Schlafprobleme, was können Sie zu Hause tun und wann sollten Sie ärztlichen Rat einholen?"),
            ("Alltag", "Wählerisches Essen: Mein Kind isst nur wenige Dinge", "Warum ist wählerisches Essen bei autistischen Kindern so häufig, wann sollten Sie ärztlichen Rat einholen und was können Sie ohne Druck am Tisch tun?"),
            ("Familienleben", "Autismus in der Familie erklären: Hochzeiten, Feste, volle Tische", "„Bizde öyle şey yok“ – „So etwas gibt es bei uns nicht“… Wie Sie Verwandten Autismus erklären und sich auf Hochzeiten, Feste und Sommerbesuche in der Türkei vorbereiten können."),
            ("Kommunikation & Sprache", "Visuelle Hilfen und Social Stories: So gestalten Sie sie zu Hause", "Bebilderte Tagespläne, Schritt-für-Schritt-Karten und Social Stories können den Tag eines autistischen Kindes vorhersehbarer machen. Wie gestalten Sie sie zu Hause, und was sagt die Forschung?"),
            ("Alltag", "Spielend lernen zu Hause: Strukturiertes Spiel", "Wie lernen autistische Kinder im Spiel, was ist strukturiertes Spiel und was können Sie mit ganz alltäglichen Dingen zu Hause tun?"),
            ("Familienleben", "Wutanfall oder Overload? Krisenmomente bei autistischen Kindern", "Was passiert, wenn Ihr autistisches Kind im Supermarkt, auf einer Hochzeit oder zu Hause plötzlich die Kontrolle verliert, was können Sie in diesem Moment tun und wie lassen sich Krisen verringern?"),
            ("Kommunikation & Sprache", "Zweisprachig aufwachsen mit Autismus: Zu Hause Türkisch oder Deutsch?", "Verwirren zwei Sprachen ein autistisches Kind? Was sagt die Forschung, welche Sprache sollten Sie zu Hause sprechen und was können Sie tun, wenn jemand sagt: „Sprechen Sie zu Hause Deutsch“?"),
            ("Kommunikation & Sprache", "Wenn das Kind nicht spricht: Sprachentwicklung bei Autismus und Unterstützte Kommunikation", "Wie kommunizieren autistische Kinder, die nicht oder kaum sprechen, wann kommt die Sprache und was können Sie zu Hause tun?"),
            ("Autismus verstehen", "Verursachen Bildschirme Autismus?", "Was die Forschung sagt, was hinter „virtuellem Autismus“ steckt und was Sie zu Hause tun können."),
            ("Autismus verstehen", "Frühe Anzeichen von Autismus: Worauf Eltern achten sollten", "Was sind die ersten Anzeichen von Autismus, worauf können Sie in welchem Alter achten und welche Schritte können Sie gehen, wenn Sie sich Sorgen machen?"),
            ("Autismus verstehen", "Was ist Autismus? Was Eltern wissen sollten", "Was Autismus ist, das Spektrum, Kommunikation, wiederholende Verhaltensweisen, Wahrnehmung, Ursachen und Diagnose: die Grundlagen für Eltern auf einer Seite."),
        ],
    },
}

BTN_ON = "min-height: 44px; padding: 0 18px; border-radius: 999px; border: 1.5px solid #12312B; background: #12312B; color: #F4F6F3; font: 600 15px Inter, system-ui, sans-serif; cursor: pointer"
SHOW_FIRST = 6        # desktop (3 columns)
SHOW_FIRST_SMALL = 4  # tablet / phone
BTN_MORE = "min-height: 48px; padding: 0 24px; border-radius: 999px; border: 1.5px solid #12312B; background: #FFFFFF; color: #12312B; font: 600 15px Inter, system-ui, sans-serif; cursor: pointer"
BTN_OFF = "min-height: 44px; padding: 0 18px; border-radius: 999px; border: 1.5px solid #C9D3CE; background: #FFFFFF; color: #12312B; font: 600 15px Inter, system-ui, sans-serif; cursor: pointer"

FAVICON = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40"><path d="M20 38.5 V14" fill="none" stroke="#12312B" stroke-width="2.2" stroke-linecap="round"/><path transform="translate(20 6.5) rotate(0)" d="M0 -6 C 2.4 -3, 2.4 3, 0 6 C -2.4 3, -2.4 -3, 0 -6 Z" fill="{ACCENT}"/><path transform="translate(16.2 12.9) rotate(-32)" d="M0 -6 C 2.4 -3, 2.4 3, 0 6 C -2.4 3, -2.4 -3, 0 -6 Z" fill="{ACCENT}"/><path transform="translate(23.8 12.9) rotate(32)" d="M0 -6 C 2.4 -3, 2.4 3, 0 6 C -2.4 3, -2.4 -3, 0 -6 Z" fill="{ACCENT}"/><path transform="translate(16.2 19.4) rotate(-32)" d="M0 -6 C 2.4 -3, 2.4 3, 0 6 C -2.4 3, -2.4 -3, 0 -6 Z" fill="{ACCENT}"/><path transform="translate(23.8 19.4) rotate(32)" d="M0 -6 C 2.4 -3, 2.4 3, 0 6 C -2.4 3, -2.4 -3, 0 -6 Z" fill="{ACCENT}"/><path transform="translate(16.2 25.9) rotate(-32)" d="M0 -6 C 2.4 -3, 2.4 3, 0 6 C -2.4 3, -2.4 -3, 0 -6 Z" fill="{ACCENT}"/><path transform="translate(23.8 25.9) rotate(32)" d="M0 -6 C 2.4 -3, 2.4 3, 0 6 C -2.4 3, -2.4 -3, 0 -6 Z" fill="{ACCENT}"/></svg>
'''


def rel_link(from_out, to_out):
    """Relative URL from one output file to another; index.html becomes its folder."""
    from_dir = os.path.dirname(from_out) or "."
    target_dir, target_file = os.path.split(to_out)
    if target_file == "index.html":
        r = os.path.relpath(target_dir or ".", from_dir)
        return "./" if r == "." else r.rstrip("/") + "/"
    return os.path.relpath(to_out, from_dir)


def build_blog_list(content, lang):
    data = POSTS[lang]
    pat = re.compile(
        r'<div role="group".*?</sc-for>\n</div>\n'
        r'<p (style="[^"]*")(?: hidden)?>\{\{ countLabel \}\}</p>\n'
        r'(<div style="display: grid[^"]*">)\n'
        r'<sc-for list="\{\{ posts \}\}"[^>]*>\n(.*?)\n</sc-for>\n</div>',
        re.S,
    )
    m = pat.search(content)
    assert m, "blog list block not found"
    count_style, grid_open, card_tpl = m.group(1), m.group(2), m.group(3)

    buttons = [f'<button type="button" data-filter="*" aria-pressed="true" style="{BTN_ON}">{data["all"]}</button>']
    for c in data["cats"]:
        buttons.append(f'<button type="button" data-filter="{html.escape(c)}" aria-pressed="false" style="{BTN_OFF}">{c}</button>')

    published = [p for p in data["posts"] if p[1] in REAL_TITLES]
    # the featured post card sits on top (Blog.dc.html, data-one-cikan) and is left out of POSTS; the guide is a normal card (12 Dec 2026)
    rest = published
    upcoming = [p for p in data["posts"] if p[1] not in REAL_TITLES]

    head, sub = UPCOMING[lang]
    up_html = ""
    if upcoming:
        rows = "\n".join(
            f'<li style="display: flex; flex-wrap: wrap; align-items: baseline; gap: 4px 20px; padding: 16px 0; border-bottom: 1px solid #C9D3CE">'
            f'<span style="flex: 0 0 170px; font-size: 13px; font-weight: 600; letter-spacing: 0.06em; text-transform: uppercase; color: #3E5650">{cat}</span>'
            f'<span style="flex: 1 1 280px; font-weight: 500">{title}</span></li>'
            for cat, title, _ in upcoming)
        up_html = (
            f'<div style="margin-top: {"72px" if rest else "0"}">\n'
            f'<h2 style="margin: 0; font-family: \'Bricolage Grotesque\', sans-serif; font-weight: 600; font-size: clamp(22px, 2.4vw, 28px); letter-spacing: -0.01em">{head}</h2>\n'
            f'<p style="margin: 8px 0 0; font-size: 16px; color: #3E5650">{sub}</p>\n'
            f'<ul style="list-style: none; margin: 24px 0 0; padding: 0; border-top: 1px solid #C9D3CE">\n{rows}\n</ul>\n</div>'
        )

    if not rest:
        content = content[:m.start()] + up_html + content[m.end():]
        return content, ""

    cats_present = [c for c in data["cats"] if any(p[0] == c for p in rest)]
    buttons = buttons[:1] + [b for b in buttons[1:] if any(f'data-filter="{html.escape(c)}"' in b for c in cats_present)]

    cards = []
    for cat, title, excerpt in rest:
        card = (card_tpl.replace("{{ p.cat }}", cat)
                        .replace("{{ p.title }}", title)
                        .replace("{{ p.excerpt }}", excerpt))
        card = re.sub(r'<a href="[^"]+"', f'<a data-cat="{html.escape(cat)}" href="{POST_PAGE[title]}"', card, count=1)
        cards.append(card)

    n = len(rest)
    if not SHOW_FILTERS:
        # first SHOW_FIRST cards visible, the rest behind a "show all" button (user decision, 7 Dec 2026)
        more_html = ""
        if n > SHOW_FIRST:
            cards = (cards[:SHOW_FIRST_SMALL]
                     + [c.replace("<a ", "<a data-more-sm ", 1) for c in cards[SHOW_FIRST_SMALL:SHOW_FIRST]]
                     + [c.replace("<a ", "<a data-more hidden ", 1) for c in cards[SHOW_FIRST:]])
            label = (f"Tümünü göster ({n} yazı)" if lang == "tr" else f"Alle anzeigen ({n} Beiträge)")
            more_html = (
                '<style>[data-more][hidden]{display:none!important}@media (max-width: 989px){[data-more-sm]:not([data-shown]){display:none!important}}</style>\n'
                f'<div id="show-all-wrap" style="display: flex; justify-content: center; margin-top: 32px">'
                f'<button type="button" id="show-all" aria-expanded="false" style="{BTN_MORE}">{label}</button></div>\n'
                '<script>(function(){var b=document.getElementById("show-all");if(!b)return;b.addEventListener("click",function(){'
                'var s=document.querySelectorAll("[data-more-sm]");s.forEach(function(e){e.setAttribute("data-shown","");});var m=document.querySelectorAll("[data-more]");m.forEach(function(e){e.hidden=false;});if(window.innerWidth<990&&s[0])m=s;'
                'var w=document.getElementById("show-all-wrap");if(w)w.remove();if(m[0])m[0].focus();});})();</script>\n')
        block = grid_open.replace("margin-top: 20px", "margin-top: 0") + "\n" + "\n".join(cards) + "\n</div>\n" + more_html + up_html
        content = content[:m.start()] + block + content[m.end():]
        content = re.sub(r'<sc-if value="\{\{ hasMore \}\}".*?</sc-if>\n', "", content, count=1, flags=re.S)
        return content, ""
    label = (f"Tümünü göster ({n} yazı)" if lang == "tr" else f"Alle anzeigen ({n} Beiträge)")
    block = (
        f'<div role="group" aria-label="{data["group"]}" style="display: flex; flex-wrap: wrap; gap: 10px">\n'
        + "\n".join(buttons) + "\n</div>\n"
        + grid_open + "\n" + "\n".join(cards) + "\n</div>\n"
        + f'<div id="show-all-wrap" style="display: flex; justify-content: center; margin-top: 32px"><button type="button" id="show-all" style="{BTN_MORE}">{label}</button></div>\n'
        + up_html
    )
    content = content[:m.start()] + block + content[m.end():]
    content = re.sub(r'<sc-if value="\{\{ hasMore \}\}".*?</sc-if>\n', "", content, count=1, flags=re.S)

    script = f"""<script>
(function () {{
  var ON = {BTN_ON!r}, OFF = {BTN_OFF!r};
  var FIRST = {SHOW_FIRST}, FIRST_SMALL = {SHOW_FIRST_SMALL};
  var buttons = document.querySelectorAll('[data-filter]');
  var cards = document.querySelectorAll('[data-cat]');
  var more = document.getElementById('show-all'), wrap = document.getElementById('show-all-wrap');
  var cat = '*', expanded = false;
  function apply() {{
    var limit = (cat === '*' && !expanded) ? (window.innerWidth < 990 ? FIRST_SMALL : FIRST) : 1e9;
    var n = 0, hiddenCount = 0;
    cards.forEach(function (c) {{
      var match = cat === '*' || c.getAttribute('data-cat') === cat;
      var show = match && n < limit;
      if (match) n++;
      if (match && !show) hiddenCount++;
      c.hidden = !show;
    }});
    buttons.forEach(function (b) {{
      var active = b.getAttribute('data-filter') === cat;
      b.setAttribute('aria-pressed', active ? 'true' : 'false');
      b.setAttribute('style', active ? ON : OFF);
    }});
    if (wrap) wrap.hidden = hiddenCount === 0;
  }}
  buttons.forEach(function (b) {{ b.addEventListener('click', function () {{ cat = b.getAttribute('data-filter'); apply(); }}); }});
  if (more) more.addEventListener('click', function () {{ expanded = true; apply(); var f = document.querySelectorAll('[data-cat]:not([hidden])')[cat === '*' ? (window.innerWidth < 990 ? FIRST_SMALL : FIRST) : 0]; if (f) f.focus(); }});
  window.addEventListener('resize', apply);
  apply();
}})();
</script>"""
    return content, script


def drop_unpublished_cards(content):
    """Remove cards for articles that do not exist yet; drop a 'related' block left empty."""
    def title_of(inner):
        t = re.search(r"<h3[^>]*>(.*?)</h3>", inner, re.S)
        return html.unescape(t.group(1)).strip() if t else None

    def repl(m):
        t = title_of(m.group(3))
        return m.group(0) if t is None or t in REAL_TITLES else ""

    content = CARD_RE.sub(repl, content)

    # related-articles section with no cards left
    def related(m):
        return m.group(0) if CARD_RE.search(m.group(0)) else ""
    content = re.sub(r'<section aria-labelledby="(?:ilgili|weiterlesen)".*?</section>\n?', related, content, flags=re.S)

    # a lone card on the home page should not stretch across the whole row
    blog = re.search(r'<section id="blog".*?</section>', content, re.S)
    if blog and len(CARD_RE.findall(blog.group(0))) == 1:
        sec = CARD_RE.sub(lambda m: m.group(0).replace('style="display: flex; flex-direction: column;', 'style="max-width: 640px; display: flex; flex-direction: column;', 1), blog.group(0))
        content = content[:blog.start()] + sec + content[blog.end():]
    return content


def page_url(src_name):
    path = PAGES[src_name][0]
    if path.endswith("index.html"):
        path = path[: -len("index.html")]
    return SITE_URL + path


def seo_head(src_name, lang, title, desc):
    """canonical, hreflang, Open Graph and JSON-LD for one page."""
    url = page_url(src_name)
    other = COUNTERPART.get(src_name)
    tr_name = src_name if lang == "tr" else other
    image = SITE_URL + f"assets/og/hasat-{lang}.png"
    esc = lambda v: html.escape(v, quote=True)
    out = [f'<link rel="canonical" href="{url}">']
    if other:
        out.append(f'<link rel="alternate" hreflang="{lang}" href="{url}">')
        out.append(f'<link rel="alternate" hreflang="{"de" if lang == "tr" else "tr"}" href="{page_url(other)}">')
        out.append(f'<link rel="alternate" hreflang="x-default" href="{page_url(tr_name)}">')
    is_article = src_name in ARTICLE_DATES
    out += [
        f'<meta property="og:type" content="{"article" if is_article else "website"}">',
        f'<meta property="og:site_name" content="{SITE_NAME}">',
        f'<meta property="og:title" content="{esc(title)}">',
        f'<meta property="og:description" content="{esc(desc)}">',
        f'<meta property="og:url" content="{url}">',
        f'<meta property="og:locale" content="{"tr_TR" if lang == "tr" else "de_DE"}">',
        f'<meta property="og:locale:alternate" content="{"de_DE" if lang == "tr" else "tr_TR"}">',
        f'<meta property="og:image" content="{image}">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        f'<meta property="og:image:alt" content="{esc(SITE_NAME)}">',
        '<meta name="twitter:card" content="summary_large_image">',
    ]
    org = {
        "@type": "EducationalOrganization",
        "@id": SITE_URL + "#organization",
        "name": SITE_NAME,
        "url": SITE_URL,
        "logo": SITE_URL + "assets/logo/hasat-profil-fotografi.png",
        "email": "hasatozelegitim@gmail.com",
        "telephone": "+905419713092",
        "address": {"@type": "PostalAddress", "streetAddress": "Girne Mahallesi, Girne Bulvarı, Aybüke Sitesi A Blok No: 76, Zemin Kat", "postalCode": "09100", "addressLocality": "Efeler", "addressRegion": "Aydın", "addressCountry": "TR"},
        "areaServed": ["TR", "DE"],
        "knowsLanguage": ["tr"],
        "employee": {"@type": "Person", "name": "Hanife Tetik",
                     "jobTitle": "Özel Eğitim Uzmanı" if lang == "tr" else "Sonderpädagogin"},
    }
    graph = None
    if src_name in HOME_PAGES:
        graph = [org, {"@type": "WebSite", "@id": SITE_URL + "#website", "url": SITE_URL, "name": SITE_NAME,
                       "inLanguage": ["tr", "de"], "publisher": {"@id": SITE_URL + "#organization"}}]
    elif is_article:
        out.append(f'<meta property="article:published_time" content="{ARTICLE_DATES[src_name]}">')
        graph = [{"@type": "BlogPosting", "headline": title, "description": desc, "inLanguage": lang,
                  "datePublished": ARTICLE_DATES[src_name], "dateModified": ARTICLE_DATES[src_name],
                  "mainEntityOfPage": url, "image": image,
                  "author": ({"@type": "Organization", "@id": SITE_URL + "#organization", "name": SITE_NAME}
                             if src_name in ORG_AUTHORED else
                             {"@type": "Person", "name": "Hanife Tetik",
                              "jobTitle": "Özel Eğitim Uzmanı" if lang == "tr" else "Sonderpädagogin"}),
                  "publisher": {"@type": "Organization", "@id": SITE_URL + "#organization", "name": SITE_NAME,
                                "logo": {"@type": "ImageObject", "url": SITE_URL + "assets/logo/hasat-profil-fotografi.png"}}}]
    if graph:
        data = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
        out.append(f'<script type="application/ld+json">{data}</script>')
    return "\n".join(out)


def write_sitemap():
    ns = 'xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml"'
    rows = []
    for name, (_, lang, _) in PAGES.items():
        alt = ""
        other = COUNTERPART.get(name)
        if other:
            tr_name = name if lang == "tr" else other
            alt = (f'\n    <xhtml:link rel="alternate" hreflang="{lang}" href="{page_url(name)}"/>'
                   f'\n    <xhtml:link rel="alternate" hreflang="{"de" if lang == "tr" else "tr"}" href="{page_url(other)}"/>'
                   f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{page_url(tr_name)}"/>')
        lastmod = ARTICLE_DATES.get(name, LASTMOD)
        rows.append(f"  <url>\n    <loc>{page_url(name)}</loc>\n    <lastmod>{lastmod}</lastmod>{alt}\n  </url>")
    with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset {ns}>\n' + "\n".join(rows) + "\n</urlset>\n")
    with open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}sitemap.xml\n")
    cname = os.path.join(OUT, "CNAME")
    if CUSTOM_DOMAIN:
        with open(cname, "w") as f:
            f.write(CUSTOM_DOMAIN + "\n")
    elif os.path.exists(cname):
        os.remove(cname)


def convert(src_name, out_path, lang, desc):
    src = open(os.path.join(SRC, src_name), encoding="utf-8").read()
    title = re.search(r"<title>(.*?)</title>", src, re.S).group(1).strip()
    xdc = re.search(r"<x-dc>(.*)</x-dc>", src, re.S).group(1)
    helmet = re.search(r"<helmet>(.*?)</helmet>", xdc, re.S).group(1).strip()
    content = re.sub(r"<helmet>.*?</helmet>", "", xdc, count=1, flags=re.S).strip()

    script = ""
    if "{{ posts }}" in content:
        content, script = build_blog_list(content, lang)
    content = drop_unpublished_cards(content)
    # FAQ items still holding [placeholders] are drafts: shown on the canvas, left out of the site
    content = re.sub(r'<details data-taslak[^>]*>.*?</details>\n?', '', content, flags=re.S)

    for part in ("helmet", "content"):
        pass
    helmet = helmet.replace("{{accent}}", ACCENT)
    content = content.replace("{{accent}}", ACCENT)

    def fix_href(m):
        target, frag = m.group(1), m.group(2) or ""
        out_target = PAGES[target][0]
        return f'href="{rel_link(out_path, out_target)}{frag}"'

    content = re.sub(r'href="([A-Za-z]+\.dc\.html)(#[^"]*)?"', fix_href, content)

    # Blog posts: links that leave the site open in a new tab, so readers stay on our page
    if src_name in ARTICLE_DATES:
        def ext_blank(m):
            tag = m.group(0)
            if "target=" in tag or m.group(1).startswith(SITE_URL):
                return tag
            return tag[:-1] + ' target="_blank" rel="noopener noreferrer">'
        content = re.sub(r'<a\b[^>]*?href="(https?://[^"]+)"[^>]*>', ext_blank, content)

    leftovers = re.findall(r"\{\{|<sc-|\.dc\.html|DCLogic", content)
    assert not leftovers, f"{src_name}: unconverted markup {set(leftovers)}"

    depth_prefix = os.path.relpath(".", os.path.dirname(out_path) or ".")
    prefix = "" if depth_prefix == "." else depth_prefix + "/"
    favicon_href = prefix + "favicon.svg"
    assert len(FONT_LINK_RE.findall(helmet)) == 1, f"{src_name}: font link not found"
    helmet = FONT_LINK_RE.sub(lambda m: font_css(prefix), helmet)
    alt_tr = alt_de = None
    page = f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{html.escape(desc, quote=True)}">
{seo_head(src_name, lang, title.split(" · ")[0] if src_name in ARTICLE_DATES else title, desc)}
<meta name="theme-color" content="#12312B">
<link rel="icon" href="{favicon_href}" type="image/svg+xml">
<link rel="apple-touch-icon" href="{prefix}assets/apple-touch-icon.png">
<link rel="preload" href="{prefix}assets/fonts/inter.woff2" as="font" type="font/woff2" crossorigin>
{helmet}
<style>[hidden]{{display:none !important}}html{{scroll-behavior:smooth}}</style>
</head>
<body>
{content}
{script}
{MENU_SCRIPT}
</body>
</html>
"""
    dest = os.path.join(OUT, out_path)
    os.makedirs(os.path.dirname(dest) or OUT, exist_ok=True)
    with open(dest, "w", encoding="utf-8") as f:
        f.write(page)
    print(f"{src_name:22s} -> {out_path}")


# ---------------------------------------------------------------- 404 page
# GitHub Pages serves one 404.html for every missing address, at any depth, so this page
# uses root-relative URLs. It carries both languages; addresses under /de/ show German.
NOT_FOUND = {"tr": "Bulunamadi.dc.html", "de": "BulunamadiDe.dc.html"}


def build_404():
    from urllib.parse import urlparse
    base = urlparse(SITE_URL).path or "/"

    def abs_href(m):
        out = PAGES[m.group(1)][0]
        if out.endswith("index.html"):
            out = out[: -len("index.html")]
        return f'href="{base}{out}{m.group(2) or ""}"'

    parts, titles, helmet = {}, {}, None
    for lang, name in NOT_FOUND.items():
        src = open(os.path.join(SRC, name), encoding="utf-8").read()
        titles[lang] = re.search(r"<title>(.*?)</title>", src, re.S).group(1).strip()
        xdc = re.search(r"<x-dc>(.*)</x-dc>", src, re.S).group(1)
        h = re.search(r"<helmet>(.*?)</helmet>", xdc, re.S).group(1).strip()
        content = re.sub(r"<helmet>.*?</helmet>", "", xdc, count=1, flags=re.S).strip()
        content = content.replace("{{accent}}", ACCENT)
        content = re.sub(r'href="([A-Za-z]+\.dc\.html)(#[^"]*)?"', abs_href, content)
        assert not re.findall(r"\{\{|\.dc\.html", content), f"{name}: unconverted markup"
        parts[lang] = content
        if helmet is None:
            helmet = FONT_LINK_RE.sub(lambda m: font_css(base), h.replace("{{accent}}", ACCENT))
    page = f"""<!doctype html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titles["tr"]}</title>
<meta name="robots" content="noindex">
<meta name="theme-color" content="#12312B">
<link rel="icon" href="{base}favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{base}assets/apple-touch-icon.png">
<link rel="preload" href="{base}assets/fonts/inter.woff2" as="font" type="font/woff2" crossorigin>
{helmet}
<style>[hidden]{{display:none !important}}html{{scroll-behavior:smooth}}</style>
</head>
<body>
<div data-lang="tr">
{parts["tr"]}
</div>
<div data-lang="de" lang="de" hidden>
{parts["de"]}
</div>
<script>
(function () {{
  var de = location.pathname.indexOf({json.dumps(base + "de/")}) === 0;
  var keep = document.querySelector('[data-lang="' + (de ? 'de' : 'tr') + '"]');
  var drop = document.querySelector('[data-lang="' + (de ? 'tr' : 'de') + '"]');
  drop.parentNode.removeChild(drop);
  keep.hidden = false;
  if (de) {{ document.documentElement.lang = 'de'; document.title = {json.dumps(titles["de"], ensure_ascii=False)}; }}
}})();
</script>
{MENU_SCRIPT}
</body>
</html>
"""
    with open(os.path.join(OUT, "404.html"), "w", encoding="utf-8") as f:
        f.write(page)
    print(f"{'404 (tr + de)':22s} -> 404.html")


os.makedirs(OUT, exist_ok=True)
for name, (out_path, lang, desc) in PAGES.items():
    convert(name, out_path, lang, desc)
build_404()
with open(os.path.join(OUT, "favicon.svg"), "w", encoding="utf-8") as f:
    f.write(FAVICON)
open(os.path.join(OUT, ".nojekyll"), "w").close()
write_sitemap()
print("done")
