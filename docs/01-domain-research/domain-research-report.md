# Bütünleşik Alan Araştırma Raporu

| Alan | Değer |
|---|---|
| Doküman kimliği | RES-009 |
| Başlık | Bütünleşik Alan Araştırma Raporu |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-14 |
| Güncellenme tarihi | 2026-12-14 |

## Amaç ve kapsam

Manifestten elde edilen bağımlılık bilgisinin nasıl lisans kanıtına dönüşeceğini, bu kanıtla hangi kararın verilebileceğini ve AI’nın nerede yardımcı olabileceğini açıklamak. Aşama 01’deki 14 RES görevi kapsanır.

## Problem ve girdiler

Ekipler bir bağımlılığın adını ve sürüm aralığını kolayca görebilir, ancak bu bilgi kullanılan artefaktı, geçerli istisnayı veya planlanan dağıtımın yükümlülüklerini her zaman göstermez. Proje, seçilecek ekosistemlere ait manifest girdisinden kanıtlanabilir lisans bulgusu ve gerekçeli rapor üretmeyi amaçlar. [Proje tanımı](../00-project-management/project-charter.md) · [CR-001](../00-project-management/change-requests/CR-001-ai-integration.md)

## Yöntem

Standartlar, lisans metinleri, araç belgeleri ve akademik yayınlar önceki görevlerde incelendi. Burada sonuçlar ortak karar adımlarına bağlandı, bulgu ve aday kimlikleri karşılaştırıldı ve araştırma planındaki tamamlanma kriterleri teslim edilen belgeler üzerinden kontrol edildi. [Araştırma planı](research-plan.md) · [Kaynak dizini](references.md)

## Bulgular ve teknik açıklama

1. **Önce bileşen ve kanıt kapsamı belirlenir.** SCA kayıtları manifest kısıtını, lockfile çözümünü, bilinen graf kenarını, paket sürümünü ve lisans beyanının kaynağını ayırır. SPDX veya CycloneDX SBOM bu verileri taşımaya yardımcı olabilir. Belgenin geçerliliği, envanterin tamlığını ispatlamaz. [SCA ve SBOM](sca-and-sbom.md) · [Biçim karşılaştırması](sbom-format-comparison.md)
2. **Sonra lisans ifadesi ve haklar çözümlenir.** Açık kaynak/freedom kavramları erişim ve izinleri birlikte ele alır. GPL istisnası, yalnız/later ayrımı ve lisans aileleri önemli ayrıntılardır. SPDX sözdizimi, OSI onayı ve bileşene hangi lisansın uygulanacağı ayrı kanıt ister. Örneğin WITH ifadesi geçerliyken istisna kapsamı belirsiz olabilir. [OSS temelleri](open-source-fundamentals.md) · [GNU, FSF ve Linux](gnu-fsf-linux.md) · [Lisans aileleri](license-taxonomy.md) · [SPDX ve OSI](spdx-and-osi.md)
3. **Uyumluluk senaryoya ve yöne bağlıdır.** Kaynak/ikili dağıtım, birleşik çalışma, değişiklik, ağ etkileşimi ve istisna sonucu etkiler. Teknik uyumluluk, uygulanabilir yükümlülük, yerine getirme kanıtı ve kurum kararı ayrı alanlarda tutulur. OpenChain ISO/IEC 5230 kurum sürecini ve kanıtı ele alır. ISO/IEC 18974 ayrı güvenlik güvence kapsamıdır. Bir analiz kaydı kurumsal uygunluk beyanı veya sertifikasyon sağlamaz. [Uyumluluk](license-compatibility.md) · [Yönetişim](openchain-and-governance.md)
4. **AI destekli açıklama alanı için sınır konur.** NLP sınıflandırma ve çıkarım adayları, LLM açıklama taslağı ve RAG sürümlü pasaj getirme için değerlendirilebilir. Tokenizasyon, bağlam sınırlaması ve benzerlik hataları nedeniyle madde ve istisna korunur. Doğrulanmamış AI çıktısı teknik veya kurumsal lisans kararını değiştiremez. [AI temelleri](ai-and-nlp-fundamentals.md) · [LLM ve Transformer](llm-and-transformer.md) · [RAG akışı](rag-architecture-concept.md)

### Doğrulanmış çerçeve, öneriler ve açık kararlar

| Tür | Sonuç |
|---|---|
| Kaynakla doğrulanan | Lisans hükümleri ve sürüm seçenekleri farklıdır. SPDX ifade kuralları ve OSI incelemesi farklı amaç taşır. OpenChain program kanıtı ister. Manifest ile kilit, farklı bilgileri temsil eder. |
| Tasarım önerisi | Sürümlü lisans kanıtı, gramerle ayrıştırma ve izlenebilir kural sonucu. Metadata ve sözcüksel erişim taban çizgisine karşı embedding/hibrit erişim. Kural tabanlı çekirdek + LLM + RAG seçeneği ve açıklamanın ayrı doğrulanması. |
| Açık karar | MVP ekosistemi ve SBOM formatı, lisans kapsamı, teknoloji yığını, yerel veya bulut model, veri saklama ve erişim yöntemi, onay yetkisi, değerlendirme eşikleri. Teknoloji seçimi SCP-005’e aittir. |

### Riskler ve değerlendirme

Eksik/çelişkili paket kanıtı yanlış kesinlik, yanlış sürüm erişimi kaynak kaybı, desteklenmeyen AI iddiası yanlış onay, hizmet kesintisi ise yanıt kaybı doğurabilir. İncelemeye yönlendirme ve sürümlü denetim izi bu riskler için aday kontrollerdir. AI veri aktarımı ve maliyet koşulları seçilen ortama göre değişir. Ortak doğrulanmış vakalarla kural tabanlı, yalnız LLM ve hibrit yaklaşımlar karşılaştırılacak. Yanlış ALLOW, çekimserlik, kaynak doğruluğu, gecikme ve maliyet ayrı raporlanacak. [Aday matrisi](ai-technology-comparison-matrix.md) · [Riskler](ai-reliability-and-evaluation.md) · [Deney planı](ai-evaluation-plan.md)

## Çıktılar ve ilgili gereksinimler ve kararlar

**14 araştırma görevi, 73 özgün bulgu ve 11 mevcut gereksinim adayı** izlenmiştir. Bu rapor yeni bulgu veya aday oluşturmaz. Aşağıdaki ters dizinde her aralık, özgün bulgu satırlarında o adaya bağlanan kimlikleri gösterir.

| Aday | Araştırmadan taşınan ihtiyaç | Bulgu izi |
|---|---|---|
| Aday-01 | Bileşen sürümüne bağlı lisans kanıtı | FND-001, FND-009, FND-035, FND-037, FND-043, FND-045, FND-048, FND-050, FND-057, FND-059, FND-061, FND-069 |
| Aday-02 | İzin, yükümlülük ve şartların ayrı kaydı | FND-002, FND-018, FND-020, FND-025, FND-027, FND-031, FND-039, FND-041, FND-052, FND-062 |
| Aday-03 | Ücretli OSS örneğinin doğru sınıflandırılması | FND-003 |
| Aday-04 | Eksik veya çelişkili kanıtın incelemeye gitmesi | FND-004, FND-016, FND-023, FND-032, FND-035, FND-042–FND-044, FND-050, FND-053, FND-058–FND-059, FND-061, FND-063–FND-064, FND-067–FND-068, FND-071 |
| Aday-05 | Kullanım ve dağıtım senaryosu | FND-005, FND-013, FND-019, FND-023, FND-028–FND-029, FND-035, FND-039, FND-044, FND-047–FND-048, FND-051, FND-058 |
| Aday-06 | Yükümlülük ve tetikleyici eylem | FND-006, FND-010, FND-014, FND-018, FND-020–FND-023, FND-025, FND-028–FND-029, FND-031, FND-036, FND-039–FND-041, FND-047, FND-052 |
| Aday-07 | Sınıflandırma ve kapsam tanımının açıklanması | FND-007, FND-017, FND-034, FND-038, FND-055–FND-056, FND-060, FND-070 |
| Aday-08 | Teknik sonuç ile kurum politikasının ayrımı | FND-008, FND-024, FND-027, FND-033, FND-038–FND-039, FND-044, FND-049, FND-051, FND-055, FND-063, FND-065, FND-068, FND-071 |
| Aday-09 | Ham ifade, kaynak ve sürümün korunması | FND-011–FND-012, FND-025, FND-030, FND-032, FND-035, FND-037, FND-042, FND-045–FND-046, FND-050, FND-054, FND-057, FND-060, FND-062, FND-066, FND-069–FND-070, FND-073 |
| Aday-10 | İstisnanın bağlı olduğu lisans ve kapsam | FND-015, FND-022, FND-030, FND-035, FND-040, FND-042, FND-053, FND-064, FND-067 |
| Aday-11 | Özelliğin kaynak, madde ve inceleme durumuna bağlanması | FND-026, FND-034, FND-036, FND-043, FND-045–FND-046, FND-051, FND-054, FND-056, FND-059–FND-060, FND-062–FND-070, FND-072–FND-073 |

## Doğrulama kriterleri ve Aşama 01 incelemesi

Aşağıdaki tablo araştırma planındaki sorular, kaynak dayanakları, çıktı ve sınırlılık kriterlerinin belge incelemesidir. Bulguların özgün dayanağı bağlantılı görevde yer alır.

| Görev ve teslim | Özgün bulgu aralığı | Kriter karşılığı ve açık nokta |
|---|---|---|
| [RES-001](open-source-fundamentals.md) | FND-001–FND-008 | Kavramlar, karşılaştırma ve kaynak dayanakları mevcut. GNU tanım sayfası doğrudan açılamadı; FSF dayanağı kayıtlı. Mermaid görsel kontrolü yapılmadı. |
| [RES-002](gnu-fsf-linux.md) | FND-009–FND-016 | Kronoloji, GPL ailesi, sürüm ve istisna dayanakları kayıtlı. GNU kaynak erişim sınırlılıkları ve Mermaid görsel kontrol eksikliği açık. |
| [RES-003](license-taxonomy.md) | FND-017–FND-026 | 12 lisans, karşılaştırma ve beş örnek bilgi kaydı mevcut. Bu analitik sınıflama proje kapsamıdır. Mermaid görsel kontrolü yapılmadı. |
| [RES-004](license-compatibility.md) | FND-027–FND-036 | 13 yönlü senaryo ve kural kaydı mevcut. İncelenen bağlam dışındaki çiftlere karar verilmedi. Kural testleri gelecekteki senaryolardır. |
| [RES-005](spdx-and-osi.md) | FND-037–FND-046 | SPDX 3.0.1, 2.3.1 karşılaştırması, sabit v3.29.0 veri ve 26 test adayı kayıtlı. Ayrıştırıcı testleri ve Mermaid görsel kontrolü yapılmadı. |
| [RES-006](openchain-and-governance.md) | FND-047–FND-056 | ISO/IEC 5230 madde eşleştirmeleri, örnek politika ve kanıt sınırı kayıtlı. Kurumsal uygulama veya sertifikasyon testi yapılmadı. |
| [RES-007](sca-and-sbom.md) | FND-057–FND-060 | Üç ekosistem ve iki SBOM biçimi karşılaştırıldı. Graf kavramsal. Paket taraması ve örnek SBOM üretimi yapılmadı. |
| [RES-010](ai-and-nlp-fundamentals.md) | FND-061–FND-063 | Yöntemler girdi, çıktı ve sınırlarla açıklandı. Projeye özel performans ölçümü yok. |
| [RES-011](llm-and-transformer.md) | FND-064–FND-065 | Transformer mimarisi ve üretim akışı kaynaklandırıldı. Model yürütme ve Mermaid görsel kontrolü yapılmadı. |
| [RES-012](rag-and-embeddings.md) | FND-066–FND-067 | Dört erişim yöntemi, kosinüs örneği ve pasaj kökeni taslağı kayıtlı. Arama kalitesi ve Mermaid görseli ölçülmedi. |
| [RES-013](ai-model-and-tool-comparison.md) | FND-068–FND-070 | Adaylar, USD fiyat gözlemi ve ölçütler kayıtlı. Türkçe performans ve gerçek maliyet ölçülmedi. Nihai seçim SCP-005’e bırakıldı. |
| [RES-014](ai-reliability-and-evaluation.md) | FND-071–FND-073 | On ölçüt ve üç kollu deney planlandı. Altın veri kabulü, eşikler, tekrar sayısı ve deney yürütümü açık. |
| [RES-008](glossary.md) | Sentez | Türkçe ve İngilizce sözlük ve kaynak dizini hazır. Eski erişim ve sürüm eksikleri işaretli. |
| [RES-009](domain-research-report.md) | Sentez | Önceki görevler ve aday ilişkileri sentezlendi. Kullanıcı incelemesi bekleniyor. |

RES-008’in [sözlüğü](glossary.md) ve [kaynak dizini](references.md), terim ve kanıtların ortak başvuru noktalarıdır. Araştırma çıktıları incelemeye hazırdır. Aşama 01, kullanıcı incelemesi tamamlanana kadar açık kalır.

## Sınırlılıklar

Belge araştırması, kaynak erişimi ve seçilmiş örneklerle sınırlıdır. Görsel diyagram doğrulaması, ayrıştırıcı ve paket/SBOM deneyleri, AI değerlendirmesi ve teknoloji karşılaştırmasının uygulamalı ölçümleri yürütülmedi. Önceki grup geçişleri paylaşılan sonuç raporlarına dayanır. Her kaynak erişimi [dizinde](references.md) erişim veya sürüm notuyla izlenir. Bu rapor kesin hukuki görüş içermez.

## Kaynakça

[RES-008 birleştirilmiş kaynakçası](references.md) ve araştırma denetimi tablosundaki birincil çalışma kayıtları.

## Değişiklik geçmişi

| Sürüm | Tarih | Açıklama | Görev |
|---|---|---|---|
| 0.1 | 2026-12-14 | İlk araştırma çıktısı incelemeye sunuldu. | RES-009 |
