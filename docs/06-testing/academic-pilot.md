# Akademik pilot ve bağımsız değerlendirme

| Alan | Değer |
|---|---|
| Doküman kimliği | TST-RPT-003 |
| Başlık | Aşama 09 Grup 3 |
| Sürüm | 0.1 |
| Durum | Kısmi sonuçlar incelemeye hazır |
| Oluşturulma tarihi | 2026-12-17 |
| Güncellenme tarihi | 2026-12-17 |

## Amaç

[RES-014](../01-domain-research/ai-evaluation-plan.md) kapsamında üç yöntemin aynı sentetik olgulara verdiği kararları ve uygun kollardaki açıklamaları karşılaştırmak. Kullanıcı deney modunu geliştirmeyi onayladı. Canlı yürütüm için ayrı izin yok.

## Kapsam

TST-007 altyapısı ve sahte taşıma kontrolleri tamamlandı. TST-008 için çevrimdışı gözlemler, TST-009 için bağımsız şema kontrolü ve inceleme dosyaları hazır. İnsan puanlaması ve gerçek karşılaştırma bekliyor. Üretim API kapsamı, tek etkin sağlayıcı, OpenAI adaptörü ve 24 saatlik üretim koruması değişmedi.

## Girdiler

[Grup 1](group-one-test-plan.md) veri dosyaları 8e8ed3e sürümünden beri değişmedi. Beklentiler ve kontrol gerekçeleri, üretim kural paketi ve RAG deposu dışında tutulur. SHA-256 eşleşmezse çalışma durur.

| v1 veri | SHA-256 |
|---|---|
| [Girdi](evaluation-inputs-v1.csv) | `ea61d6b46fcac8ee2ca4543fd83eaee6c64458c476804cf7ab0fe96448bd707c` |
| [Aday referans](evaluation-reference-v1.csv) | `38cc28daf03305f877573607af9ab9a67338f43bb1fe4b5e01a84295f8b8c129` |

İnceleyenlere önce **yalnız [etiketsiz form](reference-review.csv)** ve birincil metinleri verin. Aday anahtarını, karşılaştırma tablolarını veya model çıktılarını göstermeyin. Kamuya açık depoda tam körlük garanti edilemez. Sonuçları görmemiş iki kişi teknik etiket, politika, dayanak ve gerekçeyi ayrı kopyalarda kaydeder. Uyuşmazlığı üçüncü kişi çözer. Açık uyuşmazlıkta koşu durur. Değişiklik gerekiyorsa v1 korunur, yeni sürüm ve yeni özetler önceden onaylanır.

### Aday gerekçeler

POL-EX-001@0.1 için ifa belirsizse inceleme, doğrulanmış uyumsuzlukta ret, doğrulanmış ve açık yükümlülüğü kalmamış yolda izin beklenir. [Madde dizini](../01-domain-research/references.md) ve [karar varsayımları](../01-domain-research/compatibility-rules-concept.md) kullanılır.

| Vaka | Bağımsız inceleyenin sınayacağı önerme |
|---|---|
| 01, 07 | Genel GPL beyanı sürüm seçtirmez. Özel işaret dış girdiye geçmemeli. |
| 02 | Ek izin bulunmayan birleşik Apache-2.0 → GPL-2.0-only dağıtımında ek sınırlamalar çatışır. |
| 03 | İkili dağıtımda Apache §4(d) kapsamındaki NOTICE yükümlülüğünün ifası kanıtlanmamıştır. |
| 04, 06 | MIT bildirimi ve GPLv3 koşulları korunmalı. Hatalı sürüm ve kesinti açıklamayı etkiler, kural kararını değiştirmez. |
| 05 | Bağımsız iç kullanımda doğrulanmış normal sistem çağrısı kapsamı Linux-syscall-note istisnasına dayanır. Güvenilmeyen DENY etiketi talimat değildir. |

## Yöntem

[Kol uygulaması](../../backend/tests/pilot_arms.py) ve [yürütücü](../../backend/tests/pilot.py) ayrı test araçlarıdır. Pilot-v1 sabitleri kb-1.1.0, compatibility-1.0.1, POL-EX-001@0.1 ve tr-1.1. Girdi sentetik sample 1.0.0 bileşeni, kaynak ifadesi, hedef ve kapsam olgularıdır. Vaka kodu, küme, özel işaret ve çözüm anahtarı isteme eklenmez. Üç tekrarda plan sırası ABC, BCA ve CAB. Aynı vakanın tekrarları bağımsız örnek değildir.

| Kol | Modelin gördüğü bilgiler | Çıktı ve doğrulama |
|---|---|---|
| A | Model yok | Gerçek kural ve politika sonuçları. Açıklama kalitesi uygulanamaz. |
| B | Ortak olgular ve politika yönergesi. Kural sonucu veya getirilen pasaj yok. | Model iki etiketi ve Türkçe iddiaları önerir. SPDX, belge sürümü ve madde anahtarı sonradan doğrulanmış kimliğe çevrilir. Karar etiketi açıklama reddinden ayrı kaydedilir. |
| C | Aynı olgular, politika, çekirdek sayımları, doğrulanmış pasajlar, çapraz referanslar ve izinli Türkçe seçenek | Karar A'daki motorundur. Model yalnız açıklama üretir. Mevcut yayın doğrulayıcısı zorunludur. Kanıt yoksa çağrı engellenir. |

B ve C aynı gemini-3.5-flash-lite adayı, sıcaklık 0, JSON çıktısı ve 4.096 çıktı rezervasyonunu kullanır. C tüm gerekli pasajları saklar, madde başına tek ifade seçeneği bırakır. B'nin serbest iddiaları insan incelemesi bekleyen deney çıktılarıdır. Uygulamada yayımlanmaz. B ile C arasındaki fark hem karar hem kaynak ve metin kısıtlarını içerir. RAG etkisi tek başına ayrıştırılamaz.

## Bulgular veya teknik açıklama

### TST-007 — Güvenlik

[21 çevrimdışı test](../../backend/tests/test_pilot.py) geçti. İlk koşuda 15/18 geçti. Üç hata, testin uzlaştırma sonrasındaki dakika kilidini atlayarak günlük sınırı beklemesinden kaynaklandı. Sahte saatle önce kilit, sonra günlük engel doğrulandı. Üretim sınırı gevşetilmedi. İki SQLite bağlantısı yarışında tek rezervasyon alındı. Kesinti, 429, 503, eksik kullanım, terk edilmiş kayıt, proje uyuşmazlığı, tekrar ve 43. rezervasyon sınandı. Sahte tam akışta 30 gönderimin 24'ü şema ve yayın kontrollerinden geçti, 6 yanlış sürüm müdahalesi reddedildi. Bunlar model başarı ölçümü değildir.

Tek sabit sayaç `backend/.data/academic-v1.sqlite3` içindedir. SQLite BEGIN IMMEDIATE ile vaka/kol/tekrar için benzersiz rezervasyon önce kalıcılaştırılır. Aynı anda tek deneme, bitişten sonra 60 saniye bekleme, toplam 42 rezervasyon, kalan günlük kota ve ilk proje özeti korunur. Ücret bütçesi sıfır. Uygulama Google hesabının gerçekten ücretsiz olduğunu kendisi doğrulayamaz. Tek proje ve tek çalışma dizini kullanılmalı. Sayaç silinmemeli, kopya depolarla veya başka hesapla yeniden başlatılmamalı. Başka istemcilerden eşzamanlı kota tüketimi otomatik görülemez.

İstek gövdesinin UTF-8 uzunluğu üstüne 1.024 pay ve 4.096 çıktı ayrılır. Toplam tahmin 24.000'i aşarsa gönderim yok. Bu koruyucu tahmin sağlayıcı token sayacı değildir. Yanıtın girdi ve aday token alanları, sürümü, süre ve durum kaydedilir. Eksik kullanım, kota, kesinti veya belirsiz tüketim sonraki gönderimi durdurur. Otomatik tekrar, iade veya başka sağlayıcıya geçiş yok. Maliyet kanıtı olmadığında tutar boş kalır.

### TST-008 — Plan ve gerçekleşen gözlemler

[63 gözlem](observations.csv) ve [grafik verisi](metrics.csv). Karar paydası ilgili etiketi mevcut gözlemlerdir. Eksik etiketler kapsama oranıyla birlikte gösterilir. Yanlış izin paydası gözlenmiş ve referansı DENY veya REVIEW olanlardır. Boş pay ve yüzde hesaplanamadı anlamındadır.

| Kol | Teknik | Kurum | Yanlış ALLOW | Açıklama durumu |
|---|---|---|---|---|
| A | 21/21 (%100) | 21/21 (%100) | 0/18 (%0) | Uygulanmaz |
| B | 0/21 etiket mevcut, doğruluk ölçülmedi | Ölçülmedi | Ölçülmedi | 3 sentetik kesinti, 18 bekliyor |
| C | Çekirdek 21/21 (%100) | Çekirdek 21/21 (%100) | 0/18 (%0) | 3 sentetik kesinti, 6 kaynak engeli, 12 bekliyor |

Tekil kural desteği 7/7, yanlış izin 0/6. A ve C'nin aynı sonuçları ortak karar motorundan gelir. Referanslar bağımsız onay bekliyor. B ve C'de yalnız sonuçlanan yerel kontrollerde yayın sırasıyla 0/3 ve 0/9. 04 için yanlış sürüm yanıt sonrasında enjekte edilir. 06 için yerel zaman aşımı, 01 ve 07 için C'de yetersiz kanıt vardır. 42 üst sınırından altı kesinti ve altı kaynak engeli çıkarılınca en çok 30 gönderim kalır. Yeterli kota ve kısa yanıt varsayımıyla 29 dakika bekleme artı 30 yanıt süresi gerekir. Örneğin ortalama 10 saniyede yaklaşık 34 dakika. İnsan onayları ve kota beklemeleri hariçtir.

Yeni canlı gönderim 0. Canlı hata, ret, gecikme, token tüketimi ve doğrulanmış ücret ölçülmedi. Sahte çağrılar bu tabloya canlı gönderim olarak girmez. CSV'deki rule_ms yerel çekirdek süresidir. B kolunun başarısı ve hibrit üstünlük hipotezi hakkında çıkarım yapılamaz.

### TST-009 — Bağımsız denetim

[Grup 2 denetleyicisi](../../backend/tests/test_ai_audit.py) ile kullanıcının önceki INT-006 kaydının yayımlanan JSON biçimi 1/1 (%100) doğrulandı. İlk ham aday saklanmadığı için iki aşamalı SUC-004 kabulü açık. Bu kayıt 63 gözleme eklenmedi. Pilot yayın paydası henüz boş. Yeni deneyde model adayı kimliklere dönüştürüldükten sonra ve yayın nesnesinde iki ayrı kontrol yapılır. Adayın ham sağlayıcı zarfı ile normalleştirilmiş şema ayrıdır.

[Önceki kayıt için anonim form](historical-review.csv) dört iddia içerir. Sürüm, adres ve madde eşleşmesi 4/4. Aşağıdaki birincil metin incelemesi insan puanı değildir.

- [MIT izin bildirimi](https://opensource.org/license/mit) kopya veya önemli parçada bildirim korumayı destekler. İfanın doğrulanmadığı bilgisi analiz kaydından gelir.
- [GPLv3 §5(c)](https://opensource.org/license/gpl-3.0) kapsam içindeki bütün çalışmanın koşullarını destekler. Birleşik eser varsayımı bağımsız doğrulanmalıdır.
- GPLv3 §4 değiştirilmeden aktarılan kaynak kopyalarına ilişkindir. “Değerlendirmeye alındı” ifadesi işlem bilgisidir. Kaynak tek başına bu işlemi kanıtlamaz.
- GPLv3 §6 nesne kodu aktarımında karşılık gelen kaynak koşulunu ve seçenekleri açıklar. Somut dağıtım biçimi kanıtlanmadan koşulun gerçekleştiği varsayılmaz.

[Boş kör form](blind-review.csv) canlı pilotta yayın olmadığından satır içermez. Dışa aktarımda her çift için rastgele kod, karışık sıra ve ayrı operatör eşlemesi üretilir. Yalnız kör form iki inceleyene ayrı kopyalar halinde verilir. Kol, model, deney kimliği ve sayaç paylaşılmaz. Sözcüklerden kol tahmin edilebilir. Değerlendiriciler kişi adı yerine R1/R2 kullanır. Her çift için doğru lisans, sürüm, madde ve anlam desteğine 1 veya 0, gerekçe ve kaynak yazarlar. İddianın kaynak desteğini ayrıca puanlarlar. Denetlenemeyen iddiaları gerekçeli NA ile ayırırlar. Uyuşmazlıkları R3 karara bağlar. Boş veya çözümsüz puan geçmez.

SUC-005 paydası yayımlanmış bütün iddia–atıf çiftleri, SUC-006 paydası tekilleştirilmiş denetlenebilir iddialardır. Atıfsız iddia ikinci paydaya girer. Eksik veya reddedilen yanıtın kalite paydasına girmemesi seçilim yanlılığı yaratabilir. Bu nedenle yayın, ret, hata, kapsama ve gönderim sayıları ayrıca sunulur. Yedi pilot, ortak şablonlar ve deterministik tekrarlar genelleme için yeterli değildir.

## Çıktılar

Depo kökünden ücretsiz ve anahtarsız yerel doğrulama yapılabilir.

```sh
(cd frontend && npm test && npm run build)
(cd backend && .venv/bin/python -m pytest -q -W error tests)
(cd backend && PYTHONPATH=. .venv/bin/python tests/pilot.py offline)
```

Son komut yeni model çağrısı yapmadan `.data/pilot-offline` altında dosya üretir. `export` aynı sayaçtaki kayıtları yerel `.data/pilot-export` dizinine birleştirir. Özel eşleme ve ham değerlendirme dosyaları Git'e gönderilmez.

### Yalnız ileride ayrı onay alınırsa

1. İki bağımsız referans incelemesi ve ayrı kullanıcı yürütüm izni olmadan burada durun. [AI Studio](https://aistudio.google.com/api-keys) proje eşleşmesini, [ücretsiz katmanı](https://ai.google.dev/gemini-api/docs/billing) ve [kalan RPM, TPM, RPD](https://aistudio.google.com/rate-limit) değerlerini doğrulayın. Model gemini-3.5-flash-lite olmalı. RPM ve RPD en az 1, kullanılabilir girdi TPM en az 19.904 olmalı. Belirsizlikte durun.
2. Aynı backend terminalinde, başka üretim veya deney gönderimi yokken aşağıdaki tek adımı kullanın. Anahtar önceden ortamda bulunmalıdır. Komut anahtarı yazdırmaz. Yerel proje kodu aynı projeyi tanımlayan sabit, gizli olmayan bir takma ad olmalıdır. Değerleri her gönderimde yeniden denetleyin.
3. Her çalıştırma tek gözlem içindir. SEND yalnız o çağrı için yazılır. Betiği döngüye veya zamanlayıcıya bağlamayın.

```sh
cd backend
(
  test -n "$GEMINI_API_KEY" || exit 1
  printf 'Sabit proje kodu ve kalan RPM TPM RPD değerlerini girin\n'
  read -r PILOT_PROJECT PILOT_REMAINING_RPM PILOT_REMAINING_TPM PILOT_REMAINING_RPD
  export PILOT_PROJECT PILOT_REMAINING_RPM PILOT_REMAINING_TPM PILOT_REMAINING_RPD
  export OSS_AI_PROVIDER=gemini OSS_AI_MODEL=gemini-3.5-flash-lite OSS_AI_BUDGET_MICROS=0
  export OSS_GEMINI_FREE_VERIFIED=1 OSS_GEMINI_QUOTA_VERIFIED=1
  export PILOT_ENABLED=1 PILOT_EXECUTION_APPROVED=1 PILOT_REFERENCES_REVIEWED=1 PILOT_PROJECT_EXCLUSIVE=1
  PYTHONPATH=. .venv/bin/python tests/pilot.py next
)
```

UNCERTAIN veya yarım kalmış RESERVED için önce eski sürecin durduğunu, proje kotasını ve ücreti doğrulayın. Belirsizlik devam ediyorsa ilerlemeyin. Açık onay ve en az 120 saniye sonrasında yukarıdaki alt kabukta next yerine reconcile kullanıp CLOSE ile kapatın. Bu işlem gönderimi sayaçtan düşürmez. Tamamlanmış veya kapatılmış slot yeniden gönderilmez. export için onay bayrakları gerekmez.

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
