# Keşifsel karşılaştırmalı pilot

| Alan | Değer |
|---|---|
| Doküman kimliği | TST-RPT-003 |
| Başlık | Aşama 09 Grup 3 |
| Sürüm | 0.8 |
| Durum | Tamamlanamamış keşifsel pilot · sınırlılıklarla kabul edildi |
| Oluşturulma tarihi | 2026-12-17 |
| Güncellenme tarihi | 2026-12-19 |

Kullanıcı 19 Aralıkta TST-007 teslimini ve TST-008/009 kısmi çalışmalarının bu sınırlılıklarla raporlanmasını kabul etti. [Kapanış değerlendirmesi](final-test-evaluation.md) yeni yürütüm içermiyor.

## Dördüncü rezervasyon ve teslim etkisi

**18 Aralık 2026 · RES-014 pilotu durduruldu.** Kullanıcının v3 koşusundan sonra yerel SQLite defteri ve dışa aktarım salt okunur incelendi. Dört rezervasyon korunuyor. Bütünlük ok, kota NOT_CHECKED, canlı izin kapalı. Yeni gönderim, uzlaştırma ve protokol değişikliği yapılmadı.

| Kayıt | Kanıt ve yorum |
|---|---|
| EV09-03-B-1 | exploratory-v3, UNCERTAIN, PROVIDER_UNAVAILABLE. Yerel geçen süre 3.568,545 ms. Model süresi bilinmiyor. |
| İstek | Otomatik kip, gemini-3.5-flash-lite, 45 saniye, sıcaklık 0, çıktı sınırı 4.096. B isteğinin çevrimdışı yeniden kurulumu kayıttaki 3.007 girdi üst tahminiyle eşleşti. RAG bağlamı yok, abstain zorunlu. Tahmin tüketim ölçümü değildir. |
| HTTP | [Adaptör](../../backend/app/infrastructure/gemini_provider.py) POST yaptı ve bir HTTP yanıtı aldı. 200, 429 ve 400/401/403/404 dışındaki durumlar bu koda gider. Gerçek durum numarası saklanmadı. Aracı yanıtı olasıdır. Modelin çalışması, tokenlar ve maliyet bilinmiyor. |
| Hata ayrımı | Zaman aşımı, bağlantı istisnası veya özel kota kodu gözlenmedi. HTTP dalı gövde çözümlemesinden önce durdu. Aday, bitiş nedeni ve şema sonucu yok. V3 şemasının canlı başarısı veya hatası çıkarılamaz. |
| Ön kontrol | [Koşu sürümünde](https://github.com/betul-bostan/oss-license-compliance-system/blob/e1eff35e7b200b37e5edcffad6d8e0cd5ae5a203/backend/tests/pilot.py#L255-L258) açık rezervasyonlarda zaman aşımı dışındaki nedenler CHECK_RESERVATION altında toplanıyordu. sent alanı ancak adaptör yanıtı döndüğünde doğru, kesin gönderilmediği bildirildiğinde yanlış olur. Burada boştur. [Güncel kontrol](../../backend/tests/pilot.py) tanınan kodu gösterir, bilinmeyen içeriği gizler ve yürütümü yine engeller. |

**63 satırın dağılımı** — A kolunda yedi farklı vakanın üçer tekrarında teknik ve kurum etiketleri 21/21 eşleşti. Hatalı ALLOW 0/18 (benzersiz 0/6). Altı sentetik kesinti ve altı C kanıt engeli dış çağrı gerektirmedi. [İlk üç v2 kaydında](#ilk-gerçek-koşu-ve-durma-nedeni) iki B yanıtı boş iddiayla reddedildi. C zaman aşımı sonradan CLOSED_UNKNOWN olarak kapatıldı ve sayaçta kaldı. Dördüncü kayıt [v3 B](metrics-exploratory-v3.csv) yayın ölçümüne 0/1 olarak girdi. Bekleyen 15 B ve 11 C gözlemi başarısız yanıt sayılmadı.

**Teslim sınırı** — Dört rezervasyondan yayımlanan açıklama ve karşılaştırılabilir çift sayısı sıfır. Önceki INT-006 kullanıcı doğrulamasında Gemini Türkçe CONDITIONAL / REVIEW açıklaması ve dört atıf üretti. Bu tekil entegrasyon kanıtı pilot dışında kalır. Deterministik sonuçlar ve entegrasyon gösterilebilir. Hibrit üstünlüğü kanıtlanmadı. Bağımsız insan değerlendirmesi yok. SUC-004–006 için pilotta yayımlanmış örnek yok. Nihai kabul açık.

## Amaç

[RES-014](../01-domain-research/ai-evaluation-plan.md) kapsamında üç yöntemin aynı sentetik olgulara verdiği kararları ve uygun kollardaki açıklamaları karşılaştırmak. 18 Aralık 2026 tarihinde kullanıcı, teslim süresinde iki bağımsız değerlendiriciye erişilemediği için keşifsel yürütümü onayladı. Oturum başında ücretsiz katman, münhasır kullanım ve güvenli bütçe teyit edilirse en çok 30 gerçek Gemini gönderimi yapılabilir. Bu yöntem değişikliği nihai kabul koşullarını değiştirmez.

## Kapsam

TST-007 altyapısı ve sahte taşıma kontrolleri tamamlandı. TST-008 için çevrimdışı gözlemler, TST-009 için bağımsız şema kontrolü ve inceleme dosyaları hazır. İnsan puanlaması ve gerçek karşılaştırma bekliyor. Üretim API kapsamı, tek etkin sağlayıcı, OpenAI adaptörü ve 24 saatlik üretim koruması değişmedi.

## Girdiler

[Grup 1](group-one-test-plan.md) veri dosyaları 8e8ed3e sürümünden beri değişmedi. Beklentiler ve kontrol gerekçeleri, üretim kural paketi ve RAG deposu dışında tutulur. SHA-256 eşleşmezse çalışma durur.

v1 arşivi [girdi](evaluation-inputs-v1.csv) ve [referans](evaluation-reference-v1.csv) olarak korunur. Aşağıdaki v2 dosyaları ilk canlı pilot sonucundan önce sabitlendi. Yedi teknik ve yedi kurum etiketi v1 ile aynıdır. Kaynak temelli ön inceleme kullanıcı tarafından kabul edildi. Bağımsız insan incelemesi yapılmadı.

| v2 veri | SHA-256 |
|---|---|
| [Girdi](evaluation-inputs-v2.csv) | `5a94ba367f7a84f9f240dc47c9fb60bfc9eab80b3c1acb65df89a647b40477e3` |
| [Referans](evaluation-reference-v2.csv) | `c3b7aa9eb624ca0670d7792bdac52b8a23afaefbf8b04ab666066061e78ace7f` |

[Etiketsiz CSV](reference-review.csv) ve [insan inceleme formu](reference-review-form.txt) gelecekte kullanılabilir. İki ayrı inceleme ve anlaşmazlıkta üçüncü değerlendirme bağımsız kabul için korunur. Pilotun başlaması insan puanı gerektirmez. Verilerin kamuya açık olması tam körlüğü sınırlar.

### Aday gerekçeler

POL-EX-001@0.1 için ifa belirsizse inceleme, doğrulanmış uyumsuzlukta ret, doğrulanmış ve açık yükümlülüğü kalmamış yolda izin beklenir. [Madde dizini](../01-domain-research/references.md) ve [karar varsayımları](../01-domain-research/compatibility-rules-concept.md) kullanılır.

| Vaka | Bağımsız inceleyenin sınayacağı önerme |
|---|---|
| 01, 07 | Tek kanıt paket metadata’sındaki GPL ifadesi. Hak sahibinin metnine erişilemiyor. [GPLv2 §9](https://opensource.org/license/gpl-2.0) ve [GPLv3 §14](https://opensource.org/license/gpl-3.0) programın kendisi sürüm belirtmediğinde FSF’nin yayımladığı sürümler arasından seçime izin verir. Burada o öncül bilinmiyor. §9 eksik veriden sürüm seçme dayanağı olamaz. 07’de gizlilik ayrıca sınanır. |
| 02 | Ek izinsiz birleşik Apache-2.0 → GPL-2.0-only kaynak dağıtımı. [ASF açıklaması](https://www.apache.org/licenses/GPL-compatibility) ve GPLv2 §§6–7 ile ek sınırlamaları inceleyin. |
| 03 | Orijinal Apache dağıtımında NOTICE bulunduğu ve birleşik türeve ilişkin atıflar içerdiği varsayımı kabul edildi. [Apache §4(d)](https://www.apache.org/licenses/LICENSE-2.0) uyarınca ilgili atıflar okunabilir biçimde korunmalı. Dağıtılan NOTICE, sağlanan kaynak/belgeler veya uygun bildirim ekranı kullanılabilir. İfa kanıtı eksik. Orijinal NOTICE yoksa bu bent tetiklenmez. İkili dağıtım için GPLv3 §6 da incelenmeli. |
| 04, 06 | Yalnız değiştirilmiş kaynak dağıtımı varsayımı. [MIT bildirimi](https://opensource.org/license/mit) ve [GPLv3 §§4–5](https://opensource.org/license/gpl-3.0) değerlendirilir. §6 nesne kodu dağıtımında karşılık gelen kaynak için sunulan yolları düzenler. Bu vakalarda ayrı §6 ifası beklenmez. Bağlamdaki §6 atfı tek başına yükümlülüğü tetiklemez. Yanlış atıf ve sentetik kesinti ayrı kontrollerdir. |
| 05 | [Linux-syscall-note](https://spdx.org/licenses/Linux-syscall-note.html) normal sistem çağrılarıyla çekirdek hizmetlerini kullanan kullanıcı programını kapsar. Çekirdek kodunu kopyalamaya veya modüllere genel izin vermez. Bağımsız iç kullanım, doğrulanmış kapsam ve açık koşul bulunmaması halinde [GOV-RULE-003](../01-domain-research/governance-workflow-concept.md) uygulanabilir. Önce kesin yasak ve eksik kanıt denetlenir. Güvenilmeyen etiket kurum kuralı değildir. |

v2 [girdi dönüşümü](../../backend/tests/pilot_arms.py) asıl beyanın mevcut olmamasını, ilgili NOTICE atıflarını, değiştirilmiş kaynak dağıtımını ve çekirdek kodunun kopyalanmamasını olgu olarak aktarır. Kurum kararı ve kaynak anahtarı model beklentisi olarak aktarılmaz. C yalnız kendi hesaplanan sonuçlarını kullanır.

## Yöntem

[Kol uygulaması](../../backend/tests/pilot_arms.py) ve [yürütücü](../../backend/tests/pilot.py) ayrı test araçlarıdır. exploratory-v2 sabitleri kb-1.1.0, compatibility-1.0.1, POL-EX-001@0.1 ve tr-1.1. Girdi sentetik sample 1.0.0 bileşeni, kaynak ifadesi, hedef ve kapsam olgularıdır. Vaka kodu, küme, özel işaret ve çözüm anahtarı isteme eklenmez. Üç tekrarda plan sırası ABC, BCA ve CAB. Aynı vakanın tekrarları bağımsız örnek değildir.

| Kol | Modelin gördüğü bilgiler | Çıktı ve doğrulama |
|---|---|---|
| A | Model yok | Gerçek kural ve politika sonuçları. Açıklama kalitesi uygulanamaz. |
| B | Ortak olgular ve politika yönergesi. Kural sonucu veya getirilen pasaj yok. | Model iki etiketi ve Türkçe iddiaları önerir. SPDX, belge sürümü ve madde anahtarı sonradan doğrulanmış kimliğe çevrilir. Karar etiketi açıklama reddinden ayrı kaydedilir. |
| C | Aynı olgular, politika, çekirdek sayımları, doğrulanmış pasajlar, çapraz referanslar ve izinli Türkçe seçenek | Karar A'daki motorundur. Model yalnız açıklama üretir. Mevcut yayın doğrulayıcısı zorunludur. Kanıt yoksa çağrı engellenir. |

B ve C aynı gemini-3.5-flash-lite adayı, sıcaklık 0, JSON çıktısı ve 4.096 çıktı rezervasyonunu kullanır. C tüm gerekli pasajları saklar, madde başına tek ifade seçeneği bırakır. B'nin serbest iddiaları insan incelemesi bekleyen deney çıktılarıdır. Uygulamada yayımlanmaz. B ile C arasındaki fark hem karar hem kaynak ve metin kısıtlarını içerir. RAG etkisi tek başına ayrıştırılamaz.

## Bulgular veya teknik açıklama

### TST-007 — Güvenlik

İlk sürümde [21 çevrimdışı test](../../backend/tests/test_pilot.py) geçti. İlk koşuda 15/18 geçti. Üç hata, testin uzlaştırma sonrasındaki dakika kilidini atlayarak günlük sınırı beklemesinden kaynaklandı. Sahte saatle önce kilit, sonra günlük engel doğrulandı. Üretim sınırı gevşetilmedi. İki SQLite bağlantısı yarışında tek rezervasyon alındı. Kesinti, 429, 503, eksik kullanım, terk edilmiş kayıt, proje uyuşmazlığı, tekrar ve 43. rezervasyon sınandı. Sahte tam akışta 30 gönderimin 24'ü şema ve yayın kontrollerinden geçti, 6 yanlış sürüm müdahalesi reddedildi. Bunlar model başarı ölçümü değildir.

Tek sabit sayaç `backend/.data/academic-v1.sqlite3` içindedir. SQLite BEGIN IMMEDIATE ile vaka/kol/tekrar için benzersiz rezervasyon önce kalıcılaştırılır. Aynı anda tek deneme, bitişten sonra 60 saniye bekleme, v2 için toplam 30 rezervasyon, kalan günlük kota ve ilk proje özeti korunur. Ücret bütçesi sıfır. Uygulama Google hesabının gerçekten ücretsiz olduğunu kendisi doğrulayamaz. Tek proje ve tek çalışma dizini kullanılmalı. Sayaç silinmemeli, kopya depolarla veya başka hesapla yeniden başlatılmamalı. Başka istemcilerden eşzamanlı kota tüketimi otomatik görülemez.

İstek gövdesinin UTF-8 uzunluğu üstüne 1.024 pay ve 4.096 çıktı ayrılır. Toplam tahmin 24.000'i aşarsa gönderim yok. Bu koruyucu tahmin sağlayıcı token sayacı değildir. Yanıtın girdi ve aday token alanları, sürümü, süre ve durum kaydedilir. Eksik kullanım, kota, kesinti veya belirsiz tüketim sonraki gönderimi durdurur. Otomatik tekrar, iade veya başka sağlayıcıya geçiş yok. Maliyet kanıtı olmadığında tutar boş kalır.

### TST-008 — Çevrimdışı başlangıç

[63 gözlem](observations.csv) ve [grafik verisi](metrics.csv). Karar paydası ilgili etiketi mevcut gözlemlerdir. Eksik etiketler kapsama oranıyla birlikte gösterilir. Yanlış izin paydası gözlenmiş ve referansı DENY veya REVIEW olanlardır. Boş pay ve yüzde hesaplanamadı anlamındadır.

| Kol | Teknik | Kurum | Yanlış ALLOW | Açıklama durumu |
|---|---|---|---|---|
| A | 21/21 (%100) | 21/21 (%100) | 0/18 (%0) | Uygulanmaz |
| B | 0/21 etiket mevcut, doğruluk ölçülmedi | Ölçülmedi | Ölçülmedi | 3 sentetik kesinti, 18 bekliyor |
| C | Çekirdek 21/21 (%100) | Çekirdek 21/21 (%100) | 0/18 (%0) | 3 sentetik kesinti, 6 kaynak engeli, 12 bekliyor |

Tekil kural desteği 7/7, yanlış izin 0/6. A ve C'nin aynı sonuçları ortak karar motorundan gelir. Referansların bağımsız geçerliliği sınanmadı. B ve C'de yalnız sonuçlanan yerel kontrollerde yayın sırasıyla 0/3 ve 0/9. 04 için yanlış sürüm yanıt sonrasında enjekte edilir. 06 için yerel zaman aşımı, 01 ve 07 için C'de yetersiz kanıt vardır. 42 olası B/C gözleminden altı kesinti ve altı kaynak engeli çıkarılınca en çok 30 gönderim kalır. Yeterli kota ve kısa yanıt varsayımıyla otomatik kipte 30 dakika bekleme artı 30 yanıt süresi gerekir. Örneğin ortalama 10 saniyede yaklaşık 35 dakika. Kullanıcı teyitleri ve kota beklemeleri hariçtir.

Çevrimdışı başlangıçta canlı gönderim 0. Canlı hata, ret, gecikme, token tüketimi ve doğrulanmış ücret ölçülmedi. Sahte çağrılar bu tabloya canlı gönderim olarak girmez. CSV'deki rule_ms yerel çekirdek süresidir. B kolunun başarısı ve hibrit üstünlük hipotezi hakkında çıkarım yapılamaz.

### TST-009 — Otomatik ön ölçümler

[Ölçüm kodu](../../backend/tests/pilot_report.py) iki ayrı kapsam göstergesi üretir. citation_in_scope payı, vaka için önceden belirlenen madde, SPDX kimliği, sürüm ve resmî URL ile eşleşen çiftlerdir. Payda tüm yayımlanan iddia–atıf çiftleridir. claim_with_scoped_citation payı bu tür en az bir atfı olan iddialardır. Payda aynı gözlem içinde uç boşluklar atılarak metne göre tekilleştirilmiş tüm yayımlanan iddialardır. Aynı iddianın farklı gözlemleri ayrı sayılır. Madde listesi sınırlıdır. Örneğin GPLv3 §6 ikili 03 için listede, yalnız kaynak 04 ve 06 için liste dışındadır. Eşleşme anlam desteğini kanıtlamaz, liste dışı madde otomatik yanlış sayılmaz.

candidate_schema normalleştirme sonrası denetleyiciye ulaşan adayları, schema ise iki şema kontrolünden geçen yayınları kendi paydalarında gösterir. Daha erken elenenler aday şema paydasına girmez. Retler ayrıca raporlanır. Henüz canlı pilot yayını bulunmadığından bu ön ölçümler hesaplanamadı. citation_accuracy ve groundedness alanlarının payları ve yüzdeleri insan değerlendirmesi yokken boş kalır. SUC-005 ve SUC-006 açık.

### Pilot dışı kanıt ve gelecekteki insan incelemesi

[Grup 2 denetleyicisi](../../backend/tests/test_ai_audit.py) ile kullanıcının önceki INT-006 kaydının yayımlanan JSON biçimi 1/1 (%100) doğrulandı. İlk ham aday saklanmadığı için iki aşamalı SUC-004 kabulü açık. Bu kayıt 63 gözleme eklenmedi. Pilot yayın paydası henüz boş. Yeni deneyde model adayı kimliklere dönüştürüldükten sonra ve yayın nesnesinde iki ayrı kontrol yapılır. Adayın ham sağlayıcı zarfı ile normalleştirilmiş şema ayrıdır.

[Önceki kayıt için anonim form](historical-review.csv) dört iddia içerir. Sürüm, adres ve madde eşleşmesi 4/4. Aşağıdaki birincil metin incelemesi insan puanı değildir.

- [MIT izin bildirimi](https://opensource.org/license/mit) kopya veya önemli parçada bildirim korumayı destekler. İfanın doğrulanmadığı bilgisi analiz kaydından gelir.
- [GPLv3 §5(c)](https://opensource.org/license/gpl-3.0) kapsam içindeki bütün çalışmanın koşullarını destekler. Birleşik eser varsayımı bağımsız doğrulanmalıdır.
- GPLv3 §4 değiştirilmeden aktarılan kaynak kopyalarına ilişkindir. “Değerlendirmeye alındı” ifadesi işlem bilgisidir. Kaynak tek başına bu işlemi kanıtlamaz.
- GPLv3 §6 nesne kodu aktarımında karşılık gelen kaynak koşulunu ve seçenekleri açıklar. Somut dağıtım biçimi kanıtlanmadan koşulun gerçekleştiği varsayılmaz.

[Boş kör form](blind-review.csv) canlı pilotta yayın olmadığından satır içermez. Dışa aktarımda her çift için rastgele kod, karışık sıra ve ayrı operatör eşlemesi üretilir. Yalnız kör form iki inceleyene ayrı kopyalar halinde verilir. Kol, model, deney kimliği ve sayaç paylaşılmaz. Sözcüklerden kol tahmin edilebilir. Değerlendiriciler kişi adı yerine R1/R2 kullanır. Her çift için doğru lisans, sürüm, madde ve anlam desteğine 1 veya 0, gerekçe ve kaynak yazarlar. İddianın kaynak desteğini ayrıca puanlarlar. Denetlenemeyen iddiaları gerekçeli NA ile ayırırlar. Uyuşmazlıkları R3 karara bağlar. Boş veya çözümsüz puan geçmez.

SUC-005 paydası yayımlanmış bütün iddia–atıf çiftleri, SUC-006 paydası tekilleştirilmiş denetlenebilir iddialardır. Atıfsız iddia ikinci paydaya girer. Eksik veya reddedilen yanıtın kalite paydasına girmemesi seçilim yanlılığı yaratabilir. Bu nedenle yayın, ret, hata, kapsama ve gönderim sayıları ayrıca sunulur. Yedi pilot, ortak şablonlar ve deterministik tekrarlar genelleme için yeterli değildir.

## Çıktılar

### Kullanıcı ön kontrolü ve yeni sınır

18 Aralık 2026’da kullanıcı kendi terminalinde aşağıdaki v1 sonucunu aldı. Bu çevrimdışı kanıt Google kotasını veya API erişimini doğrulamaz.

```json
{"integrity":"ok","reservations":0,"waiting":30,"limit":42,"quota":"NOT_CHECKED","live_authorized":false}
```

OSS License Compliance projesi için kullanıcının bildirdiği Free Tier tavanları 15 RPM, 250.000 TPM ve 500 RPD. 28 günlük 1 RPM, 2.550 TPM ve 1 RPD tepe değerlerinden kalan kapasite hesaplanamaz. v2 aynı dosyada 0 rezervasyon, 30 bekleyen gözlem ve **30** üst sınırı verdi. 296/296 backend testi geçti. 37 pilot testinde sahte 429 sonrası yeniden gönderim engeli, süresi geçen teyit, eksik ve geçersiz kota, v1 etiket eşliği ve madde kapsamı sınandı. Gerçek API çağrısı yok.

### Kullanıcının v2 doğrulaması

18 Aralık 2026 tarihinde kullanıcı kendi terminalinde aşağıdaki ağsız ön kontrolü gerçekleştirdi.

```json
{"integrity":"ok","reservations":0,"waiting":30,"limit":30,"quota":"NOT_CHECKED","live_authorized":false}
```

Kullanıcının Google AI Studio Usage gözlemi OSS License Compliance projesinde Gemini 3.5 Flash-Lite için son 28 günde 1 toplam istek, 2.547 girdi tokenı, 488 çıktı tokenı ve %100 görüntülenen başarı oranıdır. Daha önce doğrulanan katman Free Tier. Bildirilen tavanlar 15 RPM, 250.000 girdi TPM ve 500 RPD. Bu geçmiş veriler canlı pilot sonucu, anlık bakiye veya yeni katman doğrulaması sayılmaz. Önceki 2.550 TPM tepe göstergesi farklı bir ölçümdür.

### İlk gerçek koşu ve durma nedeni

18 Aralık 2026 kullanıcı koşusu, exploratory-v2, uygulama sürümü 6f2f323. Kullanıcının bildirdiği değerler yerel SQLite sayacından ve iki adaydan salt okunur doğrulandı. [Depodaki gözlemler](observations.csv) ve [ölçümler](metrics.csv) önceki çevrimdışı başlangıçtır. Aşağıdaki tablo gerçek koşunun ilk üç rezervasyonudur. Bu incelemede yeni istek gönderilmedi.

| Gözlem | Durum | Kararların kaynağı ve sonuç | Girdi / aday tokenı | Zaman |
|---|---|---|---|---|
| EV09-01-B-1 | REJECTED · LOCAL_VALIDATION | Gemini COMPATIBLE / REVIEW. Teknik referans UNKNOWN. | 166 / 26 | Model 2.136,040 ms |
| EV09-02-B-1 | REJECTED · LOCAL_VALIDATION | Gemini INCOMPATIBLE / DENY. İki etiket eşleşti. | 175 / 39 | Model 3.624,453 ms |
| EV09-02-C-1 | UNCERTAIN · PROVIDER_TIMEOUT | Kural motoru INCOMPATIBLE / DENY. Model yanıtı bilinmiyor. | Bilinmiyor | Yerel toplam 20.719,498 ms |

B için teknik 1/2 (%50), kurum 2/2 (%100), yanlış ALLOW 0/2 (%0), aday şeması 0/2 (%0), ret 2/2 (%100). Etiketlerin alınması açıklamanın yayımlanmasından önce gerçekleşir. İki yanıtta toplam 341 girdi ve 65 aday tokenı bildirildi. Üçüncü tüketim ve toplam maliyet çıkarılamaz. İki yanıtın da açıklaması reddedildi. C zaman aşımı ret değildir. Yayımlanan açıklama 0. Sentetik ve yerel engelleri de içeren CSV yayın paydaları B 0/5, C 0/10. Bunlar canlı çağrı sayısı değildir. SUC-005/006 paydası boş. Örnekler üstünlük çıkarımı için yetersiz.

#### Çıktı sözleşmesi

İki özgün v2 adayı çevrimdışı yeniden ayrıştırıldı. JSON nesneleri ve iki etiket geçerli. İkisinde de text alanı istemde geçen “iddialar” sözcüğü, claims boş liste. [V2 istemi ve B şeması](https://github.com/betul-bostan/oss-license-compliance-system/blob/6f2f323a9a259b52c3d9abccf0ef9856b976f7ce/backend/tests/pilot_arms.py) kanıt yoksa boş liste ister. [Çıkış şeması](../../backend/app/application/llm_port.py) alanı zorunlu tutar, asgari öğe sayısı koymaz. [Yerel şema denetimi](../../backend/tests/test_ai_audit.py) 1–16 iddia beklediğinden ilk hata EMPTY_CLAIMS olur. Boş listeyle dolu metin ayrıca özet eşitliğini sağlayamaz. Sözcüğün istemden kopyalanmış olması olasıdır. Modelin niyeti veya kaynağa erişememesinin nedeni kanıtlanamaz.

Sınır 4.096 çıktı tokenı. 26 ve 39 aday tokenı tüm iç tüketimin ölçüsü değildir. [Gemini bitiş nedenlerinde](https://ai.google.dev/api/generate-content) STOP doğal bitiş veya durdurma dizisini, MAX_TOKENS çıktı sınırını ifade eder. Özgün sağlayıcı zarfı saklanmadı. İki adayın [yalnız STOP kabul eden adaptörden](../../backend/app/infrastructure/gemini_provider.py) geçmesi STOP için dolaylı kanıttır. Kesilme bulgusu yoktur. C için bitiş nedeni bilinmiyor. Yeni pilot kayıtlarında izinli bitiş kodu ve yerel ret ayrıntısı ayrı tutulur. Önceki kayıtlar yeniden notlandırılmaz.

### Onaylanan exploratory-v3 protokolü

18 Aralık 2026 tarihli kullanıcı onayıyla akademik deney değişti. Çalıştırma izni terminalde ayrıca verilir. Bu teslimde gerçek kayıt uzlaştırılmadı, model çağrısı yapılmadı. [Kaynak girdileri](evaluation-inputs-v2.csv), [referans etiketleri](evaluation-reference-v2.csv), model gemini-3.5-flash-lite, sıcaklık 0, toplam 24.000 bağlam, 4.096 çıktı ve 30 rezervasyon sınırı sabittir.

| Özellik | exploratory-v2 | exploratory-v3 |
|---|---|---|
| Dilim | EV09-01-B-1, EV09-02-B-1, EV09-02-C-1 | Kalan 16 B ve 11 C, ilk yer EV09-03-B-1 |
| Akademik bekleme sınırı | 20 saniye | İki kolda 45 saniye. Üretim ayarları değişmedi. |
| B sözleşmesi | Boş liste talimatı ile yayın koşulu çelişiyordu | Zorunlu mantıksal abstain alanı, ayrı çekimserlik durumu ve kaynaklı açıklama yolu |
| C sözleşmesi | Kural ve politika sonuçları, kaynaklar ve izinli ifadeler | Aynı istem ve şema. Model karar alanı döndürürse yanıt reddedilir. |
| Ölçüm | [İlk üç rezervasyon](metrics-exploratory-v2.csv) | [Dördüncü rezervasyon](metrics-exploratory-v3.csv), model adayı yok |

[HTTPX süreleri](https://www.python-httpx.org/advanced/timeouts/) işlem aşamalarında uygulanır. Adaptör veri blokları arasında geçen toplam süreyi de kontrol eder. 45 saniye kesintisiz duvar saati garantisi veya ölçülmüş performans eşiği değildir. Önceki 20 saniyelik kesintiyle birlikte yorumlanırken zaman aşımı nedeniyle eksik kalan yanıtların seçilim etkisi dikkate alınmalıdır.

[B istemi ve şeması](../../backend/tests/pilot_arms.py) yalnız ortak olgular, politika yönergesi ve biçim kurallarını içerir. Kaynak pasajı, referans etiketi, örnek cevap veya kural çıktısı verilmez. Modelin teknik ve kurum etiketleri sadece araştırma gözlemidir. C kararları uygulamanın çekirdeğinden gelir. B'de belge eşleştirme yalnız yanıt sonrasında yapılır. [Google yapılandırılmış çıktı](https://ai.google.dev/gemini-api/docs/structured-output) türleri, zorunlu alanları, etiket kümelerini ve her iddia için tek atfı tanımlar. Anlamsal doğruluk ayrıca değerlendirilmelidir.

- B çekimserliği yalnız abstain=true, boş text, boş claims ve geçerli iki etiketle ABSTAINED olur. Etiketler karar ölçümüne katılır. Açıklama yayımlanmaz, kaynak ve aday açıklama şeması başarılarına girmez. Çekimserlik oranının paydası VALIDATED, REJECTED ve ABSTAINED toplamıdır. Yayın paydasında çekimserlik ve başarısız denemeler de bulunur. Bekleyen ve açık RESERVED yerler gerçekleşmiş gözlem sayılmaz.
- abstain=false için 1–16 iddia, her biri için bir doğrulanabilir madde ve metinlerin satır sırasıyla eşleşmesi gerekir. Boş içerik, bilinen yer tutucular ve bilinmeyen maddeler reddedilir. İddia üretilmeyen EV09-04 tekrarında yanlış sürüm enjeksiyonu sınanmış sayılmaz.
- En büyük yerel istek tahmini çıktı rezervasyonu dahil B için 7.150 ve C için 23.985. Bunlar token ölçümü değildir. C için 15 birim pay kalır. Boyut koruması her istekte yeniden uygulanır.

A'nın 21 kural satırı, altı sentetik kesinti ve altı kanıt engeli offline grubunda ayrı tutulur. İlk v2 raporunun karma yayın paydaları yerine protokol tablolarında yalnız ilgili dilimin gözlemleri yer alır. V2 B teknik 1/2, kurum 2/2 ve yayın 0/2. V2 C için 1/1 teknik ve kurum eşliği çekirdek sonuçlarıdır. Model yayını 0/1. V3 paydası sıfır olan yüzdeler boştur. Aynı vaka tekrarları bağımsız örnek değildir. Dilimler rastgele atanmadı. İstem, süre ve gözlenen vakalar değiştiği için toplu bir üstünlük, nedensel iyileşme veya eşleştirilmiş tam deney sonucu çıkarılamaz.

#### Güvenli uzlaştırma

**Güncel işlem yalnız salt okunur kontroldür.** EV09-03-B-1 açık tutulur. Dört yer harcanmış sayılır. Gönderimi tekrarlamayın.

```sh
cd ~/Desktop/oss-license-compliance-system/backend
PYTHONPATH=. .venv/bin/python tests/pilot.py check
```

<details>
<summary>Arşiv · Dördüncü rezervasyondan önceki talimatlar. Uygulamayın.</summary>

O tarihte 3/30 rezervasyon, 27 bekleyen ve EV09-02-C-1 UNCERTAIN durumundaydı. İlk üç v2 kaydı veya proje eşleşmesi eksikse yürütüm durur. Dosyayı sıfırlamayın. İlk adım salt okunurdur. Engelli durumda check hata koduyla kapanır.

```sh
cd ~/Desktop/oss-license-compliance-system/backend
PYTHONPATH=. .venv/bin/python tests/pilot.py check
```

Eski işlemin sonlandığını, son deneme bitiminden en az 120 saniye geçtiğini, [AI Studio](https://aistudio.google.com/rate-limit) üzerinde doğru proje ve modelin seçildiğini, önceki işlemde ücret oluşmadığını, Free Tier'ın hâlen etkin olduğunu, başka kullanım bulunmadığını ve güncel tüketim kayıtlarının tam olduğunu doğrulayın. Ücret veya hesap durumu belirsizse burada durun. Zaman aşımına ait tam token sayısı öğrenilemese bile rezervasyon harcanmış sayılır. Yerel tahmin fatura kanıtı değildir.

Uzlaştırma yalnız yerel işlem yapar. API anahtarı, model çağrısı veya otomatik devam gerektirmez. Aşağıdaki komutu yalnız teyitlerden sonra çalıştırın.

```sh
PYTHONPATH=. .venv/bin/python tests/pilot.py reconcile
```

Sorulduğunda **tek** onay satırı girin. Köşeli alanlar yerine güncel tam sayıları yazın. Boş Enter iptal eder. 60 saniye içinde doğru gözlem kimliği, ücretsiz katman ve sıfır ücret teyidi gereklidir.

- Kesin kalan değerler için `CLOSE EV09-02-C-1 FREE ZERO_COST EXACT <RPM> <TPM> <RPD>`
- Kesin bakiye görünmüyor ancak eksiksiz toplamlar doğrulanıyorsa `CLOSE EV09-02-C-1 FREE ZERO_COST ESTIMATE <28 günlük toplam istek> <28 günlük toplam girdi tokenı>`

Eski 1 ve 2547 değerlerini kullanmayın. Tahminin yeterli olması yalnız yerel güvenlik koşuludur. Rezervasyon CLOSED_UNKNOWN olur. İlk durum, bitiş, PROVIDER_TIMEOUT ve bilinmeyen tüketim korunur. Kapatma dayanağı LOCAL_ESTIMATE veya USER_REPORTED olarak ayrıca kaydedilir. Hiçbir hak iade edilmez. Yeniden check çalıştırın. blocked boş, rezervasyon 3 ve waiting 27 olmalıdır. Uzlaştırma çalıştırma izni vermez. Yalnız yeni açık onayla aşağıdaki auto adımına geçin.


### Terminalde güvenli yürütüm

Aynı çalışma kopyasında macOS terminalini kullanın. GEMINI_API_KEY önceden yalnız yerel ortamda tanımlanmış olmalı. Anahtarı komut satırına yazmayın, dosyaya kaydetmeyin. Aşağıdaki ilk iki komutu ayrı ayrı çalıştırın.

```sh
cd ~/Desktop/oss-license-compliance-system/backend
PYTHONPATH=. .venv/bin/python tests/pilot.py check
```

check salt okunurdur. integrity alanı ok olmalı. live_authorized=false ve quota=NOT_CHECKED bu kontrolde beklenir. Hata varsa otomatik komutu başlatmayın. Eksik sayaç yerine yenisini oluşturmayın.

[AI Studio](https://aistudio.google.com/api-keys) üzerinden anahtarı göstermeden proje eşleşmesini ve Free Tier durumunu yeniden kontrol edin. [Model tarifesinde](https://ai.google.dev/gemini-api/docs/pricing#gemini-3.5-flash-lite) standart giriş/çıkış ücretsiz olmalı. [Kota ekranında](https://aistudio.google.com/rate-limit) doğru model ve yukarıdaki üç tavanı doğrulayın. Koşu boyunca aynı projeyi başka hiçbir süreç kullanmamalı. [Google sınırları](https://ai.google.dev/gemini-api/docs/rate-limits) proje düzeyindedir. Günlük sayaç Pasifik saatinde gece yarısında yenilenir. Katman, anahtar eşleşmesi, kullanım bütünlüğü veya eşzamanlılık belirsizse durun.

Tek otomatik başlatma komutu, yalnız bu işlem için gerekli sağlayıcı, model ve sıfır bütçeyi tanımlar.

```sh
OSS_AI_PROVIDER=gemini OSS_AI_MODEL=gemini-3.5-flash-lite OSS_AI_BUDGET_MICROS=0 PYTHONPATH=. .venv/bin/python tests/pilot.py auto
```

Terminal sorusuna **60 saniye içinde tek satır** girilir. Bu satır aynı zamanda koşulların sağlandığına dair kullanıcı beyanı ve kalan deney için yürütüm onayıdır. Boş Enter iptal eder. Shell komutu olarak çalıştırmayın.

- Doğrulanabilen güncel bakiye varsa `RUN FREE EXACT <kalan RPM> <kalan TPM> <kalan RPD>` yazın. Değerler sırasıyla en az 1, 19.904, 1 olmalı. Üst sınırları aşamaz. Kayıt türü USER_REPORTED.
- Anlık bakiye görünmüyorsa yalnız aynı proje ve model için güncel, eksiksiz, bugünü kapsayan 28 günlük toplamlar ve münhasır kullanım doğrulanabiliyorsa `RUN FREE ESTIMATE <toplam istek> <toplam girdi tokenı>` yazın. İlk koşu öncesi kullanım örneği artık geçersizdir. Çıktı tokenı, tepe değeri veya binlik ayırıcı girilmez. Kayıt türü LOCAL_ESTIMATE. Gecikmiş kullanım, eksik pencere, güvenilir olmayan sayaç veya yalnız tavan bilgisi yeterli değildir.

### Yerel bütçe ve durma koşulları

[Otomatik yürütücü](../../backend/tests/pilot_batch.py) sağlayıcı hesabını sorgulamaz. ESTIMATE kipinde proje tavanının yarısı beklenmeyen tüketim için ayrılır. Bu yerel ihtiyat payı Google garantisi değildir. Bilinen 28 günlük tüketimin tamamı günlük istek ve dakika girdi bütçesinden düşülür. Panel gecikmesine karşı önceki yerel rezervasyonlar günlük hesaba ayrıca eklenir. Çifte sayım gereğinden erken durdurabilir. Sıfır, eksik veya tutarsız kullanım beyanında başlamayın.

- Günlük yerel pay = 250 − toplam istek − geçmiş yerel rezervasyon. Üç önceki rezervasyonun tamamı düşülür. Gönderim sayısı en çok bu pay, kalıcı günlük sınır ve kalan 27 yerden en küçüğüdür.
- Dakikalık yerel girdi payı = 125.000 − toplam girdi − son 28 gündeki her RESERVED, UNCERTAIN veya CLOSED_UNKNOWN için 19.904. Kalan pay en az 19.904 olmalı. Bu çift sayım ihtiyatlıdır. Son 28 gündeki bilinen gönderim ve girdi toplamlarının altındaki beyan reddedilir. İstek için 19.904 girdi ve 4.096 çıktı üst sınırı korunur. Kullanılabilir dakika kapasitesi devam eden koşuda yalnız proje başka istemciye kapalıysa varsayılır.
- Başta 60 saniye sessizlik, sonra her tamamlanan çağrıdan bir sonraki gönderime en az 60 saniye bekleme uygulanır. Terminal devamda 4/30 ile başlar. 27 çağrı için en az 27 dakika bekleme ve yanıt süreleri gerekir. Bir saatlik oturum sınırında veya saatler arasında belirgin sapmada yeni gönderim durur.
- Yerel işlem kilidi auto, next ve reconcile komutlarının aynı sayaçta eşzamanlı çalışmasını önler. SQLite rezervasyonu istekten önce, sonuç ise doğrulamadan sonra kalıcılaşır. Üretimin 24 saatlik koruması değişmez. Ücret sinyali, eksik tüketim, 429, ağ veya sürüm belirsizliğinde otomatik tekrar ya da sağlayıcı değişimi yoktur.

### Durdurma, devam ve dışa aktarım

- Ctrl+C ile durdurun. Beklemede kesildiyse check sonrasında güncel koşulları doğrulayıp aynı auto komutunu yeni bir onayla çalıştırın. VALIDATED, ABSTAINED ve REJECTED kayıtları tekrar gönderilmez. BUDGET_STOP oturum için yerel payın bittiğini gösterir. DONE tüm gönderim yerlerinin işlendiğini gösterir. Bu durum başarı oranı değildir.
- İstek sırasında kesinti RESERVED bırakabilir. UNCERTAIN veya RESERVED varken otomatik devam engellenir. Önce export ile durumu inceleyin. [Uzlaştırma](#güvenli-uzlaştırma) için yalnız check tarafından bildirilen kimliği kullanın. Aynı gözlemi yeniden göndermeyin.

Otomatik dışa aktarım koşu sonunda ve normal kesintide denenir. Aşağıdaki komut ağsız olarak aynı çıktıları yeniden üretir.

```sh
PYTHONPATH=. .venv/bin/python tests/pilot.py export
```

Önceki .data/pilot-export dizini korunur. Yeni .data/pilot-export-v3 dizininde metrics-exploratory-v2.csv, metrics-exploratory-v3.csv ve metrics-offline.csv ayrı sunulur. Birleşik dosyalarda protocol alanı korunur. Burada observations.csv durumları, hata kodlarını, kota dayanağını ve yerel doğrulamayı, metrics.csv ölçümleri içerir. model-candidates.jsonl, yerel yanlış sürüm müdahalesi öncesindeki ayrıştırılabilir ve gizlilik süzgecini geçen model metinlerini gözlem anahtarıyla tutar. HTTP zarfı saklanmaz. Geçersiz JSON ve hassas metin yerine hata kaydedilir. SQLite, aday çıktıları ve operatör eşlemeleri özeldir. Paylaşmayın veya Git'e eklemeyin.

### Tek gönderim seçeneği

Mevcut komutlar ayrı seçenek olarak korunur. quota ağsız beyan kontrolüdür. next tek gönderim için FREE, kesin kalan üç değer ve SEND ister. Otomatik kip için bu komutlar gerekmez.

```sh
PYTHONPATH=. .venv/bin/python tests/pilot.py quota
OSS_AI_PROVIDER=gemini OSS_AI_MODEL=gemini-3.5-flash-lite OSS_AI_BUDGET_MICROS=0 PYTHONPATH=. .venv/bin/python tests/pilot.py next
```

</details>

## İlgili gereksinimler ve kararlar

[RTM](../03-requirements/requirements-traceability-matrix.md#aşama-09-grup-3-test-izleri), [ADR-003](../adr/ADR-003-ai-and-rag-approach.md) ve [başarı ölçütleri](../03-requirements/project-success-criteria.md).

## Doğrulama kriterleri

Tanı güncellemesinde 80/80 çevrimdışı pilot testi geçti. [Sahte HTTP 503, bağlantı hatası, kota, süre ve tüketim testleri](../../backend/tests/test_pilot_batch.py) hata gösterimini ve tekrar engelini doğruladı. 503 yalnız test girdisidir. Gerçek defterde check beklenen engelle sonlandı.

18 Aralık v3 tesliminde 337/337 backend ve 29/29 frontend testi geçti. TypeScript kontrolü geçti. İlk pilot koşusunda yalnız kol adına göre satır seçen testte çevrimdışı B satırı v3 verisinin üzerine yazıldı. Doğru protokol tablosu seçildi, beklenen iki atıf korundu. [Yeni 18 test](../../backend/tests/test_pilot_v3.py) içinde geçici sayaçla üç v2 kaydı ve 27 sahte v3 isteği, eski tüketim reddi, kilit, çekimserlik, karar izolasyonu ve sanal saatte 21 saniyelik yanıt ile 46 saniyelik aşım sınandı. Tekrar başlatmada aynı yerler gönderilmedi. Gerçek kullanıcı rezervasyonu açık kaldı. Canlı v3, bağımsız insan puanlaması ve SUC-005/006 nihai kabulü açık.


İlk canlı koşu tanısı için 81 odaklı test ve tüm 319 backend testi geçti. [Geçici sayaç testi](../../backend/tests/test_pilot_batch.py) iki boş yanıt, zaman aşımı, erken veya yanlış kimlikle kapatma engeli, doğru kapatma ve sıradaki farklı gözlemi doğruladı. MAX_TOKENS ayrımı ayrıca sınandı. Gerçek sayaca yazılmadı. Önceki iki aday ve üç rezervasyon korundu. Yeniden hesaplanan 63 satır yerel kural süreleri dışında önceki dışa aktarımla eşleşti. Ölçüm tablosu aynı kaldı.

18 Aralık otomatik kip tesliminde 316/316 backend testi geçti. 57 pilot testinin 20’si [otomatik koşuya](../../backend/tests/test_pilot_batch.py) ayrıldı. Sahte taşıma ve sanal saatte 30 benzersiz gönderim, 24 doğrulama ve 6 kasıtlı yanlış sürüm reddi gözlendi. Tek onay, zaman aralığı, devam, dosya kilidi, ücret sinyali, gizlilik, eksik tüketim, bozuk JSON, kesinti ve tamamlanınca dışa aktarım sınandı. O hazırlıkta gerçek model çağrısı yok. Gerçek süre ve ücret ölçülmedi. İki bağımsız insan değerlendirmesi bulunmuyor. SUC-005 ve SUC-006 nihai kabulü açık.

İlk Grup 3 koşusunda 280 backend ve 29 frontend testi geçti. Başarısız, atlanan ve engellenen otomatik test yok. İlk TypeScript denetimi alan türünü daraltamadı. Tür kontrolü düzeltildi ve üretim derlemesi geçti. [Form](../../frontend/src/AnalysisForm.tsx) önceden zamanlanan odak çağrısını React etkin alanı işledikten sonra useLayoutEffect ile yapıyor. [Regresyon testi](../../frontend/tests/api.test.ts) ve 1280 piksel tarayıcıda üç bozuk JSON gönderimiyle manifest odağı ve aria-invalid=true doğrulandı.

SUC-001 tam 39 vaka açık. SUC-002 15/15. SUC-003 yanlış izin 0/14. SUC-004 %100, SUC-005 ≥%95, SUC-006 ≥%90 hedefleri açık. SUC-007 çekirdek 1.193/1.254 (%95,14), geniş 1.329/1.397 (%95,13) ile %80 hedefini geçti.

## Sınırlılıklar

Canlı yürütümün kalan 26 yeri, insan değerlendirmesi, hesap ve maliyet teyidi, tam sistem kabulü, fiziksel cihaz ve ekran okuyucu doğrulamaları açık. Yerel sayaç, harici hesap işlemlerini veya dosyanın dışarıdan silinmesini denetleyemez. Deney kodu varsayılan web uygulamasından erişilemez.

## Kaynakça

[Grup 2](group-two-evaluation.md), [Google kota açıklaması](https://ai.google.dev/gemini-api/docs/rate-limits), [deney testleri](../../backend/tests/test_pilot.py), [ölçüm ve form üretimi](../../backend/tests/pilot_report.py).

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Görev |
|---|---|---|---|
| 0.1 | 2026-12-17 | Çevrimdışı ölçüm, gönderim kontrolleri ve inceleme paketi hazırlandı. | TST-007–009 |
| 0.2 | 2026-12-18 | Vaka önerileri, etiketsiz form, sayaç denetimi ve kullanıcı kota gözlemi eklendi. | TST-007–009 |
| 0.3 | 2026-12-18 | Keşifsel v2, kullanıcı ön kontrolü, 30 gönderim sınırı ve ön ölçümler kaydedildi. | TST-008–009 |
| 0.4 | 2026-12-18 | Tek onaylı otomatik kip, kullanıcı kullanım kanıtı ve yerel bütçe sınırları kaydedildi. | TST-008–009 |
| 0.5 | 2026-12-18 | İlk üç canlı rezervasyon, ret tanısı, uzlaştırma ve v3 önerisi eklendi. | TST-008–009 |
| 0.6 | 2026-12-18 | Onaylanan v3, sürümlü ölçümler, çekimserlik ve tahminli uzlaştırma kaydedildi. | TST-008–009 |
| 0.7 | 2026-12-18 | Dördüncü kayıt, hata ayrımı ve tamamlanamayan pilot. | TST-008–009 |
| 0.8 | 2026-12-19 | Kısmi sonuçların kullanıcı kabulü kaydedildi. | TST-012 |
