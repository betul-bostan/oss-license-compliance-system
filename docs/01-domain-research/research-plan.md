# Alan Araştırması Planı

| Alan | Değer |
|---|---|
| Doküman kimliği | RES-PLN-001 |
| Sürüm | 0.1.10 |
| Durum | Aktif |
| Oluşturulma tarihi | 2026-12-13 |
| Güncellenme tarihi | 2026-12-14 |

## Amaç ve kapsam

OSS lisans uyumluluk analiz sisteminin gereksinim ve tasarımına temel olacak alan bilgisinin hangi sorularla, hangi kaynak türleriyle ve hangi kabul ölçütleriyle araştırılacağını tanımlar. Bu belge araştırma sonucu içermez.

## Ortak araştırma yöntemi

1. Her görev için arama terimleri ve dahil etme/dışlama ölçütleri kaydedilir.
2. Öncelik; resmî kurum belgeleri, standartlar, özgün lisans metinleri ve hakemli/uygun akademik kaynaklardadır.
3. İkincil kaynaklar bağlam ve çapraz doğrulama için kullanılır; doğrulanamayan iddialar işaretlenir.
4. Kaynak künyesi, bağlantı, yayın/son güncelleme bilgisi ve erişim tarihi tutulur.
5. Bulgular kaynaklarla ilişkilendirilir; görüş, yorum ve doğrulanmış bilgi ayrılır.
6. Hukuki yorum yapılmaz; teknik değerlendirmelerin sınırları belirtilir.

## RES-001 — OSS ve özgür yazılım

RES-001 sonuç raporu üzerinden incelendi ve geçiş uygun bulundu. RES-001 Mermaid görsel doğrulaması yapılmadı. RES-002 sonuç raporu üzerinden incelendi. RES-003 geçiş kararı paylaşılan sonuç raporunun incelemesine dayanıyor. RES-003 Mermaid görsel doğrulaması yapılmadı. RES-004 sonuç raporu incelendi ve RES-005’e geçiş uygun bulundu. RES-005 geçiş kararı paylaşılan sonuç raporunun incelemesine dayanıyor. RES-005 Mermaid görsel doğrulaması ve ayrıştırıcı testleri yapılmadı. RES-006 incelemeye hazır. RES-007 ve RES-010 Grup 1’de incelemeye hazır. RES-011, RES-012 ve RES-013 incelemeye hazır. RES-014, RES-008 ve RES-009 incelemeye hazır. Aşama 01 kullanıcı incelemesi bekliyor.

- **Araştırma soruları:** Özgür yazılım ve açık kaynak nasıl tanımlanır? Temel ilkeleri, ortak yönleri ve terminolojik farkları nelerdir? Bu kavramlar lisans uyumluluk sisteminin kapsamını nasıl etkiler?
- **Yöntem:** Tanımları özgün/resmî metinlerden karşılaştırmak; tarihsel ve akademik kaynaklarla bağlamlandırmak.
- **Beklenen kaynak türleri:** FSF ve OSI resmî belgeleri, özgün bildirgeler/tanımlar, uygun akademik yayınlar.
- **Çıktılar:** Kaynaklı kavram özeti, karşılaştırma tablosu, terminoloji notları ve kaynak listesi.
- **Tamamlanma kriterleri:** Temel terimler birincil kaynaklarla tanımlanmış; benzerlik/farklar kanıtlarla açıklanmış; sınırlılıklar belirtilmiş.

## RES-002 — GNU, FSF ve Linux

[RES-002 araştırması](gnu-fsf-linux.md). RES-002’ye ilişkin geçiş kararı paylaşılan sonuç raporunun incelemesine dayanır. ChatGPT dokümanın tam metnini doğrudan incelemedi. Mermaid görsel doğrulaması yapılmadı.

- **Araştırma soruları:** GNU ve FSF'nin özgür yazılım hareketindeki rolleri nelerdir? Linux çekirdeği ile GNU projesinin ilişkisi nasıl açıklanmalıdır? Tarihsel gelişim lisans yaklaşımını nasıl etkilemiştir?
- **Yöntem:** Kurumların resmî tarihçelerini ve proje belgelerini kronolojik olarak incelemek; akademik/tarihsel kaynaklarla çapraz doğrulamak.
- **Beklenen kaynak türleri:** GNU, FSF ve Linux projesi resmî belgeleri; özgün duyurular; akademik tarih çalışmaları.
- **Çıktılar:** Kaynaklı zaman çizelgesi, kurum/proje rol ayrımı ve terminoloji notları.
- **Tamamlanma kriterleri:** Tarihsel iddialar kaynaklı; GNU, FSF ve Linux rolleri karıştırılmadan açıklanmış.

## RES-003 — Açık kaynak lisans aileleri

[RES-003 çıktıları](license-taxonomy.md). RES-003 geçiş kararı paylaşılan sonuç raporunun incelemesine dayanıyor. RES-003 Mermaid görsel doğrulaması yapılmadı.

- **Araştırma soruları:** Permissive, weak copyleft ve strong copyleft ailelerinin ayırt edici özellikleri nelerdir? Yaygın lisansların yükümlülükleri hangi boyutlarda karşılaştırılabilir? İstisnalar ve çoklu lisanslama nasıl ele alınır?
- **Yöntem:** Özgün lisans metinlerini ve resmî lisans listelerini tanımlı karşılaştırma ölçütleriyle incelemek.
- **Beklenen kaynak türleri:** Lisans metinleri, OSI/FSF/SPDX resmî listeleri ve uygun akademik/hukuki-teknik kaynaklar.
- **Çıktılar:** Lisans aileleri taksonomisi, karşılaştırma ölçütleri ve kaynaklı örnek lisans matrisi.
- **Tamamlanma kriterleri:** Aile sınıfları gerekçeli; her örnek özgün metne bağlı; genellemeler ve istisnalar açıkça ayrılmış.

## RES-004 — Lisans uyumluluğu ve yükümlülükler

[RES-004 çıktıları](license-compatibility.md). RES-004 sonuç raporu incelendi ve RES-005’e geçiş uygun bulundu.

- **Araştırma soruları:** Lisans uyumluluğu hangi bağlamlarda değerlendirilir? Atıf, bildirim, kaynak kodu sağlama ve yeniden dağıtım gibi yükümlülükler nasıl modellenebilir? Lisans kombinasyonlarında belirsizlik nasıl gösterilir?
- **Yöntem:** Lisans metinlerini senaryo temelli incelemek; resmî uyumluluk açıklamalarını çapraz karşılaştırmak; hukuki görüş üretmemek.
- **Beklenen kaynak türleri:** Özgün lisans metinleri, resmî lisans SSS/açıklamaları, standartlar ve hakemli çalışmalar.
- **Çıktılar:** Teknik yükümlülük sınıfları, uyumluluk değerlendirme bağlamları, belirsizlik ve sınırlılık notları.
- **Tamamlanma kriterleri:** Yükümlülükler kaynak maddeleriyle izlenebilir; dağıtım/kullanım bağlamları ayrılmış; sonuçlar hukuki hüküm olarak sunulmamış.

## RES-005 — SPDX ve OSI

[RES-005 çıktıları](spdx-and-osi.md). RES-005 geçiş kararı paylaşılan sonuç raporunun incelemesine dayanıyor. RES-005 Mermaid görsel doğrulaması ve ayrıştırıcı testleri yapılmadı.

- **Araştırma soruları:** SPDX lisans kimlikleri ve ifadeleri nasıl yapılandırılır? OSI onayı neyi ifade eder ve neyi ifade etmez? Bu yapıların analiz sistemindeki olası rolleri nelerdir?
- **Yöntem:** Güncel resmî belirtim, şema, liste ve kurum açıklamalarını incelemek; örnek ifadeleri resmî kurallarla doğrulamak.
- **Beklenen kaynak türleri:** SPDX belirtimleri ve lisans listesi, OSI resmî tanım/listeleri, ilgili standart belgeleri.
- **Çıktılar:** SPDX/OSI rol ayrımı, ifade sözdizimi özeti, veri modeli için aday kavramlar.
- **Tamamlanma kriterleri:** Sürüm bilgileri kaydedilmiş; örnekler resmî belirtime uygun; kurum rolleri yanlış eşdeğerlenmemiş.

## RES-006 — OpenChain ve OSS Governance

[RES-006 çıktıları](openchain-and-governance.md) incelemeye hazır. Kullanıcı incelemesi bekleniyor.

- **Araştırma soruları:** OSS Governance hangi politika ve süreçleri kapsar? OpenChain standartları hangi uyumluluk süreçlerini tanımlar? Sistem çıktıları yönetişim süreçlerini nasıl destekleyebilir?
- **Yöntem:** OpenChain ve ilişkili standart belgelerini incelemek; süreçleri proje MVP'siyle ilişkilendirmeden önce kapsam sınırlarını analiz etmek.
- **Beklenen kaynak türleri:** OpenChain resmî standartları ve kılavuzları, ISO belgeleri/özetleri, akademik ve sektör yönetişim çalışmaları.
- **Çıktılar:** Yönetişim süreç haritası, rol/sorumluluk özeti ve MVP ile ilişkilendirilebilecek aday ihtiyaçlar.
- **Tamamlanma kriterleri:** Standart sürümü belirtilmiş; normatif gerekliliklerle öneriler ayrılmış; proje çıkarımları açıkça etiketlenmiş.

## RES-007 — SCA ve SBOM

[RES-007 çıktıları](sca-and-sbom.md) incelemeye hazır.

- **Araştırma soruları:** SCA'nın kapsamı ve sınırlılıkları nelerdir? SBOM biçimleri ve temel veri öğeleri nelerdir? Lisans tespiti, bağımlılık çözümleme ve SBOM üretimi nasıl ilişkilidir?
- **Yöntem:** Resmî SBOM standartlarını ve SCA tanımlarını karşılaştırmak; araç davranışlarını bu aşamada benchmark sonucu gibi sunmamak.
- **Beklenen kaynak türleri:** SPDX ve CycloneDX belirtimleri, resmî kamu kurumu rehberleri, standartlar ve akademik çalışmalar.
- **Çıktılar:** SCA/SBOM kavram ayrımı, biçim karşılaştırma ölçütleri ve sisteme yönelik aday veri gereksinimleri.
- **Tamamlanma kriterleri:** Kavramlar kaynaklı; standart sürümleri belirtilmiş; tespit ile doğrulama sınırlılıkları açıklanmış.

## RES-010 — Yapay zekâ ve NLP temelleri

**Durum:** [İncelemeye hazır](ai-and-nlp-fundamentals.md).

- **Araştırma soruları:** Yapay zekâ, makine öğrenmesi ve doğal dil işleme hangi görevleri çözer? Lisans metinlerinde sınıflandırma, bilgi çıkarımı ve açıklama nasıl ayrılır?
- **Yöntem:** Temel kavramları karşılaştır ve proje senaryolarına bağla.
- **Beklenen kaynak türleri:** Akademik ders kaynakları, temel makaleler ve resmî teknik belgeler.
- **Çıktılar:** Kaynaklı kavram özeti ve aday kullanım senaryoları.
- **Tamamlanma kriterleri:** Her senaryoda girdi, çıktı, beklenen yarar ve sınır açıklanır.

## RES-011 — LLM ve Transformer mimarisi

**Durum:** [İncelemeye hazır](llm-and-transformer.md).

- **Araştırma soruları:** Token, dikkat, bağlam penceresi, eğitim ve çıkarım nasıl ilişkilidir? Üretim neden doğrulama gerektirir?
- **Yöntem:** Birincil mimari kaynaklarını incele ve örnek metin akışını kavramsal olarak anlat.
- **Beklenen kaynak türleri:** Özgün Transformer ve dil modeli yayınları, resmî mimari belgeleri.
- **Çıktılar:** Mimari açıklama ve örnek girdi-çıktı akışı.
- **Tamamlanma kriterleri:** Ana bileşenler, çalışma mantığı ve lisans analizine ilişkin sınırlılıklar kaynaklandırılır.

## RES-012 — RAG, Embedding ve belge erişimi

**Durum:** [İncelemeye hazır](rag-and-embeddings.md).

- **Araştırma soruları:** Belge seçimi, parçalara ayırma, embedding, erişim, yeniden sıralama ve kaynak atfı nasıl işler?
- **Yöntem:** Lisans metni ve standart maddesi erişim senaryolarını karşılaştır.
- **Beklenen kaynak türleri:** Özgün RAG ve bilgi erişimi yayınları, resmî belge ve veri kaynakları.
- **Çıktılar:** Kavramsal veri akışı, kaynak sürümleme ve değerlendirme adayları.
- **Tamamlanma kriterleri:** Zincir, yanlış veya eksik pasaj senaryosu ve kaynak izlenebilirliği açıklanır.

## RES-013 — Yapay zekâ model ve araç karşılaştırması

**Durum:** [İncelemeye hazır](ai-model-and-tool-comparison.md).

- **Araştırma soruları:** Kural çekirdeğini tamamlayacak modeller ve araçlar hangi senaryolarda değerlendirilebilir?
- **Yöntem:** Ortak görev ve ölçütlerle yerel ve servis tabanlı seçenekleri karşılaştırmayı planla.
- **Beklenen kaynak türleri:** Resmî model kartları, lisanslar, servis belgeleri ve bağımsız ölçüm yayınları.
- **Çıktılar:** Kalite, gizlilik, lisans, maliyet, gecikme ve öğrenme yükü için aday matrisi.
- **Tamamlanma kriterleri:** Varsayımlar kayıtlı, ölçütler karşılaştırılabilir ve sonuçların karar girdisi olduğu açık.

## RES-014 — AI güvenilirliği ve değerlendirme yöntemleri

**Durum:** [İncelemeye hazır](ai-reliability-and-evaluation.md).

- **Araştırma soruları:** Kaynak doğruluğu, hata, belirsizlik ve doğrulanmamış karar değişikliği nasıl ölçülür?
- **Yöntem:** Beklenen sonucu bilinen senaryolar, başarısızlık örnekleri ve insan incelemesiyle değerlendirme planı oluştur.
- **Beklenen kaynak türleri:** Güvenilir AI değerlendirme rehberleri, uygun akademik yayınlar ve lisans metinleri.
- **Çıktılar:** Test vakaları ve kaynak doğruluğu, yanlış açıklama ve incelemeye yönlendirme ölçütleri.
- **Tamamlanma kriterleri:** Başarı ölçütleri tanımlı, AI çıktısının doğrulanmadan lisans kararını değiştiremeyeceği sınanabilir.

## RES-008 — Kavram sözlüğü ve kaynakça

**Durum:** [İncelemeye hazır](glossary.md).

- **Araştırma soruları:** Önceki görevlerde hangi terimler tutarlı tanım gerektirir? Kaynak kayıtları hangi ortak biçimde sunulmalıdır? Çelişkili terminoloji nasıl yönetilmelidir?
- **Yöntem:** RES-001–RES-007 ve RES-010–RES-014 çıktılarındaki terim ve kaynakları konsolide etmek; her tanımı asıl kaynağa izlemek; yinelenen kayıtları ayıklamak.
- **Beklenen kaynak türleri:** Önceki görevlerin doğrulanmış birincil ve akademik kaynakları; seçilecek akademik atıf standardı.
- **Çıktılar:** Alfabetik kavram sözlüğü, normalize edilmiş kaynakça ve terim eşleştirme notları.
- **Tamamlanma kriterleri:** Her terim kaynaklı veya proje tanımı olarak etiketli; kaynakça tek biçimli; kırık/eksik kayıtlar çözülmüş ya da açıkça işaretlenmiş.

## RES-009 — Bütünleşik alan araştırma raporu

**Durum:** [İncelemeye hazır](domain-research-report.md).

- **Araştırma soruları:** Araştırma bulguları proje problemi, kapsamı ve gereksinimlerine hangi doğrulanmış temeli sağlar? Hangi belirsizlikler ve açık sorular sonraki aşamalara taşınmalıdır?
- **Yöntem:** RES-001–RES-008 ve RES-010–RES-014 sonuçlarını sentezlemek; iddia-kaynak izlenebilirliğini denetlemek; çelişki ve boşlukları açıklamak.
- **Beklenen kaynak türleri:** Önceki araştırma görevlerinin doğrulanmış çıktıları ve bunların birincil/akademik kaynakları.
- **Çıktılar:** Bütünleşik alan araştırma raporu, yönetici özeti, açık sorular ve gereksinim aşamasına girdiler.
- **Tamamlanma kriterleri:** Alt görevler tamamlanmış; rapor içi tutarlılık ve kaynak bağlantıları doğrulanmış; yorumlarla kanıtlar ayrılmış; incelemeye hazır.

## Bağımlılıklar ve sıralama

Yürütme sırası **RES-001–RES-007 → RES-010–RES-014 → RES-008 → RES-009**. [CR-001](../00-project-management/change-requests/CR-001-ai-integration.md) kapsamındaki beş görev planlandı. RES-008, OSS ve AI araştırmalarının doğrulanmış terim ve kaynaklarını birleştirir. RES-009 bu görevlerin bulgularını ve RES-008 çıktısını sentezler.

## Plan doğrulama kriterleri

- On dört görev benzersiz kimlikle tanımlıdır.
- Her görevde araştırma soruları, yöntem, kaynak türleri, çıktılar ve tamamlanma kriterleri vardır.
- Araştırma sonuçları veya doğrulanmamış kaynak künyeleri içermez.

## Değişiklik geçmişi

| Sürüm | Tarih | Açıklama |
|---|---|---|
| 0.1.0 | 2026-12-13 | Alan araştırması görev planı oluşturuldu |
| 0.1.1 | 2026-12-13 | RES-001 araştırması incelemeye sunuldu. |
| 0.1.2 | 2026-12-13 | RES-002 incelemeye sunuldu. |
| 0.1.3 | 2026-12-13 | RES-003 çıktıları incelemeye sunuldu. |
| 0.1.4 | 2026-12-13 | RES-004 çıktıları incelemeye sunuldu. |
| 0.1.5 | 2026-12-13 | RES-005 çıktıları incelemeye sunuldu. |
| 0.1.6 | 2026-12-13 | RES-006 çıktıları incelemeye sunuldu. |
| 0.1.7 | 2026-12-14 | CR-001 kapsamında RES-010–RES-014 ve yürütme sırası eklendi. |
| 0.1.8 | 2026-12-14 | Grup 1 araştırma çıktıları ve PLAN-001 referansı kaydedildi. |
| 0.1.9 | 2026-12-14 | Grup 2 araştırma çıktıları ve Grup 1 rapor incelemesi kaydedildi. |
| 0.1.10 | 2026-12-14 | Grup 3 teslimi, Grup 2 rapor incelemesi ve Aşama 01 inceleme durumu kaydedildi. |
