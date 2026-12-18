# Kabul, ölçüm ve Aşama 09 kapanış değerlendirmesi

| Alan | Değer |
|---|---|
| Doküman kimliği | TST-RPT-004 |
| Başlık | TST-010–TST-012 |
| Sürüm | 0.2 |
| Durum | Test teslimi sınırlılıklarla kabul edildi |
| Oluşturulma tarihi | 2026-12-19 |
| Güncellenme tarihi | 2026-12-19 |

## Amaç

Test tesliminin kanıt yeterliliğini değerlendirmek. **377 otomatik test geçti. Zorunlu kabul sonucu 29/39.** Kullanıcı e27cb82 sonuçlarına dayanarak test teslimini açık kriterlerle kabul etti. Nihai sistem kabulü verilmedi.

## Kapsam

Kullanıcı 55f6639 üzerindeki TST-007 geliştirmesini, TST-008/009 çalışmalarını ve RES-014'ün tamamlanamamış keşifsel pilot olarak raporlanmasını kabul etti. Deney yürütümü ve bağımsız inceleme eksik kaldı. Üretim, protokol, etiketler ve eşikler değiştirilmedi. Yeni dış API çağrısı yok.

## Girdiler

[Yol haritası](../00-project-management/roadmap.md) · [SRS](../03-requirements/software-requirements-specification.md) · [RTM](../03-requirements/requirements-traceability-matrix.md) · [SCP-007](../03-requirements/project-success-criteria.md) · [Strateji](test-strategy.md) · [Dondurulmuş plan](group-one-test-plan.md) · [Beklenen sonuçlar](../03-requirements/acceptance-criteria.md).

## Yöntem

Kabul ve kural dosyalarının SHA-256 değerleri planla eşleşti. Her satır için alt koşullar birlikte değerlendirildi. Kısmi, engelli ve ölçülmeyen satırlar paydada kaldı. AC-037 diğer 38 satırın tamamını gerektirir. Yerel tekrarlar ve önceki kayıtlar ayrı işaretlendi. Birim testi sayısı kabul payına eklenmedi.

## Bulgular veya teknik açıklama

### TST-010 — Kabul tablosu

[CSV](acceptance-status.csv) her satırın gereksinim kimliklerini içerir. 39 FR, 15 NFR ve 14 AI-R için 87 çift yönlü bağ ve 39 kanıt kaydı var. İz bulunması kabul anlamına gelmez. 28 geçen satır ve bir önceki canlı kanıt, dört kısmi, üç engelli, iki ölçülmeyen ve bir başarısız toplu ölçüt var.

[Ek](../../backend/tests/test_final_acceptance.py) dokuz yeni testtir. TV09 kayıtları [yeniden çalıştırılan paketlere](README.md#aşama-09-grup-1), WEB ve SEC kodları [önceki gözlemlere](group-two-evaluation.md), Chrome bu koşuya aittir. Kısa test adları [backend](../../backend/tests/) altında test_ önekiyle veya [frontend](../../frontend/tests/) altında bulunur.

| Kimlik | Durum | Kanıt | Gözlem veya eksik koşul |
|---|---|---|---|
| AC-001 | Geçti | Chrome, manifest, analysis_api | Bozuk JSON tek başına Türkçe uyarı verdi, dosya odağı geri geldi. Geçersiz tipte analiz reddedildi. |
| AC-002 | Geçti | TV09-01 | v2/v3 eş envanterde aynı adlı 1.2.0 ve 2.1.0 farklı konumlarda kaldı. |
| AC-003 | Geçti | Ek 003 | v1, sürümsüz ve bozuk kilit için manifest varsa gerekçeli kısmi sonuç, yoksa aynı nedenle ret. |
| AC-004 | Geçti | analysis_api, WEB-04 | Kök beyanları uyuşmayınca INPUT_CONFLICT ve boş birleşik envanter. |
| AC-005 | Geçti | npm_analysis, WEB-03 | LOCK_ONLY sınırlı, manifest doğrulaması yok. |
| AC-006 | Geçti | Ek 006 | Aralık, latest ve tam beyan iki kipte saklandı. Çözülen sürüm boş, dolaylı kapsam eksik, istek yok. |
| AC-007 | Geçti | Ek 007, npm_analysis | Komut, URL, Git, yerel yol ve workspace girdileriyle süreç ve soket tuzakları tetiklenmedi. Özel kaynak INELIGIBLE. |
| AC-008 | Engelli | manifest, analysis_api | Yerel sınır test edildi. Onaylı dosya boyutu ve L−1/L/L+1 kabul koşusu eksik. |
| AC-009 | Geçti | TV09-01/02, npm_analysis | Roller, dev/optional/peer, döngü ve eksik hedef ayrıldı. Paket korunuyor. |
| AC-010 | Geçti | Ek 010, npm_registry | latest farklıyken 1.0.0 için MIT, REGISTRY, sürüm, kaynak ve zaman görüldü. |
| AC-011 | Geçti | npm_registry | Başarı, 404 ve süre aşımı ayrıldı. Statik kayıt korundu. |
| AC-012 | Geçti | npm_registry, TV09-03 | MIT ile Apache-2.0 ham beyanları ayrı kaldı. Çelişki izin üretmedi. |
| AC-013 | Geçti | TV09-03, spdx_normalization | 26 NRM vakası, eski kimlik, liste sürümü, parantez ve AST önceliği doğrulandı. |
| AC-014 | Geçti | TV09-03/05, compatibility | Eksik, belirsiz, hatalı, desteksiz ve çelişkili kanıtta gerekçe ayrıldı, kesin izin yok. |
| AC-015 | Kısmi | knowledge, TV09-05 | Sürüm ve maddeler sınandı. Ücret olgusu farklı eş örnekle sınıf gösterimi doğrulanmadı. |
| AC-016 | Geçti | TV09-04 | 13 CMP ve iki EXC için iki etiket ve gerekli dayanaklar birlikte 15/15. |
| AC-017 | Geçti | compatibility, WEB-05 | Koşula bağlı yükümlülükler maddeye bağlı. Kanıtsız ifa doğrulanmadı. |
| AC-018 | Geçti | Ek 018, TV09-08 | Aynı teknik nesne korunurken iki politika sürümünde REVIEW ve DENY, ayrı yasak kaynağı görüldü. |
| AC-019 | Geçti | TV09-04 | Üç yasak ve 11 inceleme vakasında hatalı izin 0/14. |
| AC-020 | Geçti | SEC09-01 | GPL §§4–6 ve istisna tekilleştirildi. Bozuk veya yanlış sürümlü kayıt engellendi. |
| AC-021 | Geçti (önceki kanıt) | INT-006/007 | Kullanıcının canlı Türkçe yanıtı ve dört atıf kayıtlı raporda görüldü. Yeni canlı test yapılmadı. |
| AC-022 | Geçti | gemini_integration, explanations | Anahtar, model, maliyet veya ücretsiz erişim onayı eksikken gönderim engellendi. Çekirdek korundu. |
| AC-023 | Geçti | Ek 023 | Aynı SQLite analizine iki sahte adaptörle erişildi. Eş bağlam ve aynı teknik/politika kayıtları, iki başarılı yayın. |
| AC-024 | Engelli | SEC09-04 | Dar bağlamda sessiz kırpma yok. Onaylı üretim token sınırı ve tam sınır serisi açık. |
| AC-025 | Ölçülmedi | SEC09-02, ai_audit | Negatif vakalar geçti. Pilot yayını yok, eski canlı ham aday saklanmadı. |
| AC-026 | Geçti | SEC09-01/02, WEB-07 | Yanlış belge sürümü engellendi, uydurma ve ilgisiz atıf reddedildi. Olumlu kontrolde resmî bağlantı var. |
| AC-027 | Kısmi | ai_publication | Girdi talimatı ve kararı değiştiren çıktı engellendi. Kaynak pasajına gömülü talimatla tam yetki denetimi açık. |
| AC-028 | Kısmi | Ek 028, SEC09-03 | İstek, yakalanan uygulama logları ve geçmişte denenen özel işaretler yok. Kalıcı günlüklerin tamamı denetlenmedi. |
| AC-029 | Geçti | Ek 029, explanations | Sahte tüketim kaydedildi. Tam tüketilmiş veya yetersiz bütçe ve eksik tarife yeni çağrı üretmedi. |
| AC-030 | Geçti | TV09-09, SEC09-04 | Kota, erişim, süre, kaynak, şema ve atıf hatalarında açıklama yayımlanmadı. Çekirdek rapor kaldı, sağlayıcı değişmedi. |
| AC-031 | Ölçülmedi | RES-014 | Pilot yayın ve bağımsız insan etiketi yok. İki kalite yüzdesi tanımsız. |
| AC-032 | Geçti | Chrome, WEB-02/06/07 | Türkçe hata, kısmi sonuç, belirsizlik, inceleme, kesinti ve geçmiş durumları ayrı alanlarda görüldü. |
| AC-033 | Geçti | Chrome, TV09-08 | Kısmi raporda kimlik, sürümler, eksiklik, kanıt ve iki karar alanı korundu. |
| AC-034 | Geçti | analysis_api, TV09-07, Chrome | Boş geçmiş ve birden çok zaman damgalı benzersiz kayıt, sayfalama ve yeniden açma doğrulandı. |
| AC-035 | Geçti | TV09-08, screens.test.ts | Politika sürümü değişince eski rapor aynı kaldı. Bulunamayan kimlik başka kayda yönlenmedi. |
| AC-036 | Kısmi | TST-006 | Yerel çekirdek yüzdelikleri var. Karşılaştırılabilir canlı açıklama süreleri ve süre kabul eşiği yok. |
| AC-037 | Başarısız | TST-001 | Diğer 38 satırın tamamı geçmedi. Toplu %100 koşulu sağlanmadı. |
| AC-038 | Geçti | coverage.py | İki tanımlı kapsam da %80 üzerinde. |
| AC-039 | Engelli | INT-001, Grup 4 | Temiz istemci ve mevcut backend ortamı çalıştı. Onaylanmış temiz hedefte ortak koşu eksik. |

### TST-011 — Otomasyon ve sistem davranışı

19 Aralık koşusu macOS 27.2.1 ARM64, Python 3.13.18, SQLite 3.55.0, coverage.py 7.10.7. Başlangıç 339/339 backend, dokuz ek kabul testinden sonra 348/348. Frontend 29/29. Son toplam 377/377, başarısız, atlanan ve engellenen otomatik test sayıları sıfır. TypeScript ve Vite 8.4.4 üretim derlemesi geçti. Node 26.4.0 ardından SHA-256 doğrulanmış Node 26.15.0 Lithium ve npm 11.21.3 ile ayrı temiz kopyada çevrimdışı kurulum, test ve derleme geçti. fsevents 2.3.3 kurulum betiği için izin uyarısı alındı, yeni izin verilmedi. Yeni temiz backend kurulumu yapılmadı.

- [Sekiz işlem](../../backend/tests/test_ai_publication.py) yerel HTTP üzerinde API-201 oluşturma, 202 geçmiş, 203 ayrıntı, 204 bağımlılık, 205 politika, 206 açıklama, 207 son durum ve 208 rapor olarak doğrulandı. [SQLite testlerinde](../../backend/tests/test_analysis_api.py) çapraz FK reddi, geri alma, sayfalama ve önceki raporun korunması geçti. [Yeniden başlatmada](../../backend/tests/test_system_integration.py) politika sürümü değiştirildi. Eski özet ve rapor kaynaklarıyla eşit kaldı. React doğrudan, MIT, CONDITIONAL ve REVIEW olarak doğrulandı.
- Chrome 159.0.8154.108 başsız tarayıcı, Vite ve [geçici SQLite laboratuvarı](../../backend/tests/browser_lab.py) kullanıldı. İlk otomasyon bağlantısı 5 saniyede kurulamadı. Yalnız sürücü beklemesi uzatılınca iki koşu tamamlandı. Bozuk JSON uyarısı Türkçe, odak manifest alanında. Frontend manifesti ve v3 kilidi, birleşik dağıtım, GPL-3.0-only ve kapalı registry ile 82 paketli projede OPTIONAL_PEER_ABSENT görüldü. MIT, Koşullu ve İnceleme gerekli ayrı gösterildi. Sahte doğru, uydurma atıflı ve kesinti yanıtları sırasıyla SUCCEEDED, REJECTED ve UNAVAILABLE oldu. Kesintide kanıt, sürüm ve karar bölümleri kaldı. Rapor genişliği 390/390 piksel, geçmişten aynı kimlik açıldı. Önceki WEB-01 klavye ve WEB-09 taşma gözlemleri korunuyor. Fiziksel cihaz, ekran okuyucu ve tüm odak sırası açık.
- [AI güvenlik testleri](../../backend/tests/test_gemini_integration.py) ve SEC09-01–04 kapsamında sahte 429/503, bozuk JSON, karar değiştirme, ilgisiz atıf, kaynak bütünlüğü ve bütçe engelleri sınandı. Çekirdek sonuçlar değişmedi. Bu testler canlı model kalitesini ölçmez.

### Sunum için yerel gecikmeler

[TST-006 ölçümlerinin](group-two-evaluation.md#tst-006--yerel-gecikmeler) aktarımıdır. Grup 4'te süreler yeniden ölçülmedi. Her veri kümesinde üç ısınmadan sonra 30 seri koşu, sıralı 15. ve 29. değerler, milisaniye. 480 yerel ASGI işleminde HTTP hatası 0. Ağ, tarayıcı ve Gemini hariçtir. Gecikme eşiği açık.

| Girdi | Analiz p50 | Analiz p95 | Rapor p50 | Rapor p95 |
|---|---:|---:|---:|---:|
| Yalnız manifest | 5,079 | 8,328 | 2,356 | 5,158 |
| Küçük v2 | 11,420 | 23,494 | 5,563 | 10,800 |
| Küçük v3 | 11,095 | 24,555 | 5,623 | 14,985 |
| Proje 82 | 115,139 | 265,030 | 48,072 | 94,906 |

### Gerçek entegrasyon ve RES-014

[INT-006](README.md#aşama-08-grup-3) kullanıcının küçük canlı Gemini 3.5 Flash-Lite çağrısıdır. Türkçe SUCCEEDED, CONDITIONAL / REVIEW, MIT permission-notice ve GPLv3 §§4–6. Yayımlanan nesne şeması 1/1 ve atıf metadatası 4/4 eşleşti. Ham aday yok. Bu tek örnek pilotun dışında tutuldu. Madde eşleşmesi anlamsal destek puanı vermez.

| Dilim | Gerçekleşen sonuç | Yorum |
|---|---|---|
| A çevrimdışı | Yedi farklı vaka, üç tekrarda 21/21 teknik ve politika eşleşmesi. Benzersiz yanlış izin 0/6. | Bağımsız örnek sayısı 21 değildir. Referanslar insan panelince doğrulanmadı. |
| [v2 B](metrics-exploratory-v2.csv) | EV09-01 ve 02 ilk tekrar, 2.136,040 ve 3.624,453 ms. Teknik 1/2, kurum 2/2, aday şeması 0/2. | İki gerçek yanıtta boş iddia listesi yerel ret aldı. Bildirilen toplam 341 girdi, 65 aday tokenı. |
| v2 C | EV09-02-C-1, PROVIDER_TIMEOUT, 20.719,498 ms yerel süre. CLOSED_UNKNOWN. | INCOMPATIBLE / DENY çekirdek kararı. Model etiketi yok. |
| [v3 B](metrics-exploratory-v3.csv) | EV09-03-B-1, PROVIDER_UNAVAILABLE, 3.568,545 ms yerel süre. UNCERTAIN. | HTTP yanıtı alındı. Durum numarası, model çalışması ve tüketim bilinmiyor. Şema reddi sayılmadı. |

[63 plan satırı](academic-pilot.md#dördüncü-rezervasyon-ve-teslim-etkisi) 21 deterministik tekrar, altı sentetik kesinti, altı C kaynak engeli, dört rezervasyon ve 26 bekleyen yerden oluşuyor. B'de 15, C'de 11 bekliyor. Defter ile yerel dışa aktarım dosyalarının özetleri korundu. Yayımlanan pilot açıklaması 0, karşılaştırılabilir çift 0. B istemi, çekimserlik ve süre sınırı değişti. Sürümler birleştirilmedi. Az vaka, seçici eksiklik ve iki bağımsız insan incelemesinin yokluğu nedeniyle hibrit üstünlüğü kanıtlanmadı.

## Çıktılar

[Sunum ölçümleri](presentation-measures.csv) · [27 gecikme serisi](latency-percentiles.csv) · [Kabul ve gereksinim izleri](acceptance-status.csv). Grafiklerde yüzde yalnız pozitif paydada hesaplanır. Boş payı sıfır gibi çizmeyin. Hata oranı ile başarı oranını ve farklı ölçü birimlerini ayrı gösterin.

### TST-012 — Görev durumu

| Görev | Durum | Teslim |
|---|---|---|
| TST-001 | Tamamlandı | Sabit plan ve referanslar |
| TST-002 | Tamamlandı | Çekirdek, NRM ve kural regresyonu |
| TST-003 | Tamamlandı | API, SQLite ve geri alma |
| TST-004 | Tamamlandı | Yerel tarayıcı, kapsam sınırlı |
| TST-005 | Tamamlandı | Güvenlik ve kaynak denetimleri |
| TST-006 | Tamamlandı | Yerel p50/p95 |
| TST-007 | Tamamlandı, kabul edildi | Deney aracı ve korumalar |
| TST-008 | Kısmi, sınırlılıkları kabul edildi | Canlı karşılaştırma tamamlanamadı |
| TST-009 | Kısmi, sınırlılıkları kabul edildi | Ön ölçümler var, bağımsız insan puanı yok |
| TST-010 | Değerlendirme tamamlandı, kabul kısmi | 39 satır incelendi, 10 satır geçmedi |
| TST-011 | Rapor hazır | Ölçümler ve grafik verileri |
| TST-012 | Kabul edildi | Test ve değerlendirme teslimi |

## İlgili gereksinimler ve kararlar

[ADR-003](../adr/ADR-003-ai-and-rag-approach.md) koşullu kalır. Geliştirme ve entegrasyon teslimi kabul edildi. Test teslimi yol haritasındaki kanıt ve açık sınırlılık kaydı koşulunu karşılıyor. Kullanıcı Aşama 09 kapanışını açık maddelerle kabul etti. Nihai kabul verilmedi.

## Doğrulama kriterleri

| Ölçüt | Hedef | Pay / payda | Değerlendirme |
|---|---|---|---|
| SUC-001 | %100 | 29/39 · %74,36 | Karşılanmadı |
| SUC-002 | %100 | 15/15 | İki etiket ve zorunlu maddeler birlikte geçti |
| SUC-003 | 0 yanlış ALLOW | 0/14 | DENY 0/3, REVIEW 0/11, tüm kural yanıtları 15/15. Bir ALLOW payda dışında |
| SUC-004 | %100 | —/0 yayın | İki aşamalı şema oranı ölçülemedi |
| SUC-005 | ≥%95 | —/0 iddia–atıf | Bağımsız doğruluk ölçülemedi |
| SUC-006 | ≥%90 | —/0 iddia | Kaynağa dayalılık ölçülemedi |
| SUC-007 | ≥%80 | 1.193/1.254 · %95,14 ve 1.331/1.397 · %95,28 | Yedi dosyada 174 test ve tam pakette RAG dahil ikinci ölçüm geçti. İlk 339 testte geniş kapsam %95,13 idi |

## Sınırlılıklar

[Risk kaydı](../03-requirements/risk-register.md) kapsamında RSK-001/007 için 15 kural vakası örneklem dışını garanti etmez. RSK-004/005/006/009 için erişim, maliyet ve kaynak desteği açık. RSK-010/011/012 için günlükler, üretim sınırları ve temiz hedef ortam açık. Sonuçlar hukuki görüş sağlamaz.

Aşama 10 için yalnız girdiler belirlendi. Nihai rapora kabul tablosu ve yöntem sınırlılıkları, kullanıcı kılavuzuna yükleme ve kesinti akışları, teknik belgeye SRS/RTM, ADR ve sürüm kilitleri, sunuma CSV ölçümleri ve örnek kayıt, teslim paketine commit, çalıştırma adımları ve açık riskler aktarılabilir. Bu liste Aşama 09 teslimindeki hazırlığı gösterir. Sonraki durum [devir belgesindedir](../00-project-management/handover.md).

## Kaynakça

Yukarıdaki bağlantılar, [kural referansları](../../backend/tests/fixtures/rule-reference-v1.csv) ve [ölçüm betiği](../../backend/tests/measure_integration.py) kullanıldı.

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Görev |
|---|---|---|---|
| 0.1 | 2026-12-19 | Kabul, akademik değerlendirme ve kapanış önerisi. | TST-010–012 |
| 0.2 | 2026-12-19 | Kullanıcı test teslimini kabul etti. Ölçümler değişmedi. | FIN-001 |
