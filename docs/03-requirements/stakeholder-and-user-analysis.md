# Paydaş ve kullanıcı analizi

| Alan | Değer |
|---|---|
| Doküman kimliği | REQ-001 |
| Başlık | Paydaş ve kullanıcı analizi |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

## Amaç

Onaylanan kapsamda sistemle kimin, hangi karar için ve hangi bilgiyle etkileşeceğini belirlemek.

## Kapsam

Birincil ve ikincil kullanıcılar ile proje paydaşları. Roller, ihtiyaçlar, beklentiler, sorumluluklar ve kullanım öncelikleri.

## Girdiler

SCP-001 hedef kullanıcıları, proje tanımlama belgesi, CR-001, onaylı SCP-009 ve BEN-006.

## Yöntem

SCP-001’deki roller ve karar anları belge üzerinden incelendi. İş akışı öncelikleri, onaylı MVP’ye etkilerine göre önerildi. Kullanıcı görüşmesi, anket ve gözlem yapılmadı.

## Bulgular veya teknik açıklama

### Kullanıcılar

| Rol | Kullanım önceliği | İhtiyaç ve beklenti | Sorumluluk ve karar sınırı |
|---|---|---|---|
| Yazılım geliştirici | **Birincil.** Bağımlılık ekleme, güncelleme veya dağıtım öncesi. | Manifest/lockfile yüklemek, bilinen sürüm ve kapsamı ayırt etmek, kanıta ve anlaşılır Türkçe gerekçeye ulaşmak. | Doğru girdi ve kullanım bağlamı sağlar. Eksik bulguyu incelemeye taşır. |
| Ekip lideri | **İkincil.** Kod incelemesi ve teslim hazırlığı. | Paket ve karar özetini, açık durumları ve analizin dayanağını görmek. | Ekip sürecinde gerekli ek incelemeyi koordine eder. MVP’de PR otomasyonu sonraki önceliktir. |
| OSS Governance ekibi | **İkincil.** Politika ve lisans değerlendirmesi. | Teknik uyumluluk, politika kararı ve yükümlülük dayanaklarını ayrı incelemek. | Temsili politika kapsamını değerlendirir ve gerekirse ek kanıt ister. Kuruma özgü yetkilendirme ve gelişmiş politika yönetimi sonraki önceliktir. |
| Araştırmacı | **İkincil.** Deney ve yöntem incelemesi. | Analiz girdisine, kural/veri sürümüne, hata ve kapsam kayıtlarına erişmek. | Örnekleri ve bulguları raporlanan koşullarla yorumlar. Genelleme iddiasını veriyle sınırlar. |

### Proje paydaşları

| Paydaş | İhtiyaç ve beklenti | Sorumluluk | Ürünle temas |
|---|---|---|---|
| Proje öğrencisi / geliştirici | Sınırları belirli, uygulanabilir ve açıklanabilir bir akademik teslim. | Kuralları, artefaktları, sorunları ve gerçek test sonuçlarını belgelemek. | Geliştirme ve sunum provası. |
| Ders öğretim elemanı | Çalışan çekirdek akış, doğrulanabilir kanıt, AI entegrasyonu ve teknoloji gerekçeleri. | Akademik çıktı ve sunumu değerlendirmek. | Örnek analiz ve doküman incelemesi. |
| Proje kapsamını onaylayan kullanıcı | Kapsam, teknik seçenekler ve koşullar için açık karar kaydı. | Taban çizgisi onayı ve kapsam değişikliği kararları. | Yönetim kayıtları ve teslim incelemesi. |

İlk kullanım odağı geliştiricinin geçerli bir npm girdisinden okunabilir rapor elde etmesi ve belirsizlikte neyi inceleyeceğini anlamasıdır. İkincil roller aynı kanıt ve geçmiş kayıtlarından yararlanır. Bu roller alan ihtiyacını tanımlar ve yeni hesap veya erişim yetkisi gereksinimi oluşturmaz. Sistem teknik karar desteği sağlar. Lisans verisi, dağıtım bağlamı ve insan incelemesi gereken durumlar görünür olmalıdır.

## Çıktılar

Dört kullanıcı rolü, üç proje paydaşı ve ilk kullanım önceliği.

## İlgili gereksinimler ve kararlar

Aday-01, Aday-04, Aday-05, Aday-07, Aday-08, Aday-11. İşlevsel karşılıklar [REQ-003](functional-requirements.md) belgesindedir.

## Doğrulama kriterleri

Her rolün önceliği, ihtiyacı ve sorumluluğu açık olmalı. Birincil geliştirici akışı SCP-001 ve onaylanan MVP ile tutarlı olmalı.

## Sınırlılıklar

İhtiyaçlar belgeye dayalı hipotezlerdir. Gerçek görüşme veya kullanılabilirlik ölçümü yapılmadı.

## Kaynakça

| Kimlik | Kaynak | Kapsam |
|---|---|---|
| SCP-001 | [Problem ve hedef kullanıcılar](problem-definition-and-target-users.md) | Rol ve karar anı |
| SCP-009 | [Onaylı kapsam](scope-and-technology-baseline.md) | İlk kullanıcı akışı |
| PM-CHR-001 | [Proje tanımlama belgesi](../00-project-management/project-charter.md) | Akademik paydaşlar |
| CR-001 | [AI ve sunum beklentisi](../00-project-management/change-requests/CR-001-ai-integration.md) | Akademik gereksinim |
| BEN-006 | [Benchmark raporu](../02-benchmark/benchmark-analysis-report.md) | Doküman temelli kullanıcı deneyimi |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Yazar / görev |
|---|---|---|---|
| 0.1 | 2026-12-15 | İlk belge incelemeye sunuldu. | REQ-001 |
