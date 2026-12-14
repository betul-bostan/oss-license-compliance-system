# GitHub Dependency Review analizi

| Alan | Değer |
|---|---|
| Doküman kimliği | BEN-004 |
| Başlık | GitHub Dependency Review analizi |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-14 |
| Güncellenme tarihi | 2026-12-14 |

## Amaç

Pull request (PR) üzerindeki bağımlılık değişikliklerini inceleyen GitHub akışını ve lisans politikasının hangi veriye dayanarak uygulandığını değerlendirmek.

## Kapsam

Dependency Graph, Dependency Review arayüzü, GitHub Actions entegrasyonu, lisans ve güvenlik kuralları ile erişim ön koşulları incelendi.

## Girdiler

MIT lisanslı `actions/dependency-review-action` v5.0.1 yayını ve etiketli yapılandırma dosyaları, GitHub.com dokümanları ve projenin [bağımlılık analizi](../01-domain-research/dependency-analysis-concept.md). [SRC-144]–[SRC-153].

## Yöntem

Action sürümü ve teknolojileri etiketli kaynaklardan, hizmet davranışı ve erişim koşulları yaşayan dokümanlardan doğrulandı. Hizmet ile Action için ayrı sürüm kapsamı tutuldu. [Ortak ölçütler](README.md#ortak-ölçütler) uygulandı.

## Bulgular veya teknik açıklama

### Mimari ve veri akışı

| Adım | Girdi ve yöntem | Çıktı ve sınır |
|---|---|---|
| Dependency Graph | GitHub, desteklenen manifest ve kilit dosyaları ile Dependency Submission API üzerinden gönderilen bağımlılık kayıtlarını birleştirir. npm, pip ve Dart pub için desteklenen dosyalar belgelenir. | Paket, sürüm, lisans, kaynak manifest ve veri mevcutsa geçişli yol. Dosya türü ve bağımlılık gönderimi kapsama etki eder. [SRC-150], [SRC-151] |
| Dependency Review | GitHub, PR’daki bağımlılık değişikliklerini graf üzerinden karşılaştırır. | “Files changed” görünümünde okunabilir bağımlılık farkı. Eklenen, kaldırılan veya güncellenen bağımlılıklar ile ilgili güvenlik bilgisi görülebilir. [SRC-148] |
| Dependency Review Action | PR olayı ve baz/hedef revizyonları için Dependency Review API’nin farkını alır. TypeScript kaynakları JavaScript olarak paketlenir ve v5.0.1, Node.js 24 çalıştırır. v5 serisi için asgari Actions Runner sürümü 2.327.1 belgelenir. | İş özeti ve kontrol durumu, `invalid-license-changes`, `vulnerable-changes` gibi JSON çıktılar ve yetki verilirse PR yorum özeti. [SRC-144]–[SRC-149] |
| SBOM dışa aktarma | Dependency Graph’ın güncel depo durumu. | GitHub arayüzü ve REST API üzerinden SPDX çıktısı. REST örneği SPDX 2.3 kullanır. PR farkı ve SBOM ayrı çıktılardır. [SRC-152], [SRC-153] |

### Politika ve erişim

- `allow-licenses`, izin verilen SPDX uyumlu kimlikleri veya ifadeleri eşleştirir. İzin listesine uymayan yeni bağımlılıklar kontrolü başarısız kılabilir. `deny-licenses`, eşleşen yasak lisanslar için başarısızlık üretir. İki seçenek birlikte kullanılırsa yapılandırma hatası oluşur. v5.0.1 README, `deny-licenses` için kullanımdan kaldırma uyarısı içerir. [SRC-145], [SRC-149]
- `license-check` lisans kontrolünü açıp kapatır. `allow-dependencies-licenses` purl değerleriyle paket bazında muafiyet sağlar. Güvenlik şiddeti ve danışma kaydı istisnaları ayrı denetimlerdir. Başarısız kontrol, gerekli durum kontrolü olarak yapılandırıldığında birleştirmeyi engelleyebilir. [SRC-145], [SRC-149]
- Etiketli README, lisans verisi için ClearlyDefined’ı gösterir ve `OTHER` değerinin `LicenseRef-clearlydefined-OTHER` olarak işlendiğini belgeler. Paket düzeyindeki bu bilgi, lisans maddesinin kaynağı veya kapsamlı bir dosya taraması olarak yorumlanamaz. Eksik veri veya geciken bağımlılık gönderimi değerlendirme kapsamını etkiler. [SRC-145], [SRC-150]
- GitHub.com açık depolarında ve uygun GitHub Code Security yetkisi etkin kuruluş depolarında hizmet belgelenir. Etiketli README özel kuruluş depoları için GitHub Advanced Security lisansına atıf yapar. GitHub Enterprise Server’da uygun yapılandırmayla Action kullanılabilir. Etiketli README, GHES API’sinin lisans bilgisi döndürmediğini ve lisans denetimi seçeneklerinin orada desteklenmediğini belirtir. [SRC-145], [SRC-148], [SRC-149]
- Temel iş akışı örneğinde `contents: read` kullanılır. PR’a yorum yazmak için `pull-requests: write` gerekir. Bazı harici özel politika dosyaları için ayrı okuma yetkisi gerekir. Kuruluş çapında yönetilen lisans politikası, ayrıca belgelenmiş bir GitHub Enterprise Cloud özelliğidir. [SRC-145], [SRC-149]

### BEN-006 için araç profili

| Ölçüt | Belgelenen durum |
|---|---|
| Girdi ve çözümleme | Manifest, kilit dosyası, gönderilmiş bağımlılık ve revizyon farkı. Geçişli kapsam ekosistem ve veri kaynağına bağlı. [SRC-145], [SRC-150], [SRC-151] |
| Lisans kanıtı | Paket bildirimi, lisans tanımlayıcısı ve kaynak manifest gösterilebilir. Dosya satırı ve lisans maddesi kökeni doğrulanmadı. [SRC-145], [SRC-150] |
| İnceleme ve politika | PR görünümü ve zorunlu olabilen Action kontrolü var. İzin listesi ve paket istisnaları belgelenir. Kullanım/dağıtım senaryosuna dayalı hukuki uyumluluk analizi doğrulanmadı. [SRC-145], [SRC-148], [SRC-149] |
| Çıktı ve SBOM | Durum kontrolü, özet ve JSON fark çıktısı. Dependency Graph ayrı olarak SPDX SBOM dışa aktarabilir. [SRC-146], [SRC-152], [SRC-153] |
| Çalıştırma ve ölçüm | GitHub hizmeti, Actions runner ve ilgili depo yetkileri gerekir. İş akışı çalıştırılmadı. [SRC-144]–[SRC-149] |

Güçlü yönü, bir değişikliğin yeni lisans riskini mevcut envanterden ayırması ve ekip politikasını kod incelemesi sırasında görünür kılmasıdır. Kaynak verisi eksikse eksikliği açıkça göstermek, başarılı iş durumu ile envanter yeterliliğinin karıştırılmasını önler.

## Çıktılar

Projeye aktarılabilecek yöntemler, isteğe bağlı bağımlılık farkı raporu, sürümlenen politika, purl düzeyinde açık istisna ve teknik lisans bulgusundan ayrı kontrol sonucu. PR entegrasyonunun proje kapsamı sonraki kararlara bağlıdır.

## İlgili gereksinimler ve kararlar

Aday-01 paket ve sürüm kanıtı, Aday-04 eksik kanıtın incelemeye gitmesi, Aday-08 politika ayrımı, Aday-09 metaveri kökeni ve Aday-11 gerekçeli sonuçla ilişkilidir. [Gereksinim adayları](../01-domain-research/domain-research-report.md).

## Doğrulama kriterleri

Action etiketi, yazılım lisansı, Node.js ve runner koşulu kaynakla gösterilmeli. PR görsel farkı, politika kontrolü ve SBOM ayrı izlenebilmeli. İki lisans seçeneğinin karşılıklı dışlanması ve hizmet erişimi belgelenmeli.

## Sınırlılıklar

Hizmet dokümanları, barındırılan platformun sabit sürümünü göstermez. Plan, depo görünürlüğü, servis ve paket kapsamı değişebilir. PR, API ve SBOM akışları çalıştırılmadı. Lisans maddesi doğruluğu, özel depo yetkileri ve performans ölçülmedi.

## Kaynakça

| Kimlik | Kaynak | Sürüm veya kapsam | Erişim |
|---|---|---|---|
| SRC-144 | [Dependency Review Action v5.0.1](https://github.com/actions/dependency-review-action/releases/tag/v5.0.1) | v5.0.1 | 2026-12-14 |
| SRC-145 | [Etiketli Action README](https://raw.githubusercontent.com/actions/dependency-review-action/v5.0.1/README.md) | v5.0.1 | 2026-12-14 |
| SRC-146 | [Action yapılandırması](https://raw.githubusercontent.com/actions/dependency-review-action/v5.0.1/action.yml) | v5.0.1 | 2026-12-14 |
| SRC-147 | [Action paket metaverisi](https://raw.githubusercontent.com/actions/dependency-review-action/v5.0.1/package.json) | v5.0.1 | 2026-12-14 |
| SRC-148 | [Dependency Review](https://docs.github.com/en/code-security/concepts/supply-chain-security/dependency-review) | Yaşayan GitHub Docs | 2026-12-14 |
| SRC-149 | [Configuring the dependency review action](https://docs.github.com/en/code-security/how-tos/secure-your-supply-chain/manage-your-dependency-security/configure-dependency-review-action) | Yaşayan GitHub Docs | 2026-12-14 |
| SRC-150 | [Dependency Graph](https://docs.github.com/en/code-security/concepts/supply-chain-security/dependency-graph) | Yaşayan GitHub Docs | 2026-12-14 |
| SRC-151 | [Dependency Graph paket ekosistemleri](https://docs.github.com/en/code-security/reference/supply-chain-security/dependency-graph-supported-package-ecosystems) | Yaşayan GitHub Docs | 2026-12-14 |
| SRC-152 | [SBOM dışa aktarma](https://docs.github.com/en/code-security/how-tos/secure-your-supply-chain/establish-provenance-and-integrity/export-dependencies-as-sbom) | Yaşayan GitHub Docs | 2026-12-14 |
| SRC-153 | [SBOM REST API](https://docs.github.com/en/rest/dependency-graph/sboms?apiVersion=2026-03-10) | REST API 2026-03-10 örneği | 2026-12-14 |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Yazar / görev |
|---|---|---|---|
| 0.1 | 2026-12-14 | İlk belge incelemeye hazırlandı. | BEN-004 |
