# Proje İlerleme Günlüğü

| Alan | Değer |
|---|---|
| Doküman kimliği | PM-LOG-001 |
| Sürüm | 0.2.50 |
| Durum | Aktif |
| Güncellenme tarihi | 2026-12-20 |

Bu günlük yalnızca repository geçmişi veya gerçekleştirilen kontrollerle desteklenen sonuçları kaydeder.

| Görev | Tarih | Durum | Gerçekleştirilen işlem / kanıt |
|---|---|---|---|
| ENV-000 | 2026-12-13 öncesi | Tamamlandı | Git geçmişindeki `Initial commit` ile repository ve ilk `README.md` oluşturulmuş; `main` ve `origin/main` üzerinde doğrulanmıştır. Kesin oluşturma sürecine ilişkin ek kayıt bulunmamaktadır. |
| ENV-001 | 2026-12-13 | Tamamlandı | Repository kökü, `origin`, `main`, temiz çalışma ağacı, README, gizlilik korunarak Git kimliği yapılandırması, araç envanteri ve `git ls-remote` ile GitHub erişimi doğrulandı. Sonuçlar `environment-report.md` içinde kayıtlıdır. |
| ENV-002 | 2026-12-13 | Tamamlandı | Kalıcı proje ve Git çalışma kuralları kök `AGENTS.md` içinde tanımlandı. |
| ENV-003 | 2026-12-13 | Tamamlandı | Dokümantasyon klasörleri, başlangıç belgeleri, yer tutucu README'ler, şablon ve kök proje dosyaları oluşturuldu. |
| ENV-004 | 2026-12-13 | Tamamlandı | Proje tanımlama belgesi, ayrıntılı yol haritası, ortam raporu, doküman envanteri ve dört GitHub Issue şablonu oluşturuldu. |
| ENV-005 | 2026-12-13 | Tamamlandı | Sohbetler arası devamlılık için `handover.md` ve Aşama 01 için yalnızca araştırma planı oluşturuldu. |
| ENV-006 | 2026-12-13 | Tamamlandı | Tüm içerik kontrolleri geçti. `fab0017` commit'i normal push ile `origin/main` adresine gönderildi; fetch sonrası yerel ve uzak commit kimlikleri eşit, branch farkı `0/0` ve çalışma ağacı temiz olarak doğrulandı. |

## ENV-006 doğrulama kaydı

| Kontrol | Sonuç |
|---|---|
| Zorunlu klasör ve dosyalar | Başarılı |
| Markdown iç bağlantıları | Başarılı — 24 Markdown dosyası kontrol edildi |
| Doküman envanteri | Başarılı — 20 kayıt ve 20 dosya eşleşti |
| Görev kimlikleri ve durumlar | Başarılı — ENV-000–ENV-006 ve RES-001–RES-009 kayıtları gözden geçirildi |
| Gizli bilgi örüntü taraması | Başarılı — bulgu yok |
| `LICENSE` yokluğu | Başarılı — dosya oluşturulmadı |
| `git diff --check` | Başarılı |
| İlk push denemesi | Başarısız — GitHub özel e-posta koruması commit'i reddetti; uzak branch değişmedi |
| Düzeltme | Yayımlanmamış commit, repository yapılandırmasını değiştirmeden GitHub no-reply e-postasıyla yeniden oluşturuldu |
| Ana commit | `fab0017` — `chore: initialize project documentation and engineering workflow` |
| Normal push | Başarılı — `origin/main` |
| Push sonrası doğrulama | Başarılı — `HEAD` = `origin/main` = `fab0017b672e1aba65f6cd659417a2b2129bdcf1`; fark `0/0`; çalışma ağacı temiz |

## CR-001 kapsam değişikliği

14 Aralık 2026 tarihli öğretim elemanı görüşmesinde bildirilen AI entegrasyonu ve teknoloji açıklama beklentileri [CR-001](change-requests/CR-001-ai-integration.md) kaydına işlendi. RES-010–RES-014 planlandı ve teknoloji öğrenme şablonu eklendi. Teknik karar durumu açık.

Belge kontrolünde 14 araştırma kimliği ve sırası, mevcut araştırma durumları, öğrenme şablonunun 14 alanı, envanter ve Markdown iç bağlantıları doğrulandı.

## Grup 1 araştırma teslimi

14 Aralık 2026. CR-001 kaydı doğrulandı ve eksik [PLAN-001](PLAN-001-roadmap-baseline.md) referansı mevcut sıra ve Grup 1 talimatına göre kaydedildi.

| Görev | Durum | Kanıt |
|---|---|---|
| RES-006 | Önceki teslim doğrulandı, incelemeye hazır | Üç belge `ea4e820` teslimiyle eşleşiyor. ISO/IEC 5230 için 13 alt madde, örnek politika, denetim izi ve sertifikasyon sınırı kayıtlı. |
| RES-007 | İncelemeye hazır | [SCA ve SBOM araştırması](../01-domain-research/sca-and-sbom.md) ve iki destek belgesi. |
| RES-010 | İncelemeye hazır | [AI ve NLP temelleri](../01-domain-research/ai-and-nlp-fundamentals.md). |

Belge kontrolünde sabit yol haritası ve CR-001, önceki RES-006 teslimi, dört yeni araştırma belgesi, görev sırası, 30 kaynak kimliği, yedi bulgu, mevcut aday ilişkileri, envanter ve Markdown bağlantıları doğrulandı. Bağımlılık grafı metinsel olarak kontrol edildi. Görsel doğrulama, paket taraması, SBOM üretimi veya AI ölçümü yapılmadı.

## Grup 2 araştırma teslimi

Grup 1’den Grup 2’ye geçiş, paylaşılan sonuç raporunun incelenmesine dayanır.

| Görev | Durum | Çıktı |
|---|---|---|
| RES-011 | İncelemeye hazır | [LLM ve Transformer](../01-domain-research/llm-and-transformer.md). |
| RES-012 | İncelemeye hazır | [RAG ve embedding](../01-domain-research/rag-and-embeddings.md), [kavramsal akış](../01-domain-research/rag-architecture-concept.md). |
| RES-013 | İncelemeye hazır | [Model ve araç karşılaştırması](../01-domain-research/ai-model-and-tool-comparison.md), [aday matrisi](../01-domain-research/ai-technology-comparison-matrix.md). |

Beş şablon, 27 yeni kaynak, yedi bulgu, mevcut aday ilişkileri, iki Mermaid akışının metinsel yapısı, kosinüs ve ücret hesapları, görev sırası, envanter ve Markdown bağlantıları doğrulandı. Mermaid görsel kontrolü ve model performans ölçümü yapılmadı.

## Grup 3 araştırma teslimi

Grup 2 sonuç raporu incelendi ve Grup 3’e geçiş uygun bulundu. İnceleme paylaşılan sonuç raporuna dayanır.

| Görev | Durum | Çıktı |
|---|---|---|
| RES-014 | İncelemeye hazır | [Güvenilirlik araştırması](../01-domain-research/ai-reliability-and-evaluation.md) ve [deney planı](../01-domain-research/ai-evaluation-plan.md). |
| RES-008 | İncelemeye hazır | [Kavram sözlüğü](../01-domain-research/glossary.md) ve [kaynak dizini](../01-domain-research/references.md). |
| RES-009 | İncelemeye hazır | [Bütünleşik rapor](../01-domain-research/domain-research-report.md) ve 14 görev için kriter kontrolü. |

Beş belge şablonu, 14 görev ve kriter karşılığı, 73 bulgu ile 11 adayın ilişkileri, 111 kaynak kimliği, 56 terim, 10 ölçüt, üç deney kolu, yedi temsili vaka, envanter ve Markdown bağlantıları kontrol edildi. Deney ve ücretli API çağrısı yürütülmedi. Yol haritası değişmedi.

## Önceki araştırma doğrulama kayıtları

RES-006 belge kontrolünde ISO/IEC 5230:2020 §§3.1–3.6 altındaki 13 eşleştirme, sekiz kaynak kaydı, FND-047–FND-056, örnek politika kararları, denetim izi alanları, Mermaid akışının metinsel yapısı, Markdown bağlantıları ve belge envanteri doğrulandı. Mermaid görsel doğrulaması yapılmadı.

RES-005 belge kontrolünde üç şablon ve envanter kaydı, 26 senaryo, FND-037–FND-046, kaynak ve aday kimlikleri, Markdown bağlantıları ve Mermaid AST'nin metinsel yapısı doğrulandı. SPDX License List v3.29.0 sabit JSON verisinde 10 örnek kimlik ve Linux-syscall-note istisnası kontrol edildi. Senaryolar gelecekteki test adaylarıdır. Mermaid görsel kontrolü yapılmadı.

RES-004 belge kontrolünde üç şablon ve envanter kaydı, 13 matris ve kural eşleşmesi, dört teknik durum, FND-027–FND-036, kaynak ve aday kimlikleri ile Markdown bağlantıları doğrulandı. Kural kayıtlarındaki gelecekteki testler belge içeriği olarak incelendi.

RES-003 tesliminde 12 SPDX kimliği ve OSI onay alanı, üç tablonun 36 lisans satırı, 14 veri alanı, beş kavramsal kayıt, kaynak ve bulgu kimlikleri, Markdown bağlantıları ve belge envanteri kontrol edildi. Mermaid bağlantılarının metinsel yapısı doğrulandı. Görsel doğrulama yapılmadı.

RES-001 sonuç raporu üzerinden incelendi ve geçiş uygun bulundu. RES-001 Mermaid görsel doğrulaması yapılmadı. RES-002’ye ilişkin geçiş kararı paylaşılan sonuç raporunun incelemesine dayanır. ChatGPT dokümanın tam metnini doğrudan incelemedi. Mermaid görsel doğrulaması yapılmadı. RES-003 geçiş kararı paylaşılan sonuç raporunun incelemesine dayanıyor. RES-003 Mermaid görsel doğrulaması yapılmadı. RES-004 sonuç raporu incelendi ve RES-005’e geçiş uygun bulundu. RES-005 geçiş kararı paylaşılan sonuç raporunun incelemesine dayanıyor. RES-005 Mermaid görsel doğrulaması ve ayrıştırıcı testleri yapılmadı. RES-006 incelemeye hazır. RES-007 ve RES-010 Grup 1’de incelemeye hazır. RES-011, RES-012 ve RES-013 incelemeye hazır. RES-014, RES-008 ve RES-009 incelemeye hazır.

## Aşama 01 kapanışı ve Aşama 02 başlangıcı

Aşama 01 sonuç raporu 14 Aralık 2026’da kullanıcı tarafından incelendi ve Aşama 02’ye geçiş uygun bulundu. İnceleme paylaşılan sonuç raporuna dayanır. Gerçekleştirilmeyen Mermaid görsel doğrulamaları doküman ve tasarım doğrulamasına, ayrıştırıcı ve paket/SBOM testleri uygulama ve test çalışmalarına, arama/model ölçümleri ve AI deneyi ilgili yapılabilirlik ve değerlendirme çalışmalarına bırakıldı.

Aşama 02 Benchmark Grup 1, önceki alan araştırmasını girdi alarak başlatıldı. Belgelenmiş özellikler ve çalıştırma gerektiren doğrulamalar ayrı kaydedildi.

| Görev | Durum | Belge |
|---|---|---|
| BEN-001 | İncelemeye hazır | [OSS Review Toolkit](../02-benchmark/oss-review-toolkit-analysis.md) |
| BEN-002 | İncelemeye hazır | [FOSSology](../02-benchmark/fossology-analysis.md) |
| BEN-003 | İncelemeye hazır | [ScanCode Toolkit](../02-benchmark/scancode-toolkit-analysis.md) |

[Ortak ölçütler](../02-benchmark/README.md#ortak-ölçütler) BEN-006 için kaydedildi. Araç çalıştırma, performans ve çıktı şema testleri yürütülmedi.

Üç belge için şablon ve görev durumu, 32 kaynak kaydı, mevcut gereksinim adayı ilişkileri, beş ortak ölçüt, Markdown bağlantıları, belge envanteri ve Git değişiklik kapsamı kontrol edildi. Açılamayan kaynak görünümleri ve sürümsüz kılavuzların sınırları ilgili belgelerde kaydedildi.

## Benchmark Grup 2 teslimi

Benchmark Grup 1 sonuç raporu incelendi ve Grup 2’ye geçiş uygun bulundu. İnceleme paylaşılan sonuç raporuna dayanır.

| Görev | Durum | Çıktı |
|---|---|---|
| BEN-004 | İncelemeye hazır | [GitHub Dependency Review](../02-benchmark/github-dependency-review-analysis.md) |
| BEN-005 | İncelemeye hazır | [AI destekli lisans literatürü](../02-benchmark/ai-license-analysis-literature.md) |
| BEN-006 | İncelemeye hazır | [Karşılaştırma matrisi](../02-benchmark/benchmark-comparison-matrix.md) ve [benchmark değerlendirme raporu](../02-benchmark/benchmark-analysis-report.md) |

Aşama 02’nin seçim yöntemi, kanıtlar ve karşılaştırma sonucu kriterleri belge düzeyinde karşılandı. Kriter dayanakları ve doğrulama sınırlılıkları BEN-006’da kayıtlı.

Dört şablon, 20 yeni kaynak kaydı ve sürüm bilgileri, görev ile aday kimlikleri, 88 matris hücresi, doküman envanteri, Markdown bağlantıları ve Git değişiklik kapsamı kontrol edildi. Yayıncı erişim sınırlılıkları BEN-005’te kaydedildi. Araç çalıştırma ve deney replikasyonu yapılmadı.

## Aşama 02 kapanışı ve Aşama 03 başlangıcı

Aşama 02 sonuç raporu 14 Aralık 2026’da kullanıcı tarafından incelendi ve Aşama 03’e geçiş uygun bulundu. İnceleme paylaşılan sonuç raporuna dayanır. Benchmark doküman temelliydi. Araçlar üzerinde çalışma zamanı deneyi, performans ölçümü veya çıktı şeması testi yapılmadı. [Benchmark değerlendirme raporu](../02-benchmark/benchmark-analysis-report.md).

| Görev | Durum | Çıktı |
|---|---|---|
| SCP-001 | İncelemeye hazır | [Problem tanımı ve hedef kullanıcılar](../03-requirements/problem-definition-and-target-users.md) |
| SCP-002 | İncelemeye hazır | [Yapılabilirlik çalışması](../03-requirements/feasibility-study.md) |
| SCP-003 | İncelemeye hazır | [Manifest ekosistemi seçimi](../03-requirements/manifest-ecosystem-selection.md) ve [ADR-001](../adr/ADR-001-manifest-ecosystem.md) |

Tek ekosistemli modüler çekirdek koşullu olarak yapılabilir bulundu. npm, `package.json` ve v2/v3 `package-lock.json` ile başlangıç için önerildi. ADR-001 öneri durumunda. Nihai kapsam onayı SCP-009’a aittir.

Dört belge şablonu, 12 teknik kaynak, sekiz ekosistem ölçütü, beş yapılabilirlik boyutu, üç temsili API hesabı, aday ve risk kimlikleri, envanter, Markdown bağlantıları ve Git değişiklik kapsamı kontrol edildi. Ayrıştırıcı ve model çalıştırılmadı. API harcaması veya performans ölçümü yapılmadı.

## Kapsam Grup 2 teslimi

SCP-001–SCP-003 sonuç raporu 14 Aralık 2026’da kullanıcı tarafından incelendi ve Kapsam Grup 2’ye geçiş uygun bulundu. İnceleme paylaşılan sonuç raporuna dayanır.

| Görev | Durum | Çıktı |
|---|---|---|
| SCP-004 | İncelemeye hazır | [Yazılım teknoloji seçimi](../03-requirements/software-technology-selection.md) ve [ADR-002](../adr/ADR-002-software-technology-stack.md) |
| SCP-005 | İncelemeye hazır | [AI ve RAG seçimi](../03-requirements/ai-technology-selection.md) ve [ADR-003](../adr/ADR-003-ai-and-rag-approach.md) |
| SCP-006 | İncelemeye hazır | [MVP kapsamı](../03-requirements/mvp-scope-definition.md) |

Modüler monolit ve katmanlı mimari için yazılım taban çizgisi önerildi. AI tarafında birincil aday `gpt-6-luna`, alternatif `gemini-3.5-flash-lite`. İlk belge erişimi SPDX kimliği, sürüm ve madde ile yapılır. ADR-002 ve ADR-003 öneri durumundadır. Nihai MVP kapsamı SCP-009’da onaya sunulacaktır.

Beş belge şablonu, 38 resmî kaynak bağlantısı, sürüm ve lisans dayanakları, altı temsili maliyet hesabı, 11 gereksinim adayı, envanter, Markdown bağlantıları ve Git kapsamı kontrol edildi. Yerel araç envanteri okuma amaçlı doğrulandı. Kurulum, ücretli API isteği, çalışma zamanı uyumluluk testi veya model performans ölçümü yapılmadı.

## Kapsam Grup 3 teslimi

SCP-004–SCP-006 sonuç raporu 15 Aralık 2026’da kullanıcı tarafından incelendi ve Kapsam Grup 3’e geçiş uygun bulundu. İnceleme paylaşılan sonuç raporuna dayanır.

| Görev | Durum | Çıktı |
|---|---|---|
| SCP-007 | İncelemeye hazır | [Risk kaydı](../03-requirements/risk-register.md) ve [başarı kriterleri](../03-requirements/project-success-criteria.md). |
| SCP-008 | İncelemeye hazır | [28 teknoloji ve yöntem öğrenme kartı](../03-requirements/technology-study/README.md). |
| SCP-009 | Onay bekliyor | [Kapsam ve teknoloji taban çizgisi](../03-requirements/scope-and-technology-baseline.md). |

Aşama 03’ün dahil/hariç kapsam, kısıt ve risk yanıtı kriterleri belge düzeyinde karşılandı. Bu teslimde ADR-001–ADR-003 öneri durumuyla incelemeye sunuldu.

Dört doküman şablonu, 28 kartın 14 alanı, 13 risk, yedi başarı hedefi, 11 gereksinim adayı, üç ADR durumu, doküman envanteri, Markdown bağlantıları ve Git kapsamı kontrol edildi. Başarı hedefleri planlandı. Uygulama, test, sunum provası ve API kullanımı bu görevde yürütülmedi.

## Aşama 03 kapanışı ve Aşama 04 başlangıcı

Kullanıcı 15 Aralık 2026’da SCP-009 kapsam taban çizgisini, ADR-001 ve ADR-002’yi onayladı. ADR-003, API erişimi, maliyet ve model doğrulamasına bağlı olarak koşullu onaylandı. Dahil/hariç kapsam, kısıtlar ve risk yanıtları belge düzeyinde doğrulandı. Aşama 03 kapatıldı. Açık çalışma zamanı, sürüm ve yapay zekâ doğrulamaları [SCP-009 taban çizgisinde](../03-requirements/scope-and-technology-baseline.md) izlenir.

## Gereksinim Grup 1 teslimi

Aşama 04, onaylı kapsam üzerinden başladı.

| Görev | Durum | Belge |
|---|---|---|
| REQ-001 | İncelemeye hazır | [Paydaş ve kullanıcı analizi](../03-requirements/stakeholder-and-user-analysis.md) |
| REQ-002 | İncelemeye hazır | [Gereksinimlerin türetilmesi](../03-requirements/requirements-derivation.md) |
| REQ-003 | İncelemeye hazır | [Fonksiyonel gereksinimler](../03-requirements/functional-requirements.md) |

73 bulgu ve 11 aday yeniden kullanıldı. 39 fonksiyonel gereksinim yazıldı. 38’i çekirdek MVP davranışı, biri koşullu canlı AI erişimidir. Gereksinimler incelemeye hazırdır.

Üç şablon, 73 bulgunun 11 adayla eşleşmesi, 39 FR, 13 risk bağlantısı, dört onay durumu, kapsam, envanter, Markdown bağlantıları ve Git değişiklikleri kontrol edildi. Uygulama testi, kullanıcı görüşmesi ve model API çağrısı yapılmadı.

## Gereksinim Grup 2 teslimi

REQ-001–REQ-003 sonuç raporu 15 Aralık 2026’da incelendi ve Gereksinim Grup 2’ye geçiş uygun bulundu. İnceleme paylaşılan sonuç raporuna dayanır.

| Görev | Durum | Çıktı |
|---|---|---|
| REQ-004 | İncelemeye hazır | [15 fonksiyonel olmayan gereksinim](../03-requirements/non-functional-requirements.md) |
| REQ-005 | İncelemeye hazır | [14 AI gereksinimi](../03-requirements/ai-requirements.md) |
| REQ-006 | İncelemeye hazır | [Sekiz kullanım senaryosu](../03-requirements/use-cases.md) ve [sekiz kullanıcı hikâyesi](../03-requirements/user-stories.md) |

SCP-007 hedefleri korundu. FR-030 kimliği ve 39 FR korunarak canlı AI entegrasyonunun zorunlu teslim hedefi olduğu açıklandı. ADR-003’ün koşullu onayı ve sağlayıcı sırası geçerli. API erişimi, maliyet, model ve çalışma ortamı doğrulamaları açık.

Dört şablon, 39 FR kimliği, 15 NFR, 14 AI-R, sekiz UC, sekiz US, ölçüm hedefleri, kaynak ve gereksinim izleri, 106 envanter kaydı, 152 yerel bağlantı ve Git kapsamı kontrol edildi. Uygulama testi ve API çağrısı yapılmadı.

## Gereksinim Grup 3 teslimi

REQ-004–REQ-006 sonuç raporu 15 Aralık 2026’da incelendi ve Gereksinim Grup 3’e geçiş uygun bulundu. İnceleme paylaşılan sonuç raporuna dayanır.

| Görev | Durum | Belge |
|---|---|---|
| REQ-007 | İncelemeye hazır | [Kabul kriterleri](../03-requirements/acceptance-criteria.md) |
| REQ-008 | İncelemeye hazır | [Gereksinim izlenebilirlik matrisi](../03-requirements/requirements-traceability-matrix.md) |
| REQ-009 | İncelemeye hazır | [Yazılım gereksinimleri belirtimi](../03-requirements/software-requirements-specification.md) |

39 FR, 15 NFR ve 14 AI-R için 39 AC tanımlandı. 73 araştırma bulgusu ve 11 adayın izi, sekiz UC ve sekiz US ile korundu. Aşama 04’ün benzersiz kimlik, kaynak ve doğrulanabilirlik ölçütleri belge düzeyinde karşılandı. Kullanıcı incelemesi bekleniyor. Canlı AI teslim hedefi ve ADR-003’ün açık koşulları korunuyor.

Üç şablon, gereksinim–AC eşleşmeleri, açık ve sınır durumları, envanter, 143 yerel Markdown bağlantısı ve Git değişiklik kapsamı kontrol edildi. 68 gereksinimin tümünde kaynak ve AC mevcut. SCP-007 eşikleri korundu. Uygulama ve kabul testleri yürütülmedi.

## Aşama 04 kapanışı ve Aşama 05 başlangıcı

Kullanıcı 15 Aralık 2026’da Aşama 04’ü paylaşılan sonuç raporu üzerinden belge düzeyinde kabul etti. Gereksinim aşaması kapatıldı ve onaylı gereksinimler üzerinden Aşama 05 başlatıldı. Uygulama, kabul testleri ve canlı AI doğrulaması ilgili sonraki aşamalara bırakıldı.

## Tasarım Grup 1 teslimi

| Görev | Durum | Belge |
|---|---|---|
| DES-001 | İncelemeye hazır | [Sistem mimarisi](../04-architecture/system-architecture-design.md) |
| DES-002 | İncelemeye hazır | [Modüler ve katmanlı mimari](../04-architecture/modular-layered-architecture.md) |
| DES-003 | İncelemeye hazır | [UML ve süreç diyagramları](../05-design/uml-and-process-diagrams.md) |

13 modül ve altı diyagram, 68 gereksinim ve 39 kabul kriterine bağlandı. Katmanlı modüler monolit, bağımsız teknik ve politika kararları, yazma yetkisi bulunmayan AI açıklama akışı ve değiştirilebilir sağlayıcı portu belgelendi.

Canlı entegrasyon için sağlayıcı erişimi, bütçe ve model doğrulaması açık. Hedef ortam, yama sürümleri ve dosya boyutu, süre ve token sınırları açık. Uç nokta sözleşmeleri, veri şeması ve dağıtım ayrıntıları sonraki tasarım görevlerinde ele alınacak.

Üç dokümanın şablonu, modül ve diyagram kimlikleri, RTM kapsamı, Markdown bağlantıları, envanter ve Git değişiklik kapsamı denetlendi. Mermaid kaynakları metinsel olarak kontrol edildi. Görsel doğrulama ve uygulama testleri yapılmadı.

## Tasarım Grup 2 teslimi

Kullanıcı 15 Aralık 2026’da DES-001–DES-003 sonuç raporunu inceledi ve Tasarım Grup 2’ye geçişi uygun buldu. İnceleme paylaşılan sonuç raporuna dayanır.

| Görev | Durum | Belge |
|---|---|---|
| DES-004 | İncelemeye hazır | [SQLite veri tabanı](../05-design/database-design.md) ve [veri sözlüğü](../05-design/data-dictionary.md) |
| DES-005 | İncelemeye hazır | [REST API tasarımı](../05-design/api-design.md) |
| DES-006 | İncelemeye hazır | [Manifest ve bağımlılık analizi algoritması](../05-design/manifest-dependency-analysis-design.md) |

SQLite modeli 12 tablo, REST sözleşmesi sekiz endpoint içerir. npm algoritması konum indeksinden kanıtlanabilen ilişkileri çıkarır ve BFS ile rolleri belirler. Veri, API ve algoritma tasarımı 37 kabul kriterine bağlandı. Saklama süresi ve erişim, hedef ortam, dosya boyutu ve ayrıştırma sınırları, süre, sayfalama, token, bütçe ve sağlayıcı doğrulamaları açıktır.

Dört şablon, tablo ve endpoint kimlikleri, ER kardinaliteleri, örnek JSON, tasarımlar arası veri ve hata sözleşmeleri, RTM, envanter ve yerel bağlantılar belge düzeyinde kontrol edildi. Mermaid görsel doğrulaması, uygulama ve API çağrısı yapılmadı.

## Tasarım Grup 3 teslimi

Kullanıcı 15 Aralık 2026’da DES-004–DES-006 sonuç raporunu ve paylaşılan tasarım belgelerini inceledi. Tasarım Grup 3’e geçişi uygun buldu.

| Görev | Durum | Belge |
|---|---|---|
| DES-007 | İncelemeye hazır | [SPDX normalizasyonu ve ayrıştırma](../05-design/spdx-normalization-and-parser-design.md) |
| DES-008 | İncelemeye hazır | [Sürümlü lisans bilgi tabanı](../05-design/license-knowledge-base-design.md) |
| DES-009 | İncelemeye hazır | [Teknik uyumluluk ve politika motoru](../05-design/rule-based-policy-engine-design.md) |

SPDX 3.0.1 için sınırlandırılmış özyinelemeli iniş referans algoritması, 12 lisans için sürümlü madde erişimi ve ayrı teknik/kurum kuralları tanımlandı. 13 kabul kriterine ayrıntılı tasarım izi eklendi. Ayrıştırıcı kütüphanesi ve sürümü, yürütüm sınırları, ilk etkin bilgi ve kural/politika paketleri ile önceki ortam ve sağlayıcı doğrulamaları açık.

Şablonlar, 12 lisansın kaynak kimlikleri, SPDX örnek AST’si, karar durumları ve tasarımlar arası sözleşmeler belge düzeyinde kontrol edildi. SQLite bileşik anahtar, AI rezervasyon kurtarma ve npm semver doğrulama izleri mevcut AC kayıtlarına bağlı kaldı. Veri yükleme, API çağrısı ve test yürütümü yapılmadı.

## Tasarım son grup teslimi

Kullanıcı 15 Aralık 2026’da DES-007–DES-009 sonuç raporunu ve paylaşılan belgeleri inceledi. Tasarımın son çalışma grubuna geçişi uygun buldu.

| Görev | Durum | Belge |
|---|---|---|
| DES-010 | İncelemeye hazır | [LLM ve RAG mimarisi](../05-design/llm-and-rag-architecture-design.md) |
| DES-011 | İncelemeye hazır | [AI çıktı doğrulama ve güvenlik](../05-design/ai-output-validation-and-security-design.md) |
| DES-012 | İncelemeye hazır | [Türkçe web prototipi](../05-design/web-ui-prototype-design.md) |
| DES-013 | İncelemeye hazır | [Test stratejisi](../06-testing/test-strategy.md) ve [sistem taban çizgisi](../05-design/system-design-baseline.md) |

DES-010–DES-013 incelemeye hazır. Sürümlü madde erişimi, AI yayın doğrulaması ve rezervasyon kurtarma, sekiz endpoint’e bağlı Türkçe wireframe ve test stratejisi belgelendi. Aşama 05’in 13 tasarım görevi, 68 gereksinim ve 39 kabul kriteri taban çizgisine bağlandı. Aşama 05 kullanıcı incelemesine hazır. Hedef ortam, sürüm yamaları, ilk etkin veri ve kural paketi, sayısal sınırlar, sağlayıcı erişimi ve maliyet doğrulaması açık.

Beş şablon, 13 görev, sekiz endpoint, 39 AC test planı, SCP-007 ölçütleri, güvenlik ve rezervasyon sözleşmeleri, bağlantılar ve envanter belge düzeyinde denetlendi. Uygulama testi, canlı API çağrısı ve görsel doğrulama yapılmadı.

## Aşama 05 onayı ve Aşama 06 başlangıcı

Kullanıcı, DES-013 sistem tasarımı taban çizgisi v0.1’i 15 Aralık 2026’da belge düzeyinde onayladı. Aşama 05 kapatıldı ve açık geliştirme önkoşulları korunarak Aşama 06 başlatıldı. ADR-003’ün koşullu onayı geçerlidir. Canlı sağlayıcı erişimi, model ve maliyet doğrulaması beklemededir. [Onaylanan tasarım taban çizgisi](../05-design/system-design-baseline.md).

## Geliştirme Grup 1 teslimi

DEV-001–DEV-003 tamamlandı. macOS 27.2.1 ARM64 üzerinde CPython 3.13.18 proje içine kuruldu ve SHA-256 ile doğrulandı. Sanal ortamda pip 26.3.1, Python SQLite 3.55.0, FastAPI 0.168.1, Pydantic 2.14.4, Uvicorn 0.57.0, Pytest 9.2.0 ve node-semver 0.9.1 kullanıldı. Sistem Python’u 3.9.6 ve SQLite CLI 3.54.0; Git 2.54.0.

| Görev | Gerçek koşu ve sonuç |
|---|---|
| DEV-001 | 1 smoke testi geçti. Uvicorn localhost /health yanıtı ve SQLite bellek içi okuma/yazma doğrulandı. pip check temiz. |
| DEV-002 | 17 manifest ve sınır testi geçti. |
| DEV-003 | İlk koşu 48 geçti, 1 kaldı. Link hedefinin Git kısaltması gibi değerlendirilmesi düzeltildi. Tekrar koşusunda 49 test geçti. Python semver sonucu yerel npm 11.17.0 / node-semver 7.8.4 ile 594 karşılaştırmada eşleşti. |
| Grup | Backend testlerinin tamamı 67 geçti. npm girdilerinden dış ağ/komut çalıştırılmadı. |

8 MiB dosya ve 64 JSON derinliği yerel varsayımlardır. Nihai eşikler, diğer platformlar, etkin veri/kural paketi, kalıcı veri ve canlı AI doğrulamaları açıktır. [Çalıştırma rehberi](../../backend/README.md) ve [izlenebilirlik](../03-requirements/requirements-traceability-matrix.md#uygulama-ve-birim-test-izleri--dev-001dev-003).

## Geliştirme Grup 2 teslimi

Kullanıcı 15 Aralık 2026’da DEV-001–DEV-003 sonuç raporunu inceledi ve Geliştirme Grup 2’ye geçişi uygun buldu.

| Görev | Koşu ve sonuç |
|---|---|
| DEV-004 | 12 çevrimdışı Registry testi geçti. Ek olarak tek genel npm isteğinde is-number@7.0.0, FOUND ve MIT bildirimi doğrulandı. |
| DEV-005–DEV-006 | 45 SPDX testi geçti. NRM-001–NRM-026 kimlikleri otomatik vakalara bağlı. Digest, kanıt çelişkisi, öncelik ve sınırlar denetlendi. |
| Regresyon ve toplam | Eski 67 test, yeni 57 test, toplam 124 başarılı. npm semver 7.8.4 ile 594 karşılaştırma eşleşti. pip check temiz. |

SPDX yayım commit’i `31ba1a50e5397e00a304dbadc76531740e89ee48`. [SPDX kaynak ve özetleri](../../backend/app/domain/spdx_data/sources.json), [güncel RTM](../03-requirements/requirements-traceability-matrix.md#uygulama-ve-birim-test-izleri--dev-004dev-006).

Tam metin eşleştirmesi, özel referans metninin doğrulanması, etkin bilgi tabanı ve canlı AI koşulları açık. Registry ve SPDX sınırları yerel varsayımlardır.

## Geliştirme Grup 3 teslimi

DEV-004–DEV-006 tesliminin paylaşılan sonuç raporu ve kod örnekleri üzerinden incelendiği 15 Aralık 2026’da kaydedildi.

| Görev | Koşu ve sonuç |
|---|---|
| DEV-007 | 11 bilgi tabanı ve SQLite testi geçti. 12 lisans, bir ayrı istisna ve 50 pasaj için sabit SPDX metni, kaynak geçmişi ve SHA-256 kaydedildi. |
| DEV-008–DEV-009 | 40 teknik/politika testi geçti. İlk koşuda CMP-013 genel GPL etiketini kural eksikliği olarak gösterdi. Aile adı normalizasyonu düzeltilerek kanıt belirsizliği ayrıldı. CMP-001–CMP-013 ve yanlış ALLOW sınamaları geçti. |
| Grup | 124 önceki test ve 51 yeni test geçti. Toplam 175. pip check temiz. |

[Kaynak geçmişi](../../backend/app/infrastructure/knowledge_data/seed.json), [çalıştırma](../../backend/README.md#bilgi-tabanı-ve-karar-değerlendirmesi), [RTM](../03-requirements/requirements-traceability-matrix.md#uygulama-ve-birim-test-izleri--dev-007dev-009).

Ek hukuki senaryolar ve istisnalar, gerçek kurum politikası, analiz/karar sonuçlarının kalıcı saklanması ve tam kabul koşusu açık. ADR-003 koşullu.

## Geliştirme Grup 4 teslimi

DEV-007–DEV-009 teslimi 15 Aralık 2026’da paylaşılan sonuç raporu ve kod örnekleri üzerinden incelendi. Geliştirme Grup 4’e geçildi.

| Görev | Durum | Uygulama ve doğrulama |
|---|---|---|
| DEV-010 | İncelemeye hazır | Sekiz onaylı REST ucundan altısı, ilişkisel SQLite analizi ve raporu. Dört entegrasyon testi atomik kayıt, rollback, bileşik anahtar, geçmiş, veri ve kural sürümleri ile girdi hatalarını kapsadı. |
| DEV-011 | İncelemeye hazır | Değiştirilebilir sağlayıcı portu, iki AI ucu, OpenAI Responses adaptörü, sunucu onay kapıları, hata izolasyonu ve bütçe rezervasyonu. Adaptör ve akış yalnız ağsız sahte sağlayıcıyla doğrulandı. |
| DEV-012 | İncelemeye hazır | 12 lisans ve bir istisna için 13 sabit SPDX dosyası ile 50 pasajın satır aralığı ve SHA-256 özeti doğrulandı. Yanlış sürüm, eksik madde ve istisna, çapraz bağ, bağlam sınırı, atıf tekilleştirme ve kaynak desteği test edildi. |

Başlangıçta 175 regresyon testi geçti. Grup sonunda uyarılar hata sayılarak 175 önceki ve 27 yeni test geçti, toplam 202. Bağımlılık denetiminde bozuk gereksinim bulunmadı. Yeni sürüm testinin yakaladığı belge sürümü doğrulama açığı giderildi ve tüm seri yeniden çalıştırıldı.

GPT-6 Luna model kimliği, Responses API desteği ve yayımlanan Standard tarife 15 Aralık 2026’da doğrulandı. Hesap erişimi, onaylı bütçe ve gerçek yanıt açık. ADR-003 koşullu ve canlı sağlayıcı kapalı. Tam kabul koşusu ve AI kalite ölçümleri bekliyor. [Çalıştırma ve tarife](../../backend/README.md#sağlayıcı-ve-kaynaklı-açıklama), [RTM](../03-requirements/requirements-traceability-matrix.md#uygulama-ve-birim-test-izleri--dev-010dev-012).

## Geliştirme Grup 5

DEV-010–DEV-012 teslimi 16 Aralık 2026’da paylaşılan sonuç raporu ve kullanıcının Swagger UI, sağlık kontrolü ve boş analiz geçmişi ekran görüntüleri üzerinden incelendi.

DEV-013 sürümlü Türkçe açıklama üretimi, DEV-014 Pydantic doğrulaması ve kaynak güvenliği, DEV-015 yerel backend doğrulaması incelemeye hazır. 202 regresyon ile 16 yeni test geçti. 162 çekirdek testi %94,66 satır kapsamı sağladı. ADR-003 koşullu. Canlı AI kabulü, bağımsız kalite ölçümleri ve tam kabul koşusu açık. Aşama 06 kesin kabul bekliyor. [Test ve kapanış kaydı](../06-testing/README.md).

## Aşama 07 uygulama planı

16 Aralık 2026’da DEV-013–DEV-015 teslimi paylaşılan sonuç raporu üzerinden incelendi. Kullanıcı Aşama 06 için koşullu geliştirme kabulü verdi ve Aşama 07’ye geçişi onayladı. ADR-003 koşullu. Canlı AI, hesap ve bütçe doğrulaması, bağımsız kalite ölçümleri, RES-014 deneyi ve tam kabul koşusu açık.

Kullanıcının onayladığı ilk grup dağılımı [DES-012](../05-design/web-ui-prototype-design.md) ve [ADR-002](../adr/ADR-002-software-technology-stack.md) temelinde uygulanır.

| Görev | Onaylı iş | Durum |
|---|---|---|
| UI-001 | React, TypeScript, Vite ve Tailwind CSS altyapısı, klasör yapısı, ortak bileşenler ve navigasyon | Yerel kabul |
| UI-002 | Kontrol paneli, yeni analiz eylemi ve yakın analiz geçmişi görünümü | Yerel kabul |
| UI-003 | Yeni analiz formu, manifest ve lockfile yükleme, kullanım bağlamı, Registry seçeneği ve form doğrulaması | Yerel kabul |
| UI-004 | Analiz özeti ve analiz içi gezinme | Yerel kabul |
| UI-005 | Bağımlılıklar ve lisanslar | Yerel kabul |
| UI-006 | Kurum politikası ve riskler | Yerel kabul |
| UI-007 | AI açıklaması | Yerel kabul |
| UI-008 | Rapor | Yerel kabul |
| UI-009 | Analiz geçmişi | Yerel kabul |
| UI-010 | Frontend testleri ve kapanış | Yerel kabul |

Başlangıçta 218 backend testi geçti. Altı frontend testi, tip kontrolü ve üretim derlemesi başarılı. Tarayıcıda boş panel, klavye odağı, iki gerçek analiz, yenileme ve 390 piksel genişlik denetlendi. [Çalıştırma, bağımlılıklar ve doğrulama sınırları](../../frontend/README.md).

## Arayüz Grup 2

UI-001–UI-003 teslimi paylaşılan sonuç raporu üzerinden incelendi. Kullanıcının kontrol paneli ve yeni analiz ekran görüntüleri incelendi. Kullanıcıya ait ek işlevsel test sonucu bildirilmedi.

UI-004–UI-006 incelemeye hazır. API-203–205 ile özet, bağımlılık kanıtı ve ayrı kurum kararı gösteriliyor. 218 backend ve 15 frontend testi geçti. Üst menü 320, 390 ve 1280 pikselde kontrol edildi. [Tarayıcı kanıtları ve sınırlılıklar](../../frontend/README.md#analiz-ayrıntıları).

## Arayüz Grup 3

UI-004–UI-006 teslimi paylaşılan sonuç raporu üzerinden incelendi. Kullanıcı UI-004–UI-006 ekran görüntülerini de paylaştığını teyit etti. Önceki paylaşım kaydı düzeltildi.

UI-007–UI-009 incelemeye hazır. 218 backend ve 25 frontend testi, tip kontrolü ve üretim derlemesi geçti. Sağlayıcı kapalıyken rapor erişimi sürdü. [Doğrulama ve sınırlar](../../frontend/README.md#açıklama-rapor-ve-geçmiş). ADR-003 koşullu, canlı AI kabulü açık.

## Aşama 07 kapanış değerlendirmesi

UI-007–UI-009 sonuç raporu incelendi. Önceki kullanıcı görüntüleri bu oturumda yeniden açılamadı. Görsel kontroller yerel uygulamada gerçekleştirildi.

UI-010 incelemeye hazır. 218 backend ve 28 frontend testi geçti. Dosya kaldırma ve sayfalama odağı düzeltildi. [Kabul kanıtları ve sınırlar](../06-testing/README.md#ui-010--16-aralık-2026). ADR-003 koşullu, canlı AI ve bağımsız kalite ölçümleri açık. Kesin kabul verilmedi.

## Aşama 07 kabulü — 17 Aralık 2026

UI-010 sonuç raporu ve test kayıtları incelendi. Kullanıcı Aşama 07 geliştirmesini ve yerel doğrulamayı kabul etti. Tam kabul, ADR-003, canlı AI ve bağımsız kalite ölçümleri açık.

## Aşama 08 uygulama planı

| Görev | Kullanıcı onaylı çalışma | Durum |
|---|---|---|
| INT-001 | Frontend ve backend entegrasyonu, LTS ve temiz kurulum | İncelemeye hazır |
| INT-002 | Uçtan uca sistem entegrasyonu, sekiz uç ve kalıcılık | İncelemeye hazır |
| INT-003 | Canlı LLM bağlantısına hazırlık, güvenli anahtar ve maliyet | İncelemeye hazır |
| INT-004 | Gemini entegrasyonu | Kullanıcı kabul etti |
| INT-005 | RAG bağlam optimizasyonu | Kullanıcı kabul etti |
| INT-006 | Gerçek AI doğrulaması | Canlı bağlantı kullanıcı tarafından doğrulandı |
| INT-007 | Gerçek AI ve arayüz entegrasyonu | Kayıtlı canlı yanıt ve çevrimdışı web akışı doğrulandı |
| INT-008 | Sistem güvenilirliği ve çalışma ortamı | Hatalar, kota engeli ve SQLite kalıcılığı sınandı |
| INT-009 | Entegrasyon aşaması kapanışı | Kullanıcı incelemesine hazır |

222 backend ve 28 frontend testi geçti. Gerçek kilitte bağlam sınırı açıklamayı engelledi. [Entegrasyon kanıtları](../06-testing/README.md#aşama-08-grup-1). Canlı sağlayıcı kapalı.

## Aşama 08 Grup 2

Grup 3 öncesindeki durum aşağıda korunmuştur.

INT-001–003 paylaşılan sonuç raporu üzerinden incelendi. Kullanıcı ücretsiz Gemini seçeneğini tercih etti, AI Studio projesini oluşturduğunu ve GEMINI_API_KEY değişkenini kendi terminalinde tanımladığını bildirdi. Bu süreçte değişken erişilebilir değildi. Anahtar geçerliliği ve proje kotası doğrulanmadı.

INT-004–005 incelemeye hazır. 82 paketli örnek tek isteğe sığdı. [239 backend ve 28 frontend testi](../06-testing/README.md#aşama-08-grup-2) geçti. INT-006 için [küçük deneme](../../backend/README.md#gemini-ücretsiz-denemesi) bekleniyor. Canlı çağrı yapılmadı. ADR-003 koşullu, bağımsız kalite ve tam kabul açık.

## Aşama 08 kapanış değerlendirmesi

INT-001–003 ile yerel kurulum, sekiz REST işlemi, kalıcılık ve sağlayıcı hazırlığı incelendi. Kullanıcı INT-004 ve INT-005 teslimlerini kabul etti. INT-006 canlı bağlantısı kullanıcının kendi terminalindeki Google Gemini `gemini-3.5-flash-lite` çağrısıyla doğrulandı. `591daaf7-baa6-4737-9889-53fcbb04a06a` için SUCCEEDED, CONDITIONAL ve REVIEW kaydedildi. Türkçe JSON içindeki dört iddia MIT permission-notice ve GPL-3.0-only madde 4, 5, 6 ile ilişkilendirildi.

INT-007–009 kapsamında kayıtlı gerçek açıklama tarayıcıda doğrulandı. 82 bağımlılıklı yeni analizde HTTP yanıtı simüle edildi. 243 backend ve 28 frontend testi geçti. [İnceleme kanıtları](../06-testing/README.md#aşama-08-grup-3) ve [güvenli çalıştırma](../../backend/README.md#gemini-kaydını-web-arayüzünde-kontrol-etme). ADR-003 koşullu. Canlı web gönderimi, devam eden ücretsiz erişim, bağımsız ölçümler ve tam kabul açık.

## Aşama 08 kabulü ve Aşama 09 Grup 1

17 Aralık 2026’da kullanıcı, `1bc275ab3e99ee506d85bd2c933268967fc4379b` tesliminin paylaşılan raporuna dayanarak INT-001–009 geliştirme ve entegrasyonunu kabul etti. 243 backend ve 28 frontend testi, sekiz REST işlemi, SQLite kalıcılığı, hata yönetimi ve kullanıcının canlı Gemini çağrısındaki dört atfın Türkçe açıklamayla tarayıcıda görüntülenmesi bu kabulün dayanaklarıdır. Nihai sistem kabulü açık. ADR-003 v0.6 koşullu kalır.

Yol haritası aşama düzeyinde olduğundan kullanıcı dağılımı PLAN-001 değiştirilmeden uygulandı.

| Görev | Uygulama planı | Sonuç |
|---|---|---|
| TST-001 | Test planı ve değerlendirme veri kümesi | 68 gereksinim, 39 AC ve 87 bağ kontrol edildi. Yedi pilot hazır, bağımsız inceleme bekliyor. |
| TST-002 | Birim testleri ve çekirdek doğruluk | NRM 26/26, CMP 13/13, EXC 2/2. Zorunlu kural kümesi 15/15, yanlış ALLOW 0/14. |
| TST-003 | API ve veritabanı entegrasyon testleri | Sekiz yerel HTTP işlemi, geçmiş, sürüm, FK, geri alma ve sahte AI kesintisi sınandı. |

[TST-001 planı](../06-testing/group-one-test-plan.md) · [Koşu ve ölçüm](../06-testing/README.md#aşama-09-grup-1). 257 backend ve 28 frontend testi geçti. Çekirdek %95,14 ve geniş ölçüm %95,13. Yeni canlı çağrı yok. SUC-001, SUC-004–006, bağımsız pilot incelemesi, RES-014 deneyi ve kesin performans/maliyet koşulları açık.

## Aşama 09 Grup 1 kabulü ve Grup 2

17 Aralık 2026’da kullanıcı TST-001–003 teslimini `8e8ed3e0e31dafd560db8b20e1868456d36b582e` sonuç raporuna dayanarak kabul etti. 257/257 backend, 28/28 frontend, toplam 285 başarılı test, %95,14 çekirdek kapsamı, 15/15 zorunlu kural, 0/14 yanlış ALLOW ve 8/8 REST işlemi kaydedildi. 68/68 gereksinim ve 39/39 kabul kriterinin test izi mevcut. Bu izler nihai kabul anlamına gelmez.

PLAN-001 ve yol haritası aşama düzeyinde kaldı. Kullanıcının Grup 2 dağılımı uygulandı.

| Görev | Çalışma | Sonuç |
|---|---|---|
| TST-004 | Frontend ve uçtan uca sistem testleri | WEB-01–09, masaüstünde bozuk JSON hata odağı tekrar kontrol edilmeli. |
| TST-005 | AI, RAG ve güvenlik | SEC09-01–04 ve bağımsız şema yöntemi. Yeni canlı çağrı yok. |
| TST-006 | Performans, güvenilirlik ve deney yapılabilirliği | 480 yerel API ölçümü, 0 HTTP hatası. Sınırlı deney modu öneri olarak kaldı. |

[Grup 2 test raporu](../06-testing/group-two-evaluation.md). 259 backend ve 28 frontend testi geçti. SUC-001 ve SUC-004–006 açık. ADR-003 koşullu. Kalan proje kotası doğrulanmadı. Üç tekrar ve yedi pilot korundu. 24 saatlik çağrı koruması değişmedi. Yeni canlı çağrı yapılmadı.

## Aşama 09 Grup 2 kabulü ve Grup 3

Kullanıcı TST-004–006 teslimini 17 Aralık 2026 tarihinde paylaşılan rapora dayanarak kabul etti. Akademik modun geliştirilmesine izin verdi. Canlı yürütüm onayı verilmedi.

Grup 2 kaydı `6d620b1edede2e41c12a87494f977b277c22a24c` için 259/259 backend ve 28/28 frontend (287/287), çekirdek %95,14, zorunlu kurallar 15/15, yanlış ALLOW 0/14. 480 istekte HTTP hatası yok. 82 bağımlılıkta oluşturma p50 115,14 ms ve p95 265,03 ms.

| Görev | Uygulama planı | Durum |
|---|---|---|
| TST-007 | Sabit pilot girdileri ve sınırlı deney altyapısı | Çevrimdışı doğrulandı. |
| TST-008 | Üç kol ve üç tekrarla karşılaştırma | Kısmi. 63 satırın 21’i kural, 6’sı sentetik kesinti, 6’sı kaynak engeli, 30’u bekliyor. |
| TST-009 | Bağımsız kalite değerlendirmesi ve bulgular | Kısmi. Geçmiş yayın şeması 1/1. İki insan incelemesi ve gerekirse üçüncü hakem bekleniyor. |

[TST-007–009 pilot raporu](../06-testing/academic-pilot.md) kapsamında 280/280 backend, 29/29 frontend ve %95,14 çekirdek kapsamı doğrulandı. WEB-02 masaüstü odağı 3/3 geçti. Yeni canlı çağrı yok. SUC-001 ve SUC-004–006 açık, ADR-003 koşullu. Nihai kabul verilmedi.

## 18 Aralık 2026 — Canlı deney öncesi

Kullanıcı paylaşılan rapora dayanarak TST-007 geliştirme teslimini ve TST-008/TST-009 çevrimdışı hazırlıklarını kabul etti. Son iki görev kısmen tamamlandı. [Pilot raporunda](../06-testing/academic-pilot.md) kullanıcı Free Tier gözlemi ve vaka yorum önerileri kayıtlı. Tavanlar ve geçmiş tepe değerleri kalan kota olarak kullanılmadı. Sabit veri ve etiketler değişmedi. Salt okunur denetimde 0 rezervasyon, 30 bekleyen gönderim bulundu. 282 backend testi geçti. Yeni canlı çağrı veya insan puanlaması yapılmadı.

## 18 Aralık 2026 — Keşifsel pilot onayı

Kullanıcının terminalinde çevrimdışı v1 sonucu `{"integrity":"ok","reservations":0,"waiting":30,"limit":42,"quota":"NOT_CHECKED","live_authorized":false}` olarak doğrulandı. Kullanıcı kaynak düzeltmelerini ve keşifsel yöntemi kabul etti. İki insan değerlendirmesi yapılamadı. [v2 protokolü](../06-testing/academic-pilot.md) ilk canlı pilot sonucu öncesinde sabitlendi. Aynı sayaçta 0/30 rezervasyon, 30 bekleyen gönderim var. 296 backend testi geçti. Yeni canlı çağrı yok.

## 18 Aralık 2026 — Tek onaylı akademik koşu

Kullanıcının v2 terminal kanıtı bütünlük ok, 0 rezervasyon, 30 bekleyen, sınır 30, NOT_CHECKED ve live_authorized=false. OSS License Compliance projesinde Gemini 3.5 Flash-Lite için 28 günlük Usage gözlemi 1 istek, 2.547 girdi ve 488 çıktı tokenı, %100 gösterge başarısı. Katman daha önce Free Tier olarak doğrulandı. Bunlar geçmiş gözlemdir. [Protokol 0.4](../06-testing/academic-pilot.md) kesin bakiye beyanı ile ihtiyatlı yerel tahmini ayırır. 316 backend testi geçti. Hazırlık sırasında gerçek istek gönderilmedi.

## 18 Aralık 2026 — İlk gerçek pilot kesintisi

Kullanıcının exploratory-v2 koşusu salt okunur incelendi. [İlk üç rezervasyon](../06-testing/academic-pilot.md#ilk-gerçek-koşu-ve-durma-nedeni) içinde iki B adayı boş iddia listesi nedeniyle reddedildi. Teknik 1/2, kurum 2/2, aday şeması 0/2. EV09-02-C-1 zaman aşımı nedeniyle UNCERTAIN. Yayımlanan açıklama yok. Tanı sırasında yeni gönderim veya gerçek uzlaştırma yapılmadı. 319 backend testi geçti.

## 18 Aralık 2026 — Keşifsel v3 onayı

Kullanıcı [v3 protokolünü](../06-testing/academic-pilot.md#onaylanan-exploratory-v3-protokolü) onayladı. Akademik süre 45 saniye oldu, B kolu açık çekimserlik kullanıyor. V2 etiketleri ve kayıtları korundu. Üç eski yer ve 27 yeni yer ayrı raporlanıyor. Geçici sayaç ve sahte sağlayıcıyla uzlaştırma ve devam sınandı. 337 backend, 29 frontend testi ve TypeScript kontrolü geçti. Canlı çağrı ve gerçek uzlaştırma yapılmadı.

## TST-008 ve TST-009 · Kullanıcı v3 koşusu

[Dördüncü rezervasyon](../06-testing/academic-pilot.md#dördüncü-rezervasyon-ve-teslim-etkisi) EV09-03-B-1, UNCERTAIN / PROVIDER_UNAVAILABLE, 3.568,545 ms. Ön kontrol ve tekrar engeli dahil 80/80 çevrimdışı pilot testi geçti. Dört yer korunuyor, 26 bekliyor. RES-014 pilotu tamamlanamadı. SUC-004–006 açık. EV09-02-C-1 artık CLOSED_UNKNOWN. Dördüncü işlemde HTTP yanıtı alındı ancak model tüketimi bilinmiyor. Yeni gönderim veya uzlaştırma yapılmadı.

## Aşama 09 Grup 4 · 19 Aralık 2026

Kullanıcı TST-007 geliştirme teslimini ve TST-008/009 çalışmalarının tamamlanamamış keşifsel pilot olarak raporlanmasını kabul etti. Yürütüm ve bağımsız değerlendirme eksik. 4/30 rezervasyon ve 26 bekleyen yer korundu. INT-006 ayrı kanıttır. Yeni protokol ve canlı çağrı yok.

| Görev | Sonuç | Kanıt |
|---|---|---|
| TST-010 | 348/348 backend, 29/29 frontend, tip ve derleme geçti. Çekirdek %95,14 ve geniş %95,28. Chrome akışı doğrulandı. | [Kabul 29/39](../06-testing/acceptance-status.csv) |
| TST-011 | Yerel ölçümler ile pilot dilimleri ayrıldı. Karşılaştırılabilir çift ve yayın yok. | [Rapor](../06-testing/final-test-evaluation.md) |
| TST-012 | SUC-002/003/007 karşılandı. SUC-001 sağlanmadı, SUC-004–006 ölçülemedi. ADR-003 koşullu. | [Ölçütler](../06-testing/final-test-evaluation.md#doğrulama-kriterleri) |

## Aşama 09 kabulü ve Aşama 10 Grup 1

19 Aralık 2026 tarihinde kullanıcı [e27cb82 test teslimini](../06-testing/final-test-evaluation.md) açık kriterleriyle kabul etti. Nihai sistem kabulü açık. 348 backend ve 29 frontend testi, %95,14 çekirdek ve %95,28 geniş kapsam, 8/8 REST, 68/68 gereksinim izi, 29/39 kabul (%74,36), 15/15 kural ve 0/14 yanlış ALLOW kaydedildi. Önceki 82 paketli analiz p50 115,139 ms ve p95 265,030 ms. Tekil Türkçe Gemini kaydı dört atıf içeriyor. ADR-003 koşullu, TST-008/009 kısmi. RES-014 tamamlanamadı, bağımsız değerlendirme yok. Dört rezervasyon ve 26 bekleyen yer korundu.

[PLAN-001](PLAN-001-roadmap-baseline.md) ve [yol haritası](roadmap.md) aşama düzeyinde kaldı. Kullanıcının belirlediği uygulama sırası ve gerçekleşen kapsam aşağıdadır.

| Görev | Çıktı | Doğrulama |
|---|---|---|
| FIN-001 | [Teslim ve çalıştırma](../07-deployment/README.md) | Temiz kopyada çevrimdışı kurulum, 377/377 regresyon, tip ve derleme geçti. Geçici 8026/5196 portlarında yerel çalışma doğrulandı. |
| FIN-002 | [Teknik rehber](../04-architecture/technical-guide.md) | Dört katman, 13 modül, sekiz REST işlemi, 12 SQLite tablosu ve karar sınırları uygulamayla karşılaştırıldı. |
| FIN-003 | [Türkçe kılavuz](../08-user-guide/README.md) | Chrome 159 ile sekiz ekran görüntüsü incelendi. Registry ve sağlayıcı kapalıydı. Kayıtlı açıklama ayrı geçici kopyadan okundu. |

## Aşama 10 Grup 1 kabulü ve Grup 2

19 Aralık 2026 tarihinde kullanıcı f9628b2e4144c4bd69f607a122d257957cb28010 teslimini paylaşılan rapora dayanarak kabul etti. FIN-001 temiz geçici kurulumda 348/348 backend ve 29/29 frontend testi, FIN-002 teknik rehber, FIN-003 Türkçe kılavuz ve sekiz gerçek ekran bu kabulün kapsamındadır. Dört atıflı canlı kayıt yeni istek olmadan görüntülenmişti.

Sabit yol haritasında ayrıntılı görev ayrımı bulunmadığından kullanıcının Grup 2 dağılımı uygulandı.

| Görev | İncelemeye hazır çıktı | Kanıt |
|---|---|---|
| FIN-004 | [Akademik rapor](../09-final-report/academic-report.md) | Düzenlenebilir Markdown ve Word, 19 sayfalık PDF, beş boş kapak alanı, 15 kaynak. |
| FIN-005 | [Ölçümler ve şekil dizini](../09-final-report/README.md) | Dokuz yeni PNG ve iki mevcut uygulama görüntüsü. Veriler TST-006, TST-008–010 ve önceki INT-006 kaydına dayanır. |
| FIN-006 | [İngilizce README](../../README.md) | Profil başlık düzeni, kurulum ve değerlendirme sınırları. Depoda proje lisans dosyası veya paket lisans beyanı saptanmadı. Lisans seçilmedi. |

Grup 2 dokümantasyon çalışmasıdır. 377 otomatik test önceki koşuya aittir. Nihai kabul 29/39, ADR-003 koşullu ve SUC-004–006 açık. Tamamlanamamış RES-014 pilotunda 4 rezervasyon, 26 bekleyen yer ve sıfır karşılaştırılabilir çift korundu. Bağımsız insan puanlaması ve hibrit üstünlüğü kanıtı yok.

## Aşama 10 Grup 3 uygulama planı ve teslimi

20 Aralık 2026 tarihinde kullanıcı FIN-004–006 teslimini (f4879fa) kabul etti. Görev dağılımı mevcut yol haritası kapsamında tutuldu. Aşağıdaki üç teslim incelemeye hazırdır.

| Görev | Çıktı | Kontrol |
|---|---|---|
| FIN-007 | [Sunum](../09-final-report/presentation/project.pptx) ve [PDF](../09-final-report/presentation/project.pdf) | 15 slayt, 15 konuşmacı notu, düzenlenebilir grafik, iki gerçek ekran kesiti. LibreOffice üzerinden görsel kontrol. |
| FIN-008 | [Konuşma metni](../09-final-report/presentation/speaker-script.md) ve [teknik hazırlık](../09-final-report/presentation/technical-preparation.md) | 15 bölüm ve 35 soru. Süre hedefi demo dahil 10–15 dakika. |
| FIN-009 | [Demo ve yedek akış](../09-final-report/presentation/demo.md) | Geçici SQLite kopyasında kayıtlı rapor 200, yeni analiz 201, 82 bağımlılık. Yeniden başlatma testi 1/1. |

Önceki 377/377 otomatik test ve 29/39 kabul sonucu korundu. Bu grupta tam regresyon ve süreli prova yapılmadı. INT-006 önceki kayıttır. Yeni çağrı yok. RES-014 tamamlanamadı. Dört rezervasyon ve 26 bekleyen gönderim korundu. Bağımsız değerlendirme yok, hibrit üstünlük kanıtlanmadı. SUC-004–006 açık, ADR-003 koşullu.

## Grup 3 kabulü ve FIN-004 ders teslim sürümü

20 Aralık 2026 tarihinde kullanıcı FIN-007–009 teslimini (0065321) kabul etti. Canva sunumunu kullanıcı hazırlayacak. Kapsamlı akademik rapor korundu. Yeni geliştirme görevi açılmadı.

[Ders raporu](../09-final-report/course-final-report.md), [Word](../09-final-report/course-final-report.docx), [PDF](../09-final-report/course-final-report.pdf) ve [yönerge kontrol listesi](../09-final-report/course-requirements-checklist.md) incelemeye hazır. Yedi ana bölüm ve 19 A4 sayfa var. Kapakta öğrenci numarası, ders sorumlusu ve teslim tarihi boş. Örneğin yerelde bulunan numarasız kopyası kullanıldı. MoSCoW, kapsam kararlarının geriye dönük yorumudur.

Yeni test koşusu veya canlı AI çağrısı yapılmadı. Mevcut 377/377 otomatik test, 29/39 kabul ve tamamlanamayan pilotun bilimsel sınırları korundu.

## FIN-004 ders raporu biçim revizyonu • 1.1

Öğretim elemanının sağladığı DOCX kopyasıyla [ders raporu](../09-final-report/course-final-report.docx) yeniden düzenlendi. Önceki 19 sayfalık sürümün yerini 17 A4 sayfa aldı. [PDF](../09-final-report/course-final-report.pdf) görsel denetiminde logo dışındaki içerik tek renkli. MoSCoW, REST, doğrulama ve sunum planı tabloları [kontrol listesine](../09-final-report/course-requirements-checklist.md) bağlandı. Kapsamlı rapor, renkli ekran asılları ve test sonuçları korunuyor. Yeni deney veya API çağrısı yapılmadı.

## FIN-010 nihai geliştirme kapanışı

Kullanıcı, şablona uyarlanan siyah-beyaz 1.1 raporu ve FIN-007–009 teslimlerini kabul etti. Canva sunumunu kullanıcı hazırlıyor. [Kapanış ve teslim rehberi](../09-final-report/final-delivery.md) kullanıcı incelemesinde.

Yeni koşuda 348/348 backend, 29/29 frontend, TypeScript ve üretim derlemesi geçti. Chrome ve geçici SQLite ile 82 bağımlılıklı analiz, rapor, geçmiş ve önceki dört atıflı INT-006 kaydı doğrulandı. Sekiz REST işlemi doğrulandı. Önceki %95,14 çekirdek kapsamı ve 29/39 kabul sonucu geçerliliğini koruyor. Tam kabul açık. Dört pilot rezervasyonu, 26 bekleyen gönderim ve SUC-004–006 sınırları korundu. Yeni canlı çağrı yapılmadı.

## Değişiklik geçmişi

| Sürüm | Tarih | Açıklama |
|---|---|---|
| 0.1.0 | 2026-12-13 | ENV-000–ENV-006 başlangıç durumları ve ilk doğrulama sonuçları kaydedildi |
| 0.2.0 | 2026-12-13 | ENV-006 commit, push ve uzak eşleşme sonuçları kaydedildi |
| 0.2.1 | 2026-12-13 | RES-001 araştırması incelemeye sunuldu. |
| 0.2.2 | 2026-12-13 | RES-002 incelemeye sunuldu. |
| 0.2.3 | 2026-12-13 | RES-003 çıktıları incelemeye sunuldu. |
| 0.2.4 | 2026-12-13 | RES-004 çıktıları incelemeye sunuldu. |
| 0.2.5 | 2026-12-13 | RES-005 çıktıları incelemeye sunuldu. |
| 0.2.6 | 2026-12-13 | RES-006 çıktıları incelemeye sunuldu. |
| 0.2.7 | 2026-12-14 | CR-001 kapsam değişikliği ve öğrenme planı işlendi. |
| 0.2.8 | 2026-12-14 | Grup 1 araştırma çıktıları ve PLAN-001 referansı kaydedildi. |
| 0.2.9 | 2026-12-14 | Grup 2 araştırma çıktıları ve Grup 1 rapor incelemesi kaydedildi. |
| 0.2.10 | 2026-12-14 | Grup 3 teslimi, Grup 2 rapor incelemesi ve Aşama 01 inceleme durumu kaydedildi. |
| 0.2.11 | 2026-12-14 | Aşama 01 rapor kabulü, Aşama 02 başlangıcı ve BEN-001–BEN-003 teslimi kaydedildi. |
| 0.2.12 | 2026-12-14 | Benchmark Grup 1 rapor incelemesi, BEN-004–BEN-006 ve Aşama 02 inceleme durumu kaydedildi. |
| 0.2.13 | 2026-12-14 | Aşama 02 rapor kabulü, Aşama 03 başlangıcı ve SCP-001–SCP-003 teslimi kaydedildi. |
| 0.2.14 | 2026-12-14 | Kapsam Grup 1 rapor incelemesi, SCP-004–SCP-006 ve iki ADR önerisi kaydedildi. |
| 0.2.15 | 2026-12-15 | Kapsam Grup 2 rapor incelemesi, SCP-007–SCP-009 ve kapsam onay durumu kaydedildi. |
| 0.2.16 | 2026-12-15 | Kapsam ve ADR onayları, Aşama 03 kapanışı ve REQ-001–REQ-003 teslimi kaydedildi. |
| 0.2.17 | 2026-12-15 | Gereksinim Grup 1 rapor incelemesi, REQ-004–REQ-006 ve canlı AI teslim koşulu kaydedildi. |
| 0.2.18 | 2026-12-15 | Gereksinim Grup 2 rapor incelemesi, REQ-007–REQ-009 ve Aşama 04 inceleme durumu kaydedildi. |
| 0.2.19 | 2026-12-15 | Aşama 04 belge kabulü ve kapanışı, Aşama 05 başlangıcı ve DES-001–DES-003 teslimi kaydedildi. |
| 0.2.20 | 2026-12-15 | Tasarım Grup 1 rapor incelemesi ve DES-004–DES-006 teslimi kaydedildi. |
| 0.2.21 | 2026-12-15 | Tasarım Grup 2 rapor ve belge incelemesi ile DES-007–DES-009 teslimi kaydedildi. |
| 0.2.22 | 2026-12-15 | Tasarım Grup 3 rapor ve belge incelemesi, DES-010–DES-013 ve Aşama 05 onay bekleme durumu kaydedildi. |
| 0.2.23 | 2026-12-15 | DES-013 v0.1 belge onayı, Aşama 06 başlangıcı ve DEV-001–DEV-003 test sonuçları kaydedildi. |
| 0.2.24 | 2026-12-15 | Geliştirme Grup 1 incelemesi, DEV-004–DEV-006 teslimi ve regresyon kanıtları kaydedildi. |
| 0.2.25 | 2026-12-15 | Grup 2 rapor ve kod incelemesi, DEV-007–DEV-009 teslimi ve test kanıtları kaydedildi. |
| 0.2.26 | 2026-12-15 | Grup 3 rapor ve kod incelemesi, DEV-010–DEV-012 teslimi ve test kanıtları kaydedildi. |
| 0.2.27 | 2026-12-16 | Grup 4 incelemesi, DEV-013–DEV-015 testleri ve açık kabul koşulları kaydedildi. |
| 0.2.28 | 2026-12-16 | Aşama 06 koşullu geliştirme kabulü, Aşama 07 başlangıcı ve UI-001–UI-003 teslimi kaydedildi. |
| 0.2.29 | 2026-12-16 | İlk arayüz grubu incelemesi, UI-004–UI-010 planı ve UI-004–UI-006 teslimi kaydedildi. |
| 0.2.30 | 2026-12-16 | UI-007–UI-009 teslimi ve doğrulama kayıtları güncellendi. |
| 0.2.31 | 2026-12-16 | Görüntü paylaşım kaydı düzeltildi, UI-010 ve kapanış kanıtları işlendi. |
| 0.2.32 | 2026-12-17 | Aşama 07 yerel kabulü ve INT-001–003 teslimi işlendi. |
| 0.2.33 | 2026-12-17 | Gemini tercihi, bağlam iyileştirmesi ve bekleyen canlı deneme kaydedildi. |
| 0.2.34 | 2026-12-17 | INT-006 kullanıcı kanıtı ve INT-007–009 kapanış değerlendirmesi işlendi. |
| 0.2.35 | 2026-12-17 | Entegrasyon kabulü ve Aşama 09 Grup 1 kanıtları kaydedildi. |
| 0.2.36 | 2026-12-17 | Grup 1 rapor kabulü ve TST-004–006 test kanıtları kaydedildi. |
| 0.2.37 | 2026-12-17 | Grup 2 rapor kabulü, odak düzeltmesi ve Grup 3 kısmi deney kanıtları kaydedildi. |
| 0.2.38 | 2026-12-18 | Çevrimdışı teslim kabulü ve canlı deney öncesi denetim kaydedildi. |
| 0.2.39 | 2026-12-18 | Kullanıcı ön kontrolü, keşifsel v2 ve koşullu yürütüm kaydedildi. |
| 0.2.40 | 2026-12-18 | Kullanıcı v2 ve Usage kanıtları, otomatik pilot ve sahte sağlayıcı testleri işlendi. |
| 0.2.41 | 2026-12-18 | İlk canlı pilot kesintisi ve uzlaştırma engeli kaydedildi. |
| 0.2.42 | 2026-12-18 | V3 onayı, ayrı raporlar ve açık rezervasyon kaydedildi. |
| 0.2.43 | 2026-12-18 | Tamamlanamamış pilot ve dördüncü rezervasyon kaydedildi. |
| 0.2.44 | 2026-12-19 | TST-010–012 değerlendirmesi ve açık kabul koşulları kaydedildi. |
| 0.2.45 | 2026-12-19 | Aşama 09 test kabulü ve FIN-001–003 teslimi kaydedildi. |
| 0.2.46 | 2026-12-19 | FIN-001–003 kabulü ve FIN-004–006 teslimi kaydedildi. |
| 0.2.47 | 2026-12-20 | FIN-004–006 kabulü ve FIN-007–009 sunum, teknik hazırlık ve demo teslimleri. |
| 0.2.48 | 2026-12-20 | FIN-007–009 kabulü ve ayrı ders raporu sürümü kaydedildi. |
| 0.2.49 | 2026-12-20 | Ders raporu 1.1 öğretim elemanının Word şablonuna uyarlandı. |
| 0.2.50 | 2026-12-20 | FIN-010 geliştirme kapanışı ve nihai teslim rehberi kaydedildi. |
