# Benchmark değerlendirme ve farklılaşma raporu

| Alan | Değer |
|---|---|
| Doküman kimliği | BEN-006 |
| Başlık | Benchmark değerlendirme ve farklılaşma raporu |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-14 |
| Güncellenme tarihi | 2026-12-14 |

## Amaç

BEN-001–BEN-005 bulgularını ortak bir değerlendirmede birleştirmek, proje için sınanabilir farklılaşma hedeflerini ve Aşama 02’nin inceleme durumunu kaydetmek.

## Kapsam

Dört araç ve BEN-005’in yedi akademik çalışması. Araç profilleri, AI görevleri, kaynak kanıtı ve kullanıcı akışları [karşılaştırma matrisinde](benchmark-comparison-matrix.md) değerlendirilir.

## Girdiler

BEN-001–BEN-005 profilleri, [alan araştırması](../01-domain-research/domain-research-report.md), [AI değişiklik kaydı](../00-project-management/change-requests/CR-001-ai-integration.md), [Aşama 02 yol haritası](../00-project-management/roadmap.md#02--mevcut-sistemlerin-analizi) ve [AI değerlendirme planı](../01-domain-research/ai-evaluation-plan.md).

## Yöntem

Araçlar, benzer işlevlerin farklı kullanıcı akışlarında nasıl ele alındığını gözlemek için seçildi. ORT çok ekosistemli bileşen zincirini, FOSSology kaynak taraması ve insan kararını, ScanCode ayrıntılı dosya kanıtını, Dependency Review ise PR sırasında politika uygulamayı temsil eder. Araştırmalar, doğrudan OSS uyumluluğu, ilişkili model görevleri ve alan kapsamı kanıtı için seçildi. Sürüme ve kaynağa bağlanmış nitel bulgular karşılaştırıldı. Destek durumları D, K, B ve U olarak matriste tanımlandı.

## Bulgular veya teknik açıklama

### Karşılaştırma bulguları

- **Bağımlılık kapsamı.** ORT paket yöneticisini sorgulayarak geçişli ağacı oluşturur. GitHub, graf içindeki değişikliği PR’da görünür kılar. ScanCode desteklenen paket veri dosyalarını ayrıştırır. Proje için girdinin manifest, lockfile veya dış metaveri olduğu ve geçişli kapsamın nerede eksik kaldığı raporda görünür olmalı. [BEN-001](oss-review-toolkit-analysis.md), [BEN-003](scancode-toolkit-analysis.md), [BEN-004](github-dependency-review-analysis.md).
- **Kanıt ve teknik karar.** FOSSology aday bulgu ile insan kararını ayırır. ScanCode dosya/satır düzeyinde kanıt sağlar. ORT beyan ve tarama kökenlerini taşır. Projede paket lisans bildiriminin ham değeri, normalleştirilmiş SPDX ifadesi, varsa kaynak madde ve inceleme durumu birbirine bağlanabilir. [BEN-001](oss-review-toolkit-analysis.md), [BEN-002](fossology-analysis.md), [BEN-003](scancode-toolkit-analysis.md).
- **Kurum politikası.** ORT Kotlin DSL ile ihlal kuralı çalıştırır. GitHub Action PR farkında bir lisans listesi ve paket istisnaları kullanır. FOSSology dosya lisansı ve ana lisans arasında yapılandırılabilir eşleştirme sunar. Bu örnekler, projedeki dağıtım bağlamına ilişkin teknik uyumluluk ile kurum politikasının ayrı sonuçlar olarak tasarlanmasına girdi sağlar. [BEN-001](oss-review-toolkit-analysis.md), [BEN-002](fossology-analysis.md), [BEN-004](github-dependency-review-analysis.md).
- **AI ve açıklama.** LARK atıflı uyumluluk gerekçeleri, LiAgent destekleyici cümle ve tutarlılık denetimi belgeliyor. LicenseGPT ve LiCoEval, kendi görevlerinde benzer dil kullanımının veya bir lisans adının üretilmesinin doğru karar kanıtı sayılamayacağını gösteriyor. Açıklamada getirilen pasaj doğrulanmalı ve AI bağımsız olarak teknik sonucu değiştirmemeli. [BEN-005](ai-license-analysis-literature.md).

### Sınanabilir farklılaşma hedefleri

| Hedef | Benzetim ve proje etkisi | İleride doğrulanacak kanıt |
|---|---|---|
| Manifest analizi | ORT ve Dependency Graph örneklerinden yola çıkarak akademik MVP’de paket adı, sürümün kesinliği, kaynak dosya ve eksik kapsam öğrenciye açık gösterilebilir. Ekosistem seçimi açıktır. BEN-001, BEN-004 · Aday-01, Aday-04. | Ortak örnek manifest/lockfile’larda beklenen paketler, geçişli kapsam ve eksik sürümler elle doğrulansın. |
| SPDX normalizasyonu ve raporu | ORT, ScanCode ve GitHub SPDX ile ilgili çıktı sunar. Proje, ham ifadeyi, normalleştirilmiş ifadeyi, veri sürümünü ve kaynak kökenini birlikte göstermeyi hedefler. SBOM biçimi kararı açıktır. BEN-001, BEN-003, BEN-004 · Aday-09, Aday-10. | SPDX ifadesi test vakalarıyla doğrulansın. Dışa aktarım kapsama girerse şema ve ilişki kapsamı ayrıca sınansın. |
| Kurum politikası ve karar izi | ORT DSL ve GitHub liste kontrolleriyle ortak işlev alanı var. Projenin hedefi teknik uyumluluk, bağlam ve `ALLOW`/`DENY`/`REVIEW` kararını gerekçeli ve ayrı göstermek. BEN-001, BEN-002, BEN-004 · Aday-05, Aday-08, Aday-11. | Aynı teknik bulgu, farklı politika sürümleri ve eksik bağlam vakalarıyla sınansın. |
| Kaynak destekli AI açıklaması | LARK ve LiAgent ile ortak bir problem alanıdır. Proje önerisi, bağlayıcı teknik kararı kural kanıtında tutup AI açıklamasını kaynak maddesi, sürüm ve belirsizlikle sunmak. Birincil dayanak bulunamazsa inceleme istenir. BEN-005 · Aday-04, Aday-09, Aday-11. | Karar doğruluğu, dayanağa bağlılık ve atıf doğruluğu ayrı ölçülsün. AI çıktısı doğrulanmış teknik kararı değiştirmesin. |
| Türkçe kullanıcı arayüzü | PR ve FOSSology örnekleri kanıtı kararın yanında gösterir. Proje önerisi, arayüz etiketleri ve gerekçeleri Türkçe, SPDX kimlikleri ile resmî kaynak maddelerini izlenebilir biçimde sunmak. Araçların Türkçe yerelleştirme kapsamı doğrulanmadı. BEN-002, BEN-004 · Aday-07, Aday-11. | Türkçe görev senaryolarında kullanıcının bulguyu, dayanağı ve inceleme durumunu tanıması kontrol edilsin. |
| Deneysel değerlendirme | Akademik sonuçlar kendi görevlerine özgüdür. Proje, ortak doğrulanmış vakalarla kural, yalnız LLM ve kural + LLM + RAG kollarını karşılaştırmayı hedefler. BEN-005 · Aday-04, Aday-11. | Kör değerlendirme, tekrarlar ve sürüm kayıtlarıyla doğruluk, yanlış güvenli karar, atıf doğruluğu ve gecikme ayrı raporlansın. [RES-014](../01-domain-research/ai-evaluation-plan.md). |

Farklılaşma hipotezi, bu işlevlerin Türkçe ve akademik olarak ölçülebilir tek bir inceleme akışında bir araya getirilmesidir. BEN-005’teki LARK, benzer açıklama yaklaşımının daha önce araştırıldığını gösterir. Mevcut kanıt ürün üstünlüğü, benzersiz yöntem veya uygulanmış kapsam iddiasını desteklemez.

### Aşama 02 kriter kontrolü

| Yol haritası kriteri | İnceleme dayanağı | Durum |
|---|---|---|
| Seçim yöntemi belgelenmiş | Bu belgenin Yöntem bölümü ve matris ölçütleri. | Belge düzeyinde karşılandı |
| Kanıtlar belgelenmiş | BEN-001–BEN-005 sürümleri, kaynakçalar ve erişim sınırları. | Belge düzeyinde karşılandı |
| Karşılaştırma sonuçları belgelenmiş | Matris ve farklılaşma hipotezleri ile doğrulama dayanakları. | Belge düzeyinde karşılandı |
| Aşama tesliminin incelemesi | Kullanıcıya matris ve rapor sunulur. | Kullanıcı incelemesi bekleniyor |

Benchmark Grup 1’den Grup 2’ye geçiş kullanıcının paylaşılan sonuç raporunu incelemesine dayanır. Aşama 02 durumu **incelemeye hazır**.

## Çıktılar

Karşılaştırma matrisi, farklılaşma hipotezleri ve aşama kriter kontrolü. [Benchmark dizini](README.md).

## İlgili gereksinimler ve kararlar

Mevcut Aday-01–Aday-11 kümesindeki ilişkiler hedef tablosunda gösterildi. Ekosistem, SBOM, AI teknoloji seçimi ve Türkçe deney kabul ölçütleri açık kararlardır. [Aday kayıtları](../01-domain-research/domain-research-report.md).

## Doğrulama kriterleri

Yol haritasının üç kriteri kanıtla eşlenmeli. Her hedef en az bir BEN girdisine, mevcut aday kimliğine ve gelecekteki bir doğrulamaya bağlanmalı. Aşama inceleme durumu yönetim kayıtlarıyla tutarlı olmalı.

## Sınırlılıklar

Araç ve model kurulumları, ortak veri üzerinde performans deneyi, SBOM şema doğrulaması, lisans kararı replikasyonu ve Türkçe arayüz testi yapılmadı. Barındırılan GitHub hizmeti ve yaşayan kılavuzlar araştırma tarihindeki görünümleriyle değerlendirildi.

## Kaynakça

| Kimlik | Kaynak | Sürüm veya kapsam | Erişim |
|---|---|---|---|
| BEN-001 | [ORT profili](oss-review-toolkit-analysis.md) | 101.0.0 | 2026-12-14 |
| BEN-002 | [FOSSology profili](fossology-analysis.md) | 4.7.3 | 2026-12-14 |
| BEN-003 | [ScanCode profili](scancode-toolkit-analysis.md) | v33.0.0 | 2026-12-14 |
| BEN-004 | [Dependency Review profili](github-dependency-review-analysis.md) | Action v5.0.1 | 2026-12-14 |
| BEN-005 | [AI ve lisans literatürü](ai-license-analysis-literature.md) | Yedi yayın | 2026-12-14 |
| BEN-MTX-006 | [Karşılaştırma matrisi](benchmark-comparison-matrix.md) | 0.1 | 2026-12-14 |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Yazar / görev |
|---|---|---|---|
| 0.1 | 2026-12-14 | İlk belge incelemeye hazırlandı. | BEN-006 |
