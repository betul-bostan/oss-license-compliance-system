# OSS Review Toolkit analizi

| Alan | Değer |
|---|---|
| Doküman kimliği | BEN-001 |
| Başlık | OSS Review Toolkit analizi |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-14 |
| Güncellenme tarihi | 2026-12-14 |

## Amaç

OSS Review Toolkit’in (ORT) bağımlılık çözümleme, kaynak kanıtı toplama, kurum politikası değerlendirme ve raporlama işlerini nasıl ayırdığını incelemek.

## Kapsam

Analyzer, Downloader, Scanner, Advisor, Evaluator ve Reporter bileşenleri, paket yöneticileri ve SBOM çıktıları incelendi. İnceleme resmî kaynaklara dayanır.

## Girdiler

ORT 101.0.0 yayını (kısa commit `2c99483`) ve etiketli README/lisans metni, resmî araç kılavuzları ve projenin [bağımlılık analizi](../01-domain-research/dependency-analysis-concept.md). [SRC-112], [SRC-113], [SRC-114].

## Yöntem

Sürüm ve lisans bilgisi etiketli kaynaklardan, araçların veri akışı ve ön koşulları geliştirici kılavuzlarından doğrulandı. Kılavuzlar sürümsüz yayımlanır. Sürüme özgü CycloneDX 1.7 bilgisi yayın notuna dayanır. BEN-006 için [ortak ölçütler](README.md#ortak-ölçütler) kullanıldı. [SRC-112]–[SRC-121].

## Bulgular veya teknik açıklama

### Sürüm ve mimari

ORT projesi Apache-2.0 lisanslıdır. Kotlin/JVM tabanlı modüller, Gradle derleme yapısı ve CLI, kütüphane ve CI entegrasyonu sunar. 101.0.0 README'si hazır ikililer için en az Java 25 belirtir. Ortak `OrtResult` modeli, paket metaverisinin ve sonraki aşamalarda eklenen bulguların araçlar arasında aktarılmasını sağlar. Her adım seçilen iş akışına göre çağrılır. [SRC-112], [SRC-113], [SRC-115].

### Bileşenler ve veri akışı

| Bileşen | Girdi ve ön koşul | Yöntem ve çıktı | Sınırlılık | Kaynak |
|---|---|---|---|---|
| Analyzer | Sürüm kontrolündeki proje dizini ve tanınan paket yöneticisi tanımları | İlgili paket yöneticisini sorgular. Proje başına geçişli bağımlılık ağacını ve paket metaverisini YAML veya JSON `OrtResult` olarak yazar. | Paket yöneticisinin çalışması ve sürümleri çözebilmesi gerekir. Çözülemeyen bağımlılık tam envanter iddiasını sınırlar. | [SRC-115] |
| Downloader | Proje veya paket tanımlayıcısı ile kaynağın konumu ve sürüm bilgisi | Kaynak kodunu VCS veya kaynak arşivinden yerel dizine getirir. | Yanlış ve erişilemeyen kaynak konumu kanıt toplamayı engelleyebilir. | [SRC-116] |
| Scanner | Analiz sonucu, seçili tarayıcı ve erişilebilir paket kaynağı | ScanCode gibi bir tarayıcıyı kullanır, lisans ve telif bulgularını konumlarıyla sonuç modeline ekler. Yapılandırılan depodan tarama sonucu yeniden kullanılabilir. | Kanıt kapsamı kaynak erişimine, tarayıcıya ve yapılandırmaya bağlıdır. | [SRC-117] |
| Advisor | Analiz sonucu ve yapılandırılmış danışman sağlayıcılar | Paketler için sağlayıcıdan güvenlik açığı ve sağlayıcıya bağlı ek sinyaller alır. | Sağlayıcı kapsamı ve erişimi sonuçları etkiler. | [SRC-118] |
| Evaluator | ORT sonucu, kurum kuralları ve gerektiğinde lisans sınıflandırması | Kotlin DSL betikleriyle özel politika kuralları çalıştırır ve ihlal kayıtları üretir. | Sonuç kullanılan kural setine ve girdi kanıtına bağlıdır. | [SRC-119] |
| Reporter | ORT sonucu ve seçilen rapor biçimlerinin yapılandırması | SBOM, HTML/Web App raporu ve bildirim dosyası gibi çıktıları üretir. | Çıktı kapsamı modele ulaşan kanıt ve seçilen raporlayıcıyla sınırlıdır. | [SRC-120] |

### BEN-006 için araç profili

| Ölçüt | Belgelenen durum |
|---|---|
| Girdi ve çözümleme | npm, pnpm, Yarn, Python PIP/Pipenv ve Dart/Flutter Pub, ayrıca Maven ve Gradle belgelenir. Paket yöneticisi koşulları ekosisteme göre değişir. [SRC-115] |
| Lisans kanıtı | Paket bildirimindeki lisans ve kaynak taramasındaki lisans ayrı kökenlere sahiptir. Tarayıcı seçimi ve kaynak konumu, bildirimin dosya bulgusuyla karşılaştırılmasını etkiler. [SRC-115], [SRC-117] |
| İnceleme ve politika | Özel Evaluator kuralları, sınıflandırma ve ihlal kaydı belgelenir. Bu incelemede kararların insan tarafından onaylanmasına ilişkin bir arayüz akışı doğrulanmadı. [SRC-119] |
| Çıktı ve SBOM | Reporter kılavuzu SPDX 2.2 `SpdxDocument`, CycloneDX ve bildirim çıktısını listeler. 101.0.0 yayın notu CycloneDX 1.7 yazımını doğrular. [SRC-112], [SRC-120] |
| Çalıştırma ve ölçüm | CLI, kütüphane ve CI devreye alma biçimleri belgelenir. Bu görevde kurulum, tarama, SBOM şema testi ve süre ölçümü yapılmadı. [SRC-113], [SRC-121] |

Güçlü yönler, bağımlılık ağacından rapora uzanan açık bileşen sınırları ve aynı paket için farklı kanıt kökenlerini taşıyan veri modelidir. Kullanım bağlamına göre lisans uyumluluğu ve kurum kararı, projede ayrı değerlendirilecek sonuçlardır. [SRC-115], [SRC-117], [SRC-119].

## Çıktılar

Projeye aktarılabilecek yöntemler, manifest çözümleme ile dosya kanıtı toplamayı ayrı adımlarda yürütmek, paket sürümüne bağlı kanıt taşımak ve kural ihlalinden rapordaki bulguya izlenebilirlik sağlamaktır.

## İlgili gereksinimler ve kararlar

Aday-01 paket sürümü kanıtına, Aday-08 politika ayrımına, Aday-09 ham ifade ve kanıt kökenine, Aday-11 gerekçeli inceleme kaydına karşılık gelir. Adaylar [bütünleşik araştırma raporunda](../01-domain-research/domain-research-report.md) tanımlıdır.

## Doğrulama kriterleri

Yayın, lisans ve çalışma zamanı kaydı resmî kaynaklara bağlanmalı. Altı bileşenin girdi, yöntem, çıktı ve sınırlılığı izlenebilmeli. Öncelikli üç ekosistemin paket yöneticileri ve SBOM biçimleri kaynaklarla eşleşmeli.

## Sınırlılıklar

Ana sayfa adresinden okunabilir içerik alınamadı. Resmî giriş kılavuzu ve etiketli depo kaynakları kullanıldı. Etiketli GitHub Gradle dosya görünümü açılmadı. Sürüm bazında paket yöneticisi davranışı, rapor şema uyumu ve performans ölçülmedi.

## Kaynakça

| Kimlik | Resmî kaynak | Sürüm veya kapsam | Erişim |
|---|---|---|---|
| SRC-112 | [ORT 101.0.0 yayın notları](https://github.com/oss-review-toolkit/ort/releases/tag/101.0.0) | 101.0.0 | 2026-12-14 |
| SRC-113 | [ORT etiketli README](https://raw.githubusercontent.com/oss-review-toolkit/ort/101.0.0/README.md) | 101.0.0 | 2026-12-14 |
| SRC-114 | [ORT lisans metni](https://raw.githubusercontent.com/oss-review-toolkit/ort/101.0.0/LICENSE) | 101.0.0 | 2026-12-14 |
| SRC-115 | [ORT Analyzer](https://oss-review-toolkit.org/ort/docs/tools/analyzer) | Yaşayan kılavuz | 2026-12-14 |
| SRC-116 | [ORT Downloader](https://oss-review-toolkit.org/ort/docs/tools/downloader) | Yaşayan kılavuz | 2026-12-14 |
| SRC-117 | [ORT Scanner](https://oss-review-toolkit.org/ort/docs/tools/scanner) | Yaşayan kılavuz | 2026-12-14 |
| SRC-118 | [ORT Advisor](https://oss-review-toolkit.org/ort/docs/tools/advisor) | Yaşayan kılavuz | 2026-12-14 |
| SRC-119 | [ORT Evaluator](https://oss-review-toolkit.org/ort/docs/tools/evaluator) | Yaşayan kılavuz | 2026-12-14 |
| SRC-120 | [ORT Reporter](https://oss-review-toolkit.org/ort/docs/tools/reporter) | Yaşayan kılavuz | 2026-12-14 |
| SRC-121 | [ORT giriş kılavuzu](https://oss-review-toolkit.org/ort/docs/intro) | Yaşayan kılavuz | 2026-12-14 |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Yazar / görev |
|---|---|---|---|
| 0.1 | 2026-12-14 | İlk belge incelemeye hazırlandı. | BEN-001 |
