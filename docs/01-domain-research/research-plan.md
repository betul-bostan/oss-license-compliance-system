# Alan Araştırması Planı

| Alan | Değer |
|---|---|
| Doküman kimliği | RES-PLN-001 |
| Sürüm | 0.1.6 |
| Durum | Aktif |
| Oluşturulma / güncellenme tarihi | 2026-12-13 |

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

RES-001 sonuç raporu üzerinden incelendi ve geçiş uygun bulundu. RES-001 Mermaid görsel doğrulaması yapılmadı. RES-002 sonuç raporu üzerinden incelendi. RES-003 geçiş kararı paylaşılan sonuç raporunun incelemesine dayanıyor. RES-003 Mermaid görsel doğrulaması yapılmadı. RES-004 sonuç raporu incelendi ve RES-005’e geçiş uygun bulundu. RES-005 geçiş kararı paylaşılan sonuç raporunun incelemesine dayanıyor. RES-005 Mermaid görsel doğrulaması ve ayrıştırıcı testleri yapılmadı. RES-006 incelemeye hazır. RES-007–RES-009 planlandı.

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

- **Araştırma soruları:** SCA'nın kapsamı ve sınırlılıkları nelerdir? SBOM biçimleri ve temel veri öğeleri nelerdir? Lisans tespiti, bağımlılık çözümleme ve SBOM üretimi nasıl ilişkilidir?
- **Yöntem:** Resmî SBOM standartlarını ve SCA tanımlarını karşılaştırmak; araç davranışlarını bu aşamada benchmark sonucu gibi sunmamak.
- **Beklenen kaynak türleri:** SPDX ve CycloneDX belirtimleri, resmî kamu kurumu rehberleri, standartlar ve akademik çalışmalar.
- **Çıktılar:** SCA/SBOM kavram ayrımı, biçim karşılaştırma ölçütleri ve sisteme yönelik aday veri gereksinimleri.
- **Tamamlanma kriterleri:** Kavramlar kaynaklı; standart sürümleri belirtilmiş; tespit ile doğrulama sınırlılıkları açıklanmış.

## RES-008 — Kavram sözlüğü ve kaynakça

- **Araştırma soruları:** Önceki görevlerde hangi terimler tutarlı tanım gerektirir? Kaynak kayıtları hangi ortak biçimde sunulmalıdır? Çelişkili terminoloji nasıl yönetilmelidir?
- **Yöntem:** RES-001–RES-007 çıktılarındaki terim ve kaynakları konsolide etmek; her tanımı asıl kaynağa izlemek; yinelenen kayıtları ayıklamak.
- **Beklenen kaynak türleri:** Önceki görevlerin doğrulanmış birincil ve akademik kaynakları; seçilecek akademik atıf standardı.
- **Çıktılar:** Alfabetik kavram sözlüğü, normalize edilmiş kaynakça ve terim eşleştirme notları.
- **Tamamlanma kriterleri:** Her terim kaynaklı veya proje tanımı olarak etiketli; kaynakça tek biçimli; kırık/eksik kayıtlar çözülmüş ya da açıkça işaretlenmiş.

## RES-009 — Bütünleşik alan araştırma raporu

- **Araştırma soruları:** Araştırma bulguları proje problemi, kapsamı ve gereksinimlerine hangi doğrulanmış temeli sağlar? Hangi belirsizlikler ve açık sorular sonraki aşamalara taşınmalıdır?
- **Yöntem:** RES-001–RES-008 sonuçlarını sentezlemek; iddia-kaynak izlenebilirliğini denetlemek; çelişki ve boşlukları açıklamak.
- **Beklenen kaynak türleri:** Önceki araştırma görevlerinin doğrulanmış çıktıları ve bunların birincil/akademik kaynakları.
- **Çıktılar:** Bütünleşik alan araştırma raporu, yönetici özeti, açık sorular ve gereksinim aşamasına girdiler.
- **Tamamlanma kriterleri:** Alt görevler tamamlanmış; rapor içi tutarlılık ve kaynak bağlantıları doğrulanmış; yorumlarla kanıtlar ayrılmış; incelemeye hazır.

## Bağımlılıklar ve sıralama

RES-001–RES-007 birbirleriyle ilişkili olmakla birlikte ayrı kayıtlarla yürütülür. RES-008 bu görevlerin doğrulanmış çıktılarından, RES-009 ise RES-001–RES-008 tamamlandıktan sonra üretilir.

## Plan doğrulama kriterleri

- Dokuz görev benzersiz kimlikle tanımlıdır.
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
