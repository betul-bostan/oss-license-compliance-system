# Mevcut Sistemlerin Analizi

Aşama 02, 14 Aralık 2026’da Aşama 01 sonuç raporunun kullanıcı tarafından incelenmesi ve geçişin uygun bulunmasıyla başladı. [Aşama geçiş kaydı](../00-project-management/progress-log.md#aşama-01-kapanışı-ve-aşama-02-başlangıcı).

| Görev | Belge | Durum |
|---|---|---|
| BEN-001 | [OSS Review Toolkit analizi](oss-review-toolkit-analysis.md) | İncelemeye hazır |
| BEN-002 | [FOSSology analizi](fossology-analysis.md) | İncelemeye hazır |
| BEN-003 | [ScanCode Toolkit analizi](scancode-toolkit-analysis.md) | İncelemeye hazır |
| BEN-004 | [GitHub Dependency Review analizi](github-dependency-review-analysis.md) | İncelemeye hazır |
| BEN-005 | [AI destekli lisans analizi literatürü](ai-license-analysis-literature.md) | İncelemeye hazır |
| BEN-006 | [Karşılaştırma matrisi](benchmark-comparison-matrix.md) ve [benchmark değerlendirme raporu](benchmark-analysis-report.md) | İncelemeye hazır |

Benchmark Grup 1 sonuç raporu incelendi ve Grup 2’ye geçiş uygun bulundu. İnceleme paylaşılan sonuç raporuna dayanır. Aşama 02 sonuç raporu üzerinden kabul edildi. Benchmark doküman temelliydi. [Grup 2 teslimi](../00-project-management/progress-log.md#benchmark-grup-2-teslimi) ve [Aşama 03 geçiş kaydı](../00-project-management/progress-log.md#aşama-02-kapanışı-ve-aşama-03-başlangıcı).

## Ortak ölçütler

| Ölçüt | BEN-006 için kaydedilecek bilgi |
|---|---|
| Girdi ve çözümleme | Girdi biçimi, ekosistem, paket kimliği ve sürümü, doğrudan/geçişli ilişki, metaveri ayrıştırma veya paket yöneticisiyle çözümleme. |
| Lisans kanıtı | Bildirim veya dosya eşleşmesi, kanıtın konumu, ham ifade, kullanılan referans/veri sürümü ve belirsizlik. |
| İnceleme ve politika | Otomatik bulgu, manuel inceleme, karar kaydı ve uygulanabilen politika değerlendirmesi. |
| Çıktı ve SBOM | Çıktı türü ve sürümü, bileşen ve ilişki kapsamı, kanıt izlenebilirliği. |
| Çalıştırma ve ölçüm | Sürüm ve araç lisansı, mimari, çalışma zamanı/altyapı ön koşulları, belgelenmiş özellik ve varsa ölçüm koşulu. |

Her profilin dayanağı kendi kaynakçasında yer alır. **Belgelenmiş** özellikler resmî kaynağa, **ölçülmüş** sonuçlar çalıştırılmış ve koşulları kaydedilmiş deneye bağlanır. İncelenen kaynakların doğrulayamadığı özelliklere **doğrulanmadı** kaydı düşülür. Grup 1 için üç araç belge üzerinden incelendi.
