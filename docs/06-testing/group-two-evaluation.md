# Uçtan uca doğrulama, AI güvenliği ve performans

| Alan | Değer |
|---|---|
| Doküman kimliği | TST-RPT-002 |
| Başlık | Aşama 09 Grup 2 değerlendirmesi |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-17 |
| Güncellenme tarihi | 2026-12-17 |

## Amaç

TST-004–006 kapsamında bütünleşik kullanıcı akışını, açıklama güvenliğini ve yerel gecikmeyi doğrulamak, RES-014 deneyinin yürütüm koşullarını belirlemek.

## Kapsam

[Grup 1 planı](group-one-test-plan.md) ve [strateji](test-strategy.md) korunur. Bu koşu bir kabul oturumu veya bağımsız kalite deneyi değildir. Üretim kodu ve çağrı sınırları değişmedi.

## Girdiler

Başlangıç commit'i `8e8ed3e`. macOS 27.2.1 ARM64, Python 3.13.18, SQLite 3.55.0, Node.js 26.15.0 ve Vite 8.4.4. [Gerçek manifest](../../frontend/package.json), [kilit](../../frontend/package-lock.json), [test girdileri](../../backend/tests/fixtures/) ve sentetik belgeler kullanıldı. Registry kapalı. AI için yalnız test sağlayıcısı kullanıldı.

## Yöntem

[Ayrı tarayıcı ortamı](../../backend/tests/browser_lab.py) yerel FastAPI ile geçici SQLite kullanır. React üretim derlemesi 4189 üzerinden 8019'a bağlandı. Kesinti için 4190 önizlemesi erişilemeyen yerel hedefe bağlandı. 11 geçmiş kaydı ile bir politika örneği önceden oluşturuldu. Geçici veritabanları yalnız ağsız testler içindir. Canlı kota sayacı kullanılmadı veya sıfırlanmadı.

## Bulgular veya teknik açıklama

### TST-004 — Tarayıcı kanıtları

| İz | Girdi ve beklenen davranış | Gözlem |
|---|---|---|
| WEB-01 | Kontrol panelinden geçmişe geç, ikinci sayfadan kaydı aç | API bağlı, son kayıtlar göründü. Enter ile Sonraki, Sayfa 2, başlık odağı ve history-0 ayrıntıları doğrulandı. |
| WEB-02 | Dosyasız form, yalnız açılış süslü parantezi içeren package.json, yalnız lockfileVersion 1 içeren kilit | Üçü de Türkçe uyarıyla reddedildi. Boş form ve v1 odağı dosya girdisindeydi. Bozuk JSON için ilk masaüstü seçiminde odak BODY üzerinde kaldı, 390 pikselde doğrudan dosya girdisiyle tekrarda INPUT oldu. Masaüstü odağı için yeniden doğrulama açık. |
| WEB-03 | Test manifesti ve kilidi ayrı ayrı | example-app yalnız manifest, locked-example yalnız kilit olarak kısmi gösterildi. |
| WEB-04 | Test manifesti + frontend kilidi | ROOT_DECLARATION_MISMATCH, birleşik envanter boş, açıklama BLOCKED / SOURCE_UNAVAILABLE. Aynı test klasöründeki iki dosya da eşleşmedi. Bu çift olumlu örnek sayılmadı. |
| WEB-05 | İki frontend dosyası, GPL-3.0-only, birleşik çalışma ve dağıtım | 82 paket, OPTIONAL_PEER_ABSENT. İlk sayfada react araması sonuç vermedi. Doğrudan @types/react-dom ve dolaylı @oxc-project/types görüldü. Açılan MIT kanıtı permission-notice, GPL madde 5 ve 6 bağlantılarını içerdi. |
| WEB-06 | Önceden hazırlanan üç paketli kayıtta politika sekmesi | approved koşullu/izin, restricted uyumsuz/ret, missing belirsiz/inceleme. Ek ifa kanıtı ve ayrı izin yokluğu test hazırlığında gerçek karar motoruna verildi. Form bu ek olguları toplamıyor. |
| WEB-07 | WEB-05 üzerinde sırayla sahte doğru yanıt, uydurma atıf ve kesinti | SUCCEEDED ekranında 66 koşullu, 16 belirsiz, 82 inceleme. REJECTED / INVALID_CITATION ve UNAVAILABLE / PROVIDER_TIMEOUT sonrasında geçersiz metin gösterilmedi. Raporda sürümler ve üç çekirdek bölüm korunmuştu. PENDING kalıcılığı otomatik testtedir. |
| WEB-08 | API bağlantısı olmayan geçmiş | API çevrimdışı, geçmiş alınamadı ve Yeniden dene görüldü. Boş liste sanılmadı. |
| WEB-09 | 1280 piksel masaüstü ve 390 × 844 tarayıcı görünümü | Panel ve bağımlılık sayfası 1280, mobil form, ayrıntı, AI, rapor ve geçmiş 390 piksel belge genişliği verdi. Yatay sayfa taşması gözlenmedi. İkinci sayfada mobil odak H2 oldu. |

İlk dosya seçiminde otomasyonun etiket üzerinden yüklemesi gecikti. Devamında gerçek dosya girdisi kullanıldı. Fiziksel cihaz, ekran okuyucu, tüm klavye sırası ve piksel düzeyinde görsel kabul sınanmadı. Tarayıcı gözlemleri otomatik test toplamına eklenmedi.

### TST-005 — Güvenlik ve RAG

| İz | Beklenti ve kanıt | Sonuç |
|---|---|---|
| SEC09-01 | [Kaynak testi](../../backend/tests/test_ai_audit.py) ve [bütünlük](../../backend/tests/test_knowledge.py) | GPL-3.0-only v3.0 §6 ile §5 ve §4, Linux-syscall-note istisnasıyla birlikte dört tekil pasaj verdi. Yanlış belge sürümü ve eksik madde reddedildi. İstisnanın uygulanabilirliği ayrıca EXC-001/002 ile sınandı. |
| SEC09-02 | [Yayın](../../backend/tests/test_ai_publication.py) ve [adaptör](../../backend/tests/test_gemini_integration.py) | İlgisiz mevcut madde, sahte kimlik, doğru kimlikle desteksiz iddia, eksik atıf, bozuk dış ve iç JSON, ek alan, talimat enjeksiyonu ve karar dayatması engellendi. Değişen kaynak yeniden kontrolde reddedildi. |
| SEC09-03 | [Sağlayıcılar ve uzlaştırma](../../backend/tests/test_explanations.py) | Sahte OpenAI ve Gemini taşımasında kimlik bilgisi yalnız yetkili başlıkta kontrol edildi. Özel işaretler, yönlendirme ve yanıt gövdesi sızıntısı için negatif testler geçti. Frontend kaynaklarında ve derlemede sağlayıcı anahtar değişkeni bulunmadı. Tüm olası günlüklerin bağımsız denetimi açık. |
| SEC09-04 | Aynı paketlerde kesinti ve rezervasyon | 429, 503 ve zaman aşımı sahte. Dar bağlamda istek yok, rapor ve kararlar korundu. Belirsiz tüketim, terk edilen denemenin yinelenen kurtarılması, geç yanıtın yayınlanmaması ve atıf yazma hatasında geri alma sınandı. |

**SUC-004 denetim yöntemi.** [schema_v1](../../backend/tests/test_ai_audit.py) üretim doğrulayıcısını çağırmadan JSON çiftlerini, kapalı alanları, metinleri, dizi sınırlarını, tekil UUID biçimini ve yayın nesnesinin atıf alanlarını denetler. Aday ile yayımlanmış nesne farklı şemalardır. Sentetik olumlu ve olumsuz örneklerle yöntem sınandı. Asıl koşuda her yayımlanan denemenin bağımsız denetlenen adayını ve API-207 çıktısını deneme kimliğiyle eşleştir. Ham yanıt yalnız yetkili geçici bellekte kontrol edilsin. Eksik denetim başarı sayılmasın. İki denetimi geçen / tüm yayımlanan hedefi %100. Retler, yayın kapsamı ve erişilemeyenler ayrı sayılsın. Şema doğruluğu iddianın kaynak desteğini kanıtlamaz.

[INT-006](README.md#aşama-08-grup-3) kullanıcının geçmişte yaptığı tek canlı Gemini çağrısıdır. Bu grupta yeni canlı çağrı 0. Sahte yanıtlar, önceki kayıt ve bağımsız deney sonuçları birleştirilmedi.

### TST-006 — Yerel gecikmeler

[Ölçüm betiği](../../backend/tests/measure_integration.py) her veri kümesinde 3 ısınma ve 30 seri tekrar çalıştırdı. Satır sırasıyla tek geçici veritabanında, tek istemciyle, perf_counter_ns ve en yakın üst sıra yöntemi kullanıldı. Sıralı 30 değerin 15. ve 29. gözlemi p50 ve p95'tir. Değerler **p50 / p95 milisaniye** şeklindedir.

| Veri | API-201 analiz | API-203 ayrıntı | API-202 geçmiş | API-208 rapor | SQLite yazma | SQLite okuma | RAG bağlamı |
|---|---:|---:|---:|---:|---:|---:|---:|
| Yalnız manifest | 5,079 / 8,328 | 1,901 / 3,648 | 1,890 / 4,267 | 2,356 / 5,158 | 2,579 / 4,874 | 0,351 / 0,758 | Uygulanmaz |
| Küçük v2 | 11,420 / 23,494 | 3,493 / 7,501 | 3,140 / 8,719 | 5,563 / 10,800 | 4,279 / 12,179 | 0,507 / 0,916 | 3,913 / 7,404 |
| Küçük v3 | 11,095 / 24,555 | 3,325 / 8,680 | 3,516 / 11,622 | 5,623 / 14,985 | 4,470 / 15,521 | 0,488 / 1,016 | 4,066 / 12,629 |
| Proje 82 | 115,139 / 265,030 | 2,728 / 4,687 | 2,313 / 7,192 | 48,072 / 94,906 | 37,273 / 68,250 | 0,854 / 2,024 | 6,682 / 15,993 |

Küçük manifestte tek sample 1.0.0, kilitlerde MIT ve aynı sürüm kullanıldı. Gerçek projede 82 bağımlılık var. Dosyalar bellekten JSON olarak yeniden serileştirildi. API ölçümü HTTPX ASGI üzerinden FastAPI yanıtı tamamlanana kadardır. Ağ, tarayıcı ve canlı model süreleri hariçtir. Geçmiş ilk 10 kayıtla sınırlı. Yazma, API-201 içinde save_analysis hazırlığı ve commit dahil geçen süredir. Okuma, hazır bağlantıda ilgili bağımlılık satırlarını çekme süresidir. Bağlam ayrı çalıştırıldı, anlık görüntü, pasaj doğrulama ve istemi kapsar. Yalnız manifestte sürümlü kanıt olmadığından bağlam ölçülmedi. Süreler toplanmaz.

120 ölçülen analiz ve toplam 480 API isteğinde HTTP hatası 0, gözlenen zaman aşımı 0. Hiçbir örnek 5 saniyeyi aşmadı. Bu gözlem sayacı zorunlu zaman aşımı uygulamaz. ASGI ölçümü ağ kesintisi dayanıklılığını ölçmez. Isınma, veritabanı büyümesi, işletim sistemi önbelleği ve küçük örneklem sonuçları etkiler. Gecikme için kabul eşiği belirlenmedi.

### RES-014 — Onay bekleyen deney önerisi

[Mevcut yedi pilot](group-one-test-plan.md#res-014-deney-hazırlığı) ve üç tekrar korunur. 7 × 3 kol × 3 tekrar = 63 gözlem. B ve C için üst sınır 42 gönderim. Yalnız EV09-06 kesintisi her iki kolda yerel üretilirse en çok 36 gönderim kalır. Diğer engeller de sayıyı azaltabilir. Başarısız deneme sessizce yenilenmez.

1. 17 Aralık 2026 tarihinde incelenen [model kartı](https://ai.google.dev/gemini-api/docs/models/gemini-3.5-flash-lite) ücretsiz katmanı listeler. Gönderimden önce [AI Studio](https://aistudio.google.com/api-keys) proje eşleşmesini, [faturalandırma durumunu](https://ai.google.dev/gemini-api/docs/billing) ve [etkin limitleri](https://aistudio.google.com/rate-limit) kullanıcı kontrol eder. Model, katman, kontrol zamanı ve kalan RPM, girdi TPM, RPD ile diğer proje kullanımını sır içermeden kaydeder. [Google kotası](https://ai.google.dev/gemini-api/docs/rate-limits) proje bazlıdır. Günlük yenileme Pasifik saatinde gece yarısıdır. Hesabın güncel kalan kotası doğrulanmadı. Belirsiz veya ücretli erişimde gönderim yok.
2. Bugünkü [yerel koruma](../../backend/app/infrastructure/provider_configuration.py) kayan 24 saatte bir gönderimdir. 42 için ilk ve son arasında en az 41 gün, 36 için 35 gün gerekir. Kota ve yerel koruma ayrı uygulanır. Veritabanı veya anahtar değiştirerek aşılmaz.
3. **Yalnız açık onaydan sonra** ayrı, öntanımlı kapalı akademik çalıştırıcı önerilir. Normal web koruması aynı kalır. Tek proje ve tek kalıcı sayaçta süreli deney yetkisi, vaka/kol/tekrar tekilliği, tek eşzamanlı istek ve gönderimden önce atomik rezervasyon gerekir. Yerel sınır değişikliği model kullanan iki deney kolu için ortak olmalıdır. Gemini dışında otomatik geçiş, ücretli hesap, kota bölme ve otomatik tekrar yok. Yalnız sentetik, temizlenmiş alanlar ve izinli açık pasajlar gönderilir. B kolu karar ve RAG içeriğini görmez. C kolunda zorunlu kaynaklar kesilmez. Model çıktısı çekirdeğe yazılmaz.
4. Sıfır ücret, en çok 42 gönderim, çağrı başına en çok 24.000 toplam ve 4.096 çıktı rezervasyonu önerilir. 19.904 girdi üst tahminiyle toplam en çok 835.968 girdi ve 172.032 çıktı birimi ayrılır. Bunlar gerçek tüketim değildir. Kullanılabilir proje limitinden daha küçük sınır geçerli olur. Kota, maliyet, sürüm veya gizlilik belirsizliğinde dur. 429, zaman aşımı veya kesintide gönderimi say, durumu sakla ve deneyi durdur. Geçersiz içerik yayımlanmaz. Bağımsız inceleme olmadan tekrar başlatılmaz.
5. **Süre varsayımı.** Doğrulanmış kalan günlük bütçe D, dakika başına güvenli hız R = min(1, kalan RPM, aşağı yuvarlanmış kalan TPM / 19.904) olsun. R veya D sıfırsa beklenir. Kotalar yeterli ve yanıt 60 saniyeden kısa ise seri 42 çağrı yaklaşık 42 dakika, 36 çağrı yaklaşık 36 dakika sürer. Örneğin D=10 ise 42 çağrı en az beş günlük kota penceresine yayılır. Bu örnek gerçek proje kotası değildir. İnsan incelemesi, yenileme bekleme ve kesinti süreleri hariçtir. Tekrar azaltımı önerilmedi.
6. İki inceleyen, sistem çıktılarını görmeden her olguya teknik etiket, politika ve izinli lisans/sürüm/madde ile iddia desteği atar. Uyuşmazlığı üçüncü inceleyen gerekçelendirir. Çözümsüzler belirsiz kalır. Veri ve referans özetleri ölçümden önce dondurulur. Pilotlar nihai bağımsız örnek sayılmaz. Deneyde kol adları gizlenir. Her tekrarda aynı protokol ve sürüm izlenir. SUC-005 için destekli doğru çiftler / tüm iddia–atıf çiftleri, SUC-006 için destekli iddialar / tüm denetlenebilir iddialar hesaplanır. Atıfsız iddia ikinci paydaya girer. Sıfır payda ölçülemez. Tekrarlar yeni bağımsız vaka sayılmaz.

## Çıktılar

259 backend ve 28 frontend testi geçti. Başarısız, atlanan ve engellenen otomatik test sayıları sıfır. TypeScript ve üretim derlemesi başarılı. Tarayıcı gözlemleri ve performans tekrarları 287 sayısına eklenmedi.

```sh
(cd backend && .venv/bin/python -m pytest -q -W error tests)
(cd frontend && npm test && npm run typecheck && npm run build)
(cd backend && PYTHONPATH=. .venv/bin/python tests/measure_integration.py)
```

Tarayıcıyı tekrar sınamak için depo kökünden iki ayrı terminalde şu komutları çalıştırın. 5173 ve 8019 boş olmalıdır.

```sh
(cd backend && unset GEMINI_API_KEY OPENAI_API_KEY && PYTHONPATH=. .venv/bin/python tests/browser_lab.py)
```

```sh
cd frontend
unset GEMINI_API_KEY OPENAI_API_KEY
node --input-type=module -e "import {preview} from 'vite'; const url='http://127.0.0.1:8019'; (await preview({preview:{host:'127.0.0.1',port:5173,strictPort:true,proxy:{'/api/v1/':url,'/health':url}}})).printUrls()"
```

[Panelde](http://127.0.0.1:5173/) ilk kaydın politikasını inceleyin. İki frontend dosyasını yükleyin. GPL-3.0-only, birleşik çalışma ve dağıtım seçin. Registry kapalı kalmalı. Sahte sağlayıcının ilk üç gönderimi sırasıyla doğru yanıt, geçersiz atıf ve zaman aşımı üretir. Raporu ve geçmişi açın. İlk terminali durdurup geçmişi yenileyerek kesintiyi gözlemleyin.

## İlgili gereksinimler ve kararlar

[RTM](../03-requirements/requirements-traceability-matrix.md#aşama-09-grup-2-test-izleri) ve [ADR-003](../adr/ADR-003-ai-and-rag-approach.md). Sağlayıcı kararı koşullu, deney modu uygulanmadı.

## Doğrulama kriterleri

[SCP-007](../03-requirements/project-success-criteria.md) hedefleri korunur. SUC-001 tam 39 vaka açık. SUC-002 15/15, SUC-003 yanlış ALLOW 0/14. SUC-004 %100 bağımsız yayın denetimi, SUC-005 ≥%95 ve SUC-006 ≥%90 bağımsız kalite hedefleri açık. SUC-007 ≥%80 için son ölçüm Grup 1'de %95,14, geniş ölçüm %95,13. Grup 2 kapsamı yeniden ölçmedi.

## Sınırlılıklar

Tarayıcı odağı, nihai boyut ve performans eşikleri, temiz hedef ortam kabulü, kapsamlı güvenlik denetimi, gerçek proje kotası, bağımsız kalite ve nihai kabul açıktır. Aşama 09 kapanışı yapılmadı.

## Kaynakça

[RES-014](../01-domain-research/ai-evaluation-plan.md), [DES-010](../05-design/llm-and-rag-architecture-design.md), [DES-011](../05-design/ai-output-validation-and-security-design.md), [DES-012](../05-design/web-ui-prototype-design.md), [DES-013](../05-design/system-design-baseline.md).

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Görev |
|---|---|---|---|
| 0.1 | 2026-12-17 | Tarayıcı, güvenlik, süre ölçümü ve deney önerisi kaydedildi. | TST-004–006 |
