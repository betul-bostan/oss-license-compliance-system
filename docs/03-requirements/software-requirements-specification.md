# Yazılım gereksinimleri belirtimi

| Alan | Değer |
|---|---|
| Doküman kimliği | REQ-009 |
| Başlık | Yazılım gereksinimleri belirtimi |
| Sürüm | 0.2 |
| Durum | Belge düzeyinde kabul edildi |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

## Amaç

Açık Kaynak Lisans Uyumluluk Analiz Sistemi için onaylı MVP kapsamından türetilen gereksinimleri, kullanıcı etkileşimlerini ve doğrulama dayanaklarını tek giriş belgesinde birleştirmek.

## Kapsam

npm dosyalarından bağımlılık envanteri çıkarma, lisans kanıtı, teknik uyumluluk, kurum politikası, kaynak destekli Türkçe AI açıklaması, arayüz, rapor ve geçmiş. SBOM, etkileşimli grafik, CI/CD, gelişmiş politika ve embedding sonraki önceliklerdir. Diğer ekosistemler, paket çalıştırma, zafiyet taraması, sertifikasyon ve hukuki karar kapsam dışıdır.

## Girdiler

Kullanıcı tarafından onaylanan SCP-009, CR-001, ADR-001 ve ADR-002, koşullu onaylanan ADR-003, REQ-001–REQ-008 ve SCP-007.

## Yöntem

Ayrıntılı kayıtlar tekil kaynaklarında tutulur. Bu SRS sistem sınırını, gereksinim gruplarını, arayüz bağlarını ve kabul ölçümünü tanımlar. Mevcut kimlikler ve onay durumları korunur.

## Bulgular veya teknik açıklama

### Kullanıcılar ve sistem sınırı

Geliştirici birincil kullanıcıdır. Dosyaları yükler, bilinen kullanım bağlamını verir ve sürüm, kanıt, risk ve inceleme durumunu okur. Ekip lideri sonuçları teslim ve kod incelemesinde değerlendirir. OSS Governance ekibi kurum politikası ve lisans dayanağını inceler. Araştırmacı, kayıtlı çalışma koşulları üzerinden önceki sonucu değerlendirir. Kullanıcı grupları, MVP’de yeni rol bazlı yetki sistemi anlamına gelmez. [Paydaş analizi](stakeholder-and-user-analysis.md).

Sistem, npm manifesti ve kök v2/v3 kilidini statik girdi olarak işler. Yalnız manifestteki sürüm bir beyandır. Geçişli kapsam veya kesin kurulu sürüm doğrulanamadığında bu durum açıkça gösterilir. Genel npm registry yalnız doğrulanmış kaynak ve tam sürüm için ek kanıt sağlar. Lisans bilgi tabanı ve sürümlü kurallar teknik sonucu üretir. Kurum politikası kendi kaydını oluşturur. AI yalnız bu kayıtları açıklayabilir. Sonuç, hukuki ve kurumsal incelemede karar desteğidir.

### Normatif gereksinim dizini

| Grup | Sistem davranışının sınırı | Ayrıntılı kayıt |
|---|---|---|
| FR-001–FR-011 | Girdi denetimi, manifest ve kilit modları, paket kimliği, ilişki/kapsam ve desteklenmeyen kaynak davranışı. | [FR kaydı](functional-requirements.md#girdi-ve-envanter) |
| FR-012–FR-020 | Tam sürüm metadata’sı, beyan kökeni, lisans belirsizliği, SPDX ve bilgi tabanı. | [FR kaydı](functional-requirements.md#registry-ve-lisans-kanıtı) |
| FR-021–FR-028 | Bağlam ve yön, yükümlülük dayanağı, ayrı teknik ve politika kararı. | [FR kaydı](functional-requirements.md#kurallar-ve-politika) |
| FR-029–FR-033 | Resmî madde erişimi, kaynaklı açıklama, yayın doğrulaması, karar izolasyonu ve kesinti. | [FR kaydı](functional-requirements.md#ai-açıklaması) |
| FR-034–FR-039 | Türkçe yükleme, sonuç ve rapor görünümü, sürümlü analiz geçmişi. | [FR kaydı](functional-requirements.md#arayüz-rapor-ve-geçmiş) |
| NFR-001–NFR-015 | Performans, güvenlik, güvenilirlik, kullanılabilirlik, bakım/test, taşınabilirlik, gizlilik, izlenebilirlik, kalite ve maliyet. | [NFR kaydı](non-functional-requirements.md) |
| AI-R-001–AI-R-014 | Canlı teslim, koşullu etkinleştirme, bağımsız servis sözleşmesi, metadata RAG, güven sınırı, çıktı/atıf, veri ve maliyet kontrolleri. | [AI gereksinimleri](ai-requirements.md) |

Teknik çıktı `COMPATIBLE`, `CONDITIONAL`, `INCOMPATIBLE` veya `UNKNOWN` olarak kaydedilir. Kurum politikası ayrı olarak `ALLOW`, `DENY` veya `REVIEW` üretir. Yetersiz kanıt otomatik `ALLOW` oluşturmaz. Doğrulanmış açık yasak politika sonucunu belirleyebilir. AI açıklaması kabul edilemezse reddedilir. Kullanıcı mevcut teknik ve politika kararlarına, gerekçeye ve AI durumuna ulaşır.

### Arayüz ihtiyaçları ve teknoloji kısıtları

| Arayüz | İhtiyaç / bilgi sınırı |
|---|---|
| Türkçe web | Desteklenen dosyayı gönderme, kapsam/hata bilgisi, ayrı karar alanları, kaynak inceleme, rapor ve geçmiş. SPDX kimlikleri ve standart durum kodları korunur. |
| Web istemcisi ve arka uç | ADR-002 kapsamında REST/JSON ve OpenAPI sözleşmesi. Ayrıntılı uç, veri şeması ve ekran tasarımı sonraki aşamada ele alınacaktır. |
| npm registry | Yalnız doğrulanmış genel paket ve tam sürümle salt okunur metadata. Bulunamazsa veya kesintide yerel envanterle kısmi rapor. |
| AI sağlayıcı | Servis sözleşmesi arkasında etkin sağlayıcı, izinli asgari özet ve resmî pasajlar. Sürümlü, şemalı açıklama ve doğrulanabilir atıflar. Kesintide otomatik sağlayıcı değişikliği yapılmaz. |
| Saklama | SQLite taban çizgisinde analiz kimliği/zamanı, sürümlü kanıt ve karar geçmişi. Saklama süresi ve erişim ayrıntıları açıktır. |

ADR-001 statik npm, ADR-002 Python/FastAPI ve React/TypeScript tabanlı katmanlı modüler monolit kararlarını içerir. ADR-003 kapsamında metadata RAG, SPDX kimliği, lisans sürümü ve maddeyle resmî pasajı bulur. GPT-6 Luna birincil, Gemini 3.5 Flash-Lite alternatif adaydır. Canlı AI entegrasyonu zorunlu teslim hedefidir. Sağlayıcı seçimi ve etkinliği, API erişimi, maliyet ve model doğrulamasına bağlıdır.

### Kullanım ve kabul

[UC-001–UC-008](use-cases.md) girdi ve hata, belirsiz lisans, politika riski, kaynaklı açıklama ve kesinti, rapor ve geçmiş akışlarını kapsar. [US-001–US-008](user-stories.md) bu akışları kullanıcı değeriyle ilişkilendirir. [AC-001–AC-039](acceptance-criteria.md) başarı, hata, eksik veri ve sınır koşullarında beklenen gözlemleri tanımlar. SCP-007 hedefleri ve paydaları geçerlidir. Canlı teslim kriteri, izinli gerçek sağlayıcıyla uçtan uca kanıt ister. Kesinti testi, temel analizin korunmasına ilişkin ayrı bir kanıttır.

[İzlenebilirlik matrisi](requirements-traceability-matrix.md) 73 bulgu ve 11 adayın gereksinimlere, 68 gereksinimin de AC kayıtlarına bağını gösterir. İlk mimari tasarım ilişkileri DES-001–DES-003 için kaydedildi. Ayrıntılı tasarım, uygulama, test koşusu ve sonuç bağlantıları kanıtları oluştukça eklenir.

### Açık kararlar ve Aşama 04 kriterleri

Dosya boyutu, gecikme/zaman aşımı, token ve tekrar sınırları, bütçe tutarı/dönemi, sağlayıcı erişimi ve model kalitesi açıktır. Hedef ortam, yama sürümleri, veri saklama/erişim ayrıntıları, ilk lisans ve politika kapsamı ve dondurulacak referans vaka seti doğrulama bekler.

| Yol haritası kriteri | Belge kanıtı | Durum |
|---|---|---|
| Benzersiz ve açık gereksinim | 39 FR, 15 NFR ve 14 AI-R. Kimlik ve kapsam kontrolü. | Belge düzeyinde karşılandı |
| Doğrulanabilir gereksinim | 39 AC, hata ve sınır durumları, korunmuş SUC-001–SUC-007. | Belge düzeyinde karşılandı |
| Kaynağına bağlı gereksinim | Aday, araştırma ve kaynak dizini, UC/US ve gereksinim → AC izleri. | Belge düzeyinde karşılandı |
| Aşama 04 incelemesi | SRS, kabul kriterleri ve izlenebilirlik matrisi sunuldu. | 15 Aralık 2026’da paylaşılan sonuç raporu üzerinden kabul edildi. |

## Çıktılar

Aşama 04 gereksinim belirtimi ve ilgili ayrıntı kayıtlarına yönlendirme.

## İlgili gereksinimler ve kararlar

REQ-001–REQ-009, ADR-001–ADR-003, SCP-007, SCP-009 ve CR-001.

## Doğrulama kriterleri

SRS kapsamı onaylı taban çizgisiyle tutarlı olmalı. Kimlik, kaynak ve kabul izleri ilgili kayıtları işaret etmeli. Açık kararlar ve aşama durumu görünür olmalı.

## Sınırlılıklar

Kabul ölçümleri, gerçek API kullanımı, çalışma zamanı ve model doğrulaması yapılmadı.

## Kaynakça

| Kimlik | Kaynak | Kapsam |
|---|---|---|
| SCP-009 | [Onaylı kapsam ve teknoloji taban çizgisi](scope-and-technology-baseline.md) | MVP, kısıt ve kararlar |
| SCP-007 | [Başarı hedefleri](project-success-criteria.md) | SUC-001–SUC-007 |
| ADR | [Karar kayıtları](../adr/README.md) | Onaylı ve koşullu kararlar |
| REQ-007 | [Kabul kriterleri](acceptance-criteria.md) | 39 AC |
| REQ-008 | [İzlenebilirlik matrisi](requirements-traceability-matrix.md) | 68 gereksinim ve kanıt yolu |
| PM-RMP-001 | [Yol haritası Aşama 04](../00-project-management/roadmap.md#04--gereksinim-mühendisliği) | Aşama kriterleri |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Yazar / görev |
|---|---|---|---|
| 0.1 | 2026-12-15 | İlk belge incelemeye sunuldu. | REQ-009 |
| 0.2 | 2026-12-15 | Rapor üzerinden belge kabulü ve ilk mimari tasarım izi kaydedildi. | DES-001–DES-003 |
