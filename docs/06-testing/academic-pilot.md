# Keşifsel karşılaştırmalı pilot

| Alan | Değer |
|---|---|
| Doküman kimliği | TST-RPT-003 |
| Başlık | Aşama 09 Grup 3 |
| Sürüm | 0.3 |
| Durum | Kısmi sonuçlar incelemeye hazır |
| Oluşturulma tarihi | 2026-12-17 |
| Güncellenme tarihi | 2026-12-18 |

## Amaç

[RES-014](../01-domain-research/ai-evaluation-plan.md) kapsamında üç yöntemin aynı sentetik olgulara verdiği kararları ve uygun kollardaki açıklamaları karşılaştırmak. 18 Aralık 2026 tarihinde kullanıcı, teslim süresinde iki bağımsız değerlendiriciye erişilemediği için keşifsel yürütümü onayladı. Her seferinde ücretsiz katman ve kullanılabilir kota doğrulanırsa en çok 30 gerçek Gemini gönderimi yapılabilir. Bu yöntem değişikliği nihai kabul koşullarını değiştirmez.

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

### TST-008 — Plan ve gerçekleşen gözlemler

[63 gözlem](observations.csv) ve [grafik verisi](metrics.csv). Karar paydası ilgili etiketi mevcut gözlemlerdir. Eksik etiketler kapsama oranıyla birlikte gösterilir. Yanlış izin paydası gözlenmiş ve referansı DENY veya REVIEW olanlardır. Boş pay ve yüzde hesaplanamadı anlamındadır.

| Kol | Teknik | Kurum | Yanlış ALLOW | Açıklama durumu |
|---|---|---|---|---|
| A | 21/21 (%100) | 21/21 (%100) | 0/18 (%0) | Uygulanmaz |
| B | 0/21 etiket mevcut, doğruluk ölçülmedi | Ölçülmedi | Ölçülmedi | 3 sentetik kesinti, 18 bekliyor |
| C | Çekirdek 21/21 (%100) | Çekirdek 21/21 (%100) | 0/18 (%0) | 3 sentetik kesinti, 6 kaynak engeli, 12 bekliyor |

Tekil kural desteği 7/7, yanlış izin 0/6. A ve C'nin aynı sonuçları ortak karar motorundan gelir. Referansların bağımsız geçerliliği sınanmadı. B ve C'de yalnız sonuçlanan yerel kontrollerde yayın sırasıyla 0/3 ve 0/9. 04 için yanlış sürüm yanıt sonrasında enjekte edilir. 06 için yerel zaman aşımı, 01 ve 07 için C'de yetersiz kanıt vardır. 42 olası B/C gözleminden altı kesinti ve altı kaynak engeli çıkarılınca en çok 30 gönderim kalır. Yeterli kota ve kısa yanıt varsayımıyla 29 dakika bekleme artı 30 yanıt süresi gerekir. Örneğin ortalama 10 saniyede yaklaşık 34 dakika. Kullanıcı teyitleri ve kota beklemeleri hariçtir.

Yeni canlı gönderim 0. Canlı hata, ret, gecikme, token tüketimi ve doğrulanmış ücret ölçülmedi. Sahte çağrılar bu tabloya canlı gönderim olarak girmez. CSV'deki rule_ms yerel çekirdek süresidir. B kolunun başarısı ve hibrit üstünlük hipotezi hakkında çıkarım yapılamaz.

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

### Terminalde güvenli yürütüm

1. Aynı çalışma kopyasında, anahtarın önceden tanımlandığı terminalde başlayın. check ağsız ve salt okunurdur. Dosya eksikse yeniden oluşturmayın.

```sh
cd ~/Desktop/oss-license-compliance-system/backend
PYTHONPATH=. .venv/bin/python tests/pilot.py check
```

2. [AI Studio proje ve anahtar eşleşmesini](https://aistudio.google.com/api-keys) anahtarı görüntülemeden kontrol edin. Proje OSS License Compliance, model gemini-3.5-flash-lite, kullanım katmanı Free Tier olmalı. [Standart fiyatlandırmada](https://ai.google.dev/gemini-api/docs/pricing#gemini-3.5-flash-lite) ücretsiz giriş ve çıkışı, [proje kota ekranında](https://aistudio.google.com/rate-limit) güncel limitleri ve kullanımı doğrulayın. Bu sırada başka istemci aynı projeyi kullanmamalı. [Google kota tanımına](https://ai.google.dev/gemini-api/docs/rate-limits) göre günlük sınır Pasifik saatinde gece yarısında sıfırlanır. Anahtar değiştirmek proje kotasını yenilemez.
3. Yalnız doğrulanmış kalan kapasiteyi kullanın. Güncel kalan değer verilmiyorsa aynı proje ve modelin ilgili dakika ve gün pencerelerindeki eksiksiz tüketimini geçerli tavandan çıkarın. Ölçüm gecikmesi, yalnız geçmiş tepe göstergesi, eksik tüketim veya katman belirsizliğinde **durun**. Bir gönderim için en az 1 RPM, 19.904 girdi TPM ve 1 RPD gerekir. Tüm planın aynı gün tamamlanması için en az 30 kullanılabilir günlük istek gerekir. Bu bir garanti değildir.
4. Aşağıdaki ağsız komut kullanıcı beyanını sınar. Google’a bağlanmaz. İlk soruda yalnız proje, anahtar eşleşmesi, ücretsiz katman ve tek kullanıcı koşulu doğrulanmışsa FREE yazın. Ardından kalan RPM TPM RPD değerlerini bu sırayla boşlukla ayrılmış üç tam sayı olarak girin. Bilinmiyorsa boş bırakın. USER_REPORTED yerel kontroldür. daily_upper_bound günlük beyanla bekleyen vaka sayısının küçük olanıdır. Kalıcı korumalar daha azına izin verebilir. live_authorized alanı bu kontrolde hep false kalır.

```sh
PYTHONPATH=. .venv/bin/python tests/pilot.py quota
```

5. Her gönderimden hemen önce koşulları tekrar doğrulayın. Aşağıdaki komut yalnız bir gözlem içindir. FREE ve güncel kalan üç sayıyı yeniden girin. Yalnız bu tek isteği başlatmak istiyorsanız SEND yazın. Teyit 60 saniyede sona erer. İnsan incelemesi yapıldığına dair herhangi bir bayrak kullanılmaz. Anahtarı terminale yapıştırmayın.

```sh
OSS_AI_PROVIDER=gemini OSS_AI_MODEL=gemini-3.5-flash-lite OSS_AI_BUDGET_MICROS=0 PYTHONPATH=. .venv/bin/python tests/pilot.py next
```

6. VALIDATED deney çıktısının yerel kontrollerden geçtiğini, REJECTED açıklamanın elendiğini bildirir. Her ikisi de sayılır. Yanıt bittikten sonra en az 60 saniye bekleyin. Bir sonraki gözlem için koşulları yeniden denetleyin. Döngü veya otomatik tekrar kullanmayın. DONE durumunda durun. Kota tükenirse kalan gözlemleri erteleyin.
7. UNCERTAIN, RESERVED veya belirsiz hatada gönderimi durdurun. Eski sürecin bittiği, kullanım, ücret ve güncel kota doğrulanamadıkça ilerlemeyin. En az 120 saniye sonra yalnız bu koşullar sağlanırsa tek gönderim komutunun sonunda next yerine reconcile kullanın. FREE ve kota adımından sonra CLOSE kaydı tüketilmiş sayarak kapatır. İade veya aynı gözlemi yeniden gönderme yoktur.
8. Aşağıdaki komut ağsızdır. Sonuçlar .data/pilot-export altında observations.csv ve metrics.csv dosyalarına yazılır. Yerel sayaç, ham yanıt veya özel eşleme dosyalarını paylaşmayın. offline komutu ayrı .data/pilot-offline dizininde yalnız başlangıç planını üretir.

```sh
PYTHONPATH=. .venv/bin/python tests/pilot.py export
```

## İlgili gereksinimler ve kararlar

[RTM](../03-requirements/requirements-traceability-matrix.md#aşama-09-grup-3-test-izleri), [ADR-003](../adr/ADR-003-ai-and-rag-approach.md) ve [başarı ölçütleri](../03-requirements/project-success-criteria.md).

## Doğrulama kriterleri

280 backend ve 29 frontend testi geçti. Başarısız, atlanan ve engellenen otomatik test yok. İlk TypeScript denetimi alan türünü daraltamadı. Tür kontrolü düzeltildi ve üretim derlemesi geçti. [Form](../../frontend/src/AnalysisForm.tsx) önceden zamanlanan odak çağrısını React etkin alanı işledikten sonra useLayoutEffect ile yapıyor. [Regresyon testi](../../frontend/tests/api.test.ts) ve 1280 piksel tarayıcıda üç bozuk JSON gönderimiyle manifest odağı ve aria-invalid=true doğrulandı.

SUC-001 tam 39 vaka açık. SUC-002 15/15. SUC-003 yanlış izin 0/14. SUC-004 %100, SUC-005 ≥%95, SUC-006 ≥%90 hedefleri açık. SUC-007 çekirdek 1.193/1.254 (%95,14), geniş 1.329/1.397 (%95,13) ile %80 hedefini geçti.

## Sınırlılıklar

Canlı yürütüm, insan değerlendirmesi, hesap ve maliyet teyidi, tam sistem kabulü, fiziksel cihaz ve ekran okuyucu doğrulamaları açık. Yerel sayaç, harici hesap işlemlerini veya dosyanın dışarıdan silinmesini denetleyemez. Deney kodu varsayılan web uygulamasından erişilemez.

## Kaynakça

[Grup 2](group-two-evaluation.md), [Google kota açıklaması](https://ai.google.dev/gemini-api/docs/rate-limits), [deney testleri](../../backend/tests/test_pilot.py), [ölçüm ve form üretimi](../../backend/tests/pilot_report.py).

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Görev |
|---|---|---|---|
| 0.1 | 2026-12-17 | Çevrimdışı ölçüm, gönderim kontrolleri ve inceleme paketi hazırlandı. | TST-007–009 |
| 0.2 | 2026-12-18 | Vaka önerileri, etiketsiz form, sayaç denetimi ve kullanıcı kota gözlemi eklendi. | TST-007–009 |
| 0.3 | 2026-12-18 | Keşifsel v2, kullanıcı ön kontrolü, 30 gönderim sınırı ve ön ölçümler kaydedildi. | TST-008–009 |
