# Kullanıcı hikâyeleri

| Alan | Değer |
|---|---|
| Doküman kimliği | REQ-US-006 |
| Başlık | Kullanıcı hikâyeleri |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

## Amaç

Kullanıcı ihtiyacını sağladığı değer, senaryo ve gereksinim iziyle kaydetmek.

## Kapsam

Yazılım geliştiricisi, ekip lideri, OSS Governance ekibi ve araştırmacının MVP ihtiyaçları.

## Girdiler

REQ-001, REQ-003–REQ-005 ve REQ-006 kullanım senaryoları.

## Yöntem

Her ihtiyaç bir amaç ve bir temel kullanım senaryosuna bağlandı.

## Bulgular veya teknik açıklama

| Kimlik | Kullanıcı rolü | İhtiyaç | Amaç | Senaryo | FR | NFR | AI-R |
|---|---|---|---|---|---|---|---|
| US-001 | Yazılım geliştiricisi | Dosyalarımdan bağımlılık envanteri almak | Sürüm kanıtını ve kapsamı ayırmak | UC-001 | FR-002–FR-006, FR-008–FR-013 | NFR-001, NFR-003 | Uygulanamaz |
| US-002 | Yazılım geliştiricisi | Dosya hatasını Türkçe görmek | Sorunlu dosyayı düzeltmek | UC-002 | FR-001, FR-003, FR-007, FR-034 | NFR-002, NFR-005 | Uygulanamaz |
| US-003 | OSS Governance ekibi | Ham lisans ve çelişkili kanıtları görmek | Eksik dayanağı istemek | UC-003 | FR-014–FR-019, FR-023 | NFR-004, NFR-012 | Uygulanamaz |
| US-004 | Ekip lideri | Kurum kararı ve teknik bulguyu ayrı görmek | İnsan incelemesi gereken riski belirlemek | UC-004 | FR-022–FR-028, FR-035 | NFR-004, NFR-005, NFR-012 | Uygulanamaz |
| US-005 | Yazılım geliştiricisi | Türkçe açıklamada doğru lisans maddesini görmek | Teknik bulguyu birincil kaynakla incelemek | UC-005 | FR-029–FR-032, FR-035 | NFR-011, NFR-013–NFR-014 | AI-R-001, AI-R-005–AI-R-010, AI-R-012 |
| US-006 | Yazılım geliştiricisi | AI kesildiğinde temel rapora ulaşmak | Açıklama yokken deterministik bulguları incelemek | UC-006 | FR-031–FR-033, FR-036 | NFR-003, NFR-004, NFR-015 | AI-R-002, AI-R-004, AI-R-009–AI-R-010, AI-R-013–AI-R-014 |
| US-007 | Ekip lideri | Kapsamı, kanıtı ve sonuçları bir raporda görmek | Açık riskleri ekiple değerlendirmek | UC-007 | FR-015, FR-028, FR-035–FR-036 | NFR-005, NFR-012 | Uygulanamaz |
| US-008 | Araştırmacı | Önceki raporu orijinal kanıt ve sürümleriyle açmak | Sonucu kayıtlı koşullarıyla değerlendirmek | UC-008 | FR-037–FR-039 | NFR-005, NFR-012 | Uygulanamaz |

AI-R için “Uygulanamaz”, hikâyenin bir AI açıklaması gerektirmediğini gösterir.

## Çıktılar

Sekiz kullanıcı hikâyesi ve gereksinim izleri.

## İlgili gereksinimler ve kararlar

REQ-001, SCP-009 ve [kullanım senaryoları](use-cases.md).

## Doğrulama kriterleri

Her hikâyede benzersiz kimlik, rol, ihtiyaç, amaç ve geçerli UC, FR, NFR ve ilgiliyse AI-R izi bulunmalı.

## Sınırlılıklar

Hikâyeler kullanıcı görüşmesi veya gerçekleşmiş kabul testi değildir. Nihai kabul kriterleri REQ-007’ye aittir.

## Kaynakça

| Kimlik | Kaynak | Kapsam |
|---|---|---|
| REQ-001 | [Kullanıcı rolleri](stakeholder-and-user-analysis.md) | Birincil ve ikincil kullanıcı |
| REQ-003 | [Fonksiyonel gereksinimler](functional-requirements.md) | 39 FR |
| REQ-004 | [Fonksiyonel olmayan gereksinimler](non-functional-requirements.md) | 15 NFR |
| REQ-005 | [AI gereksinimleri](ai-requirements.md) | 14 AI-R |
| SCP-009 | [Kapsam](scope-and-technology-baseline.md) | Onaylanan MVP |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Yazar / görev |
|---|---|---|---|
| 0.1 | 2026-12-15 | İlk belge incelemeye sunuldu. | REQ-006 |
