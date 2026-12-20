# Değişiklik Günlüğü

Bu dosyada projedeki kayda değer değişiklikler izlenecektir. Sürümleme yaklaşımı teknoloji ve yayın stratejisi belirlendiğinde kesinleştirilecektir.

## [Unreleased]

### Documentation

- FIN-007–009 için [sunum](docs/09-final-report/presentation/project.pptx), [konuşma metni](docs/09-final-report/presentation/speaker-script.md), [teknik hazırlık](docs/09-final-report/presentation/technical-preparation.md) ve [demo](docs/09-final-report/presentation/demo.md) eklendi.
- FIN-004–006 kapsamında [Türkçe proje raporu](docs/09-final-report/academic-report.md), [ölçüm görselleri](docs/09-final-report/README.md) ve [İngilizce proje tanıtımı](README.md) hazırlandı. Test kabulü ve bilimsel sınırlılıklar korundu.

### Fixed

- Bozuk JSON gönderiminden sonra form yeniden etkinleştiğinde odak hatalı dosya alanına dönüyor.

- UI-010 ile dosya kaldırıldığında eski hata temizlenir ve odak dosya seçimine döner. Sayfa geçişlerinde odak yeni listenin başlığına taşınır. [Test kaydı](docs/06-testing/README.md#ui-010--16-aralık-2026).

### Added

- [Akademik pilot](docs/06-testing/academic-pilot.md) için çevrimdışı deney, ortak rezervasyon sayacı, ölçüm tabloları ve bağımsız inceleme formları eklendi. Canlı mod varsayılan olarak kapalı.

- TST-004–006 ile geçici tarayıcı ortamı, bağımsız şema denetimi, sürümlü RAG testi, yerel gecikme ölçümleri ve RES-014 önerisi eklendi. Canlı çağrı koruması değişmedi.

- TST-001–003 ile test planı, ayrı pilot veri ve referans kümesi, 14 yeni backend testi ve 39 kabul izi eklendi. Aşama 08 entegrasyon kabulü ve ADR-003 erişim düzeltmesi kaydedildi.

- INT-004–006 ile koşullu Gemini adaptörü, ücretsiz deneme kontrolü ve 17 çevrimdışı test eklendi. RAG, bağlam daraldığında madde metinlerini koruyarak yinelenen ifade seçeneklerini azaltır. Kullanıcının küçük örnekle gerçekleştirdiği canlı bağlantı daha sonra doğrulandı.

- INT-001–003 kapsamında Node 26 LTS yaması sabitlendi, SQLite yeniden başlatma ve gerçek npm entegrasyon testleri ile güvenli API hazırlık rehberi eklendi.

- UI-007–UI-009 ile doğrulanmış AI açıklaması ve kaynakları, sağlayıcıdan bağımsız rapor görünümü ve imleçli analiz geçmişi eklendi.

- UI-004–UI-006 kapsamında analiz özeti, kısmi kayıt nedenleri, bağımlılık ve lisans kanıtları ile kurum politikası görünümü eklendi.

- UI-001–UI-003 ile Türkçe kontrol paneli, son analizler, npm dosya ve kullanım bağlamı formu, REST bağlantısı ve frontend testleri eklendi.

- DEV-013–DEV-015 kapsamında Türkçe açıklama seçenekleri, Pydantic ve madde denetimleri, yerel HTTP güvenlik testleri ve çekirdek kapsam ölçümü eklendi.

- DEV-010–DEV-012 kapsamında atomik SQLite analiz ve rapor kaydı, sekiz REST ucu, bütçe kontrollü LLM portu ve sürümlü metadata erişimi eklendi.
- DEV-007–DEV-009 için kaynaklı lisans bilgi tabanı, sürümlü teknik uyumluluk ve ayrı kurum politikası değerlendiricisi eklendi.
- DEV-004–DEV-006 kapsamında tam sürüm npm Registry erişimi, SPDX v3.29.0 kataloğu ve SPDX 3.0.1 ayrıştırıcısı eklendi.
- DEV-001–DEV-003 için yalıtılmış FastAPI backend, statik npm manifest/v2–v3 lockfile analizi, BFS, testler ve sabit wheel sürümleri eklendi.
- DES-010–DES-013 için LLM/RAG, AI çıktı güvenliği, Türkçe web prototipi, test stratejisi ve Aşama 05 taban çizgisi eklendi.
- DES-007–DES-009 için SPDX ayrıştırma, sürümlü lisans bilgi tabanı ve teknik uyumluluk ile kurum politikası tasarımları eklendi.
- DES-004–DES-006 için SQLite modeli, veri sözlüğü, REST uç sözleşmeleri ve statik npm bağımlılık algoritması eklendi.
- DES-001–DES-003 için sistem mimarisi, modüler katman tasarımı ve altı UML/süreç görünümü eklendi.
- REQ-007–REQ-009 için kabul kriterleri, izlenebilirlik matrisi ve yazılım gereksinimleri belirtimi eklendi.
- REQ-004–REQ-006 için fonksiyonel olmayan gereksinimler, AI gereksinimleri, kullanım senaryoları ve kullanıcı hikâyeleri eklendi.
- REQ-001–REQ-003 için paydaş analizi, gereksinim türetme kaydı ve 39 fonksiyonel gereksinim eklendi.
- SCP-007–SCP-009 için risk kaydı, başarı hedefleri, 28 teknoloji öğrenme kartı ve kapsam taban çizgisi eklendi.
- SCP-004–SCP-006 için yazılım ve AI teknoloji seçimleri, MVP kapsamı, ADR-002 ve ADR-003 eklendi.
- SCP-001–SCP-003 kapsamında problem ve hedef kullanıcılar, yapılabilirlik, ekosistem karşılaştırması ve ADR-001 önerisi eklendi.
- BEN-004–BEN-006 kapsamında GitHub Dependency Review analizi, AI lisans literatürü, karşılaştırma matrisi ve değerlendirme raporu eklendi.
- BEN-001–BEN-003 kapsamında ORT, FOSSology ve ScanCode Toolkit profilleri ile BEN-006 için ortak ölçütler eklendi.
- Grup 3 kapsamında RES-014 değerlendirme planı, RES-008 sözlük ve kaynak dizini, RES-009 bütünleşik rapor eklendi.
- Grup 2 kapsamında RES-011, RES-012 ve RES-013 araştırmaları ve aday teknoloji matrisi eklendi.
- Grup 1 kapsamında RES-007 ve RES-010 araştırma belgeleri ve PLAN-001 sabit plan referansı eklendi.
- CR-001 kapsamında AI entegrasyonu beklentisi, RES-010–RES-014 ve teknoloji öğrenme şablonu kaydedildi.
- RES-006 OpenChain araştırması, ISO/IEC 5230 madde eşleştirmesi ve kavramsal yönetişim akışı.
- RES-005 SPDX ve OSI araştırması, ifade analizi ve kavramsal lisans normalizasyonu.
- RES-004 yönlü lisans uyumluluğu araştırması, örnek matris ve kavramsal kurallar.
- RES-003 lisans aileleri araştırması, özellik matrisi ve kavramsal bilgi tabanı.
- GNU, FSF, Linux ve GNU lisans ailesi araştırması (RES-002).

- RES-001 temel kavramlar araştırması incelemeye hazırlandı.

- Proje dokümantasyonu ve mühendislik çalışma altyapısı.

### Changed

- INT-007–009 ile kayıtlı Gemini açıklaması ve 82 paketlik çevrimdışı web akışı kontrol edildi. Dört yeni test ile 503, bozuk JSON ve yeniden başlatma kapsamı genişletildi. Aşama 08 incelemeye hazır.

- 50 lisans ve istisna pasajının kapsamı sabit resmî metinlerden doğrulandı. Yeni analizler `kb-1.1.0` ve `compatibility-1.0.1` kullanır. Grup 3 incelemesi ve Grup 4 test izleri kaydedildi.
- Geliştirme Grup 2 incelemesi ve Grup 3 CMP, güvenli karar ve regresyon kanıtları kaydedildi.
- Registry istemcisinin mevcut httpx sürümü çalışma zamanı kilidine alındı. Geliştirme Grup 2 sonuçları RTM’ye işlendi.
- DES-013 v0.1 belge onayı, Aşama 06 başlangıcı ve Geliştirme Grup 1’in yerel test kanıtları kaydedildi.
- Tasarım Grup 3 incelemesi ve Aşama 05’in kullanıcı onayı bekleyen durumu kaydedildi. RTM’ye son grup ve 39 kabul kriterinin test stratejisi bağları işlendi.
- Tasarım Grup 2 rapor ve belge incelemesi, Grup 3 için 13 ayrıntılı kabul kriteri izi ve korunan doğrulama bağları kaydedildi.
- Tasarım Grup 1 rapor incelemesi ve 37 kabul kriterinin ayrıntılı tasarım izleri kaydedildi.
- Aşama 04’ün rapora dayalı belge kabulü ve kapanışı ile Aşama 05 başlangıcı kaydedildi. RTM’ye 68 gereksinim ve 39 kabul kriterinin ilk mimari tasarım bağlantıları işlendi.
- Gereksinim Grup 2 rapor incelemesi ve Aşama 04 kullanıcı inceleme durumu kaydedildi.
- Gereksinim Grup 1 rapor incelemesi ve FR-030/ADR-003 canlı AI teslim ayrımı kaydedildi.
- SCP-009 ve ADR-001/002 onayları, ADR-003 koşullu onayı ve Aşama 03 kapanışı kaydedildi.
- Kapsam Grup 2’nin rapor üzerinden incelendiği ve Aşama 03’ün kullanıcı onayını beklediği kaydedildi.
- Kapsam Grup 1 rapor incelemesi ve Grup 2 teslimi yönetim kayıtlarına işlendi.
- Aşama 02’nin sonuç raporu üzerinden kabulü ve Aşama 03 başlangıcı yönetim kayıtlarına işlendi.
- Benchmark Grup 1 rapor incelemesi ve Aşama 02’nin kullanıcı incelemesini beklediği kaydedildi.
- Aşama 01’in sonuç raporu üzerinden kabulü ve Aşama 02 başlangıcı yönetim kayıtlarına işlendi.
