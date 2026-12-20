# Proje Devir Belgesi

| Alan | Değer |
|---|---|
| Doküman kimliği | PM-HND-001 |
| Sürüm | 0.2.50 |
| Durum | Aktif |
| Güncellenme tarihi | 2026-12-20 |

## Projenin tanımı ve amacı

**Açık Kaynak Lisans Uyumluluk Analiz Sistemi**, yazılım bağımlılıklarının lisanslarını analiz etmeyi ve uyumluluk risklerini raporlamayı amaçlayan bir Yazılım Mühendisliği akademik projesidir. MVP; manifest analizi, lisans eşleştirme ve raporlamadır. Müfredat odağı OSS Governance'dır.

## Hocanın kesin beklentileri

- Çalışan uygulama
- Profesyonel proje dokümantasyonu
- 10–15 dakikalık sunum
- Uygulamada yapay zekâ entegrasyonu ve kullanılan bütün teknolojilerin çalışma mantığının sunumda açıklanması ([CR-001](change-requests/CR-001-ai-integration.md))

## Repository bilgileri

- Repository: `https://github.com/betul-bostan/oss-license-compliance-system`
- Ana branch: `main`
- Remote: `origin`
- Çalışma politikası: Doğrulanmış görev değişiklikleri normal push ile `origin/main` adresine gönderilir; force push yapılmaz.

## Çalışma kuralları

Tam kurallar kök [AGENTS.md](../../AGENTS.md) dosyasındadır. Özetle: dokümantasyon Türkçe; kod, dosya adları ve commit mesajları İngilizce; aşamalar ve kimlikler izlenebilir; sonuçlar uydurulmaz; lisans analizi hukuki görüş olarak sunulmaz; gizli bilgiler repository'ye eklenmez.

## Tamamlanan görevler

- ENV-000 — Repository ve ilk README'nin varlığı Git geçmişinden doğrulandı.
- ENV-001 — Yerel ortam, Git ve GitHub erişimi doğrulandı.
- ENV-002 — Codex çalışma kuralları oluşturuldu.
- ENV-003 — Dokümantasyon altyapısı oluşturuldu.
- ENV-004 — Proje yönetim altyapısı oluşturuldu.
- ENV-005 — Devir belgesi ve alan araştırması planı oluşturuldu.
- ENV-006 — Yapı, bağlantı, envanter, kimlik, gizli bilgi ve diff kontrolleri tamamlandı; ana commit `fab0017` normal push ile gönderildi ve `origin/main` eşleşmesi doğrulandı.

İlk push, GitHub özel e-posta koruması nedeniyle reddedildi ve uzak branch değişmedi. Yayımlanmamış commit GitHub no-reply e-postasıyla yeniden oluşturuldu; sonraki normal push ve fetch tabanlı doğrulama başarılı oldu.

## Mevcut aşama

**Aşama 09 test teslimi kabul edildi. Aşama 10 Grup 1 kabul edildi. Grup 2 incelemede.** Güncel sonuçlar ve beklenen onay belgenin sonundadır.

Aşama 01 sonuç raporu 14 Aralık 2026’da kullanıcı tarafından incelendi ve Aşama 02’ye geçiş uygun bulundu. İnceleme paylaşılan sonuç raporuna dayanır. Gerçekleştirilmeyen Mermaid görsel doğrulamaları doküman ve tasarım doğrulamasına, ayrıştırıcı ve paket/SBOM testleri uygulama ve test çalışmalarına, arama/model ölçümleri ve AI deneyi ilgili yapılabilirlik ve değerlendirme çalışmalarına bırakıldı.

RES-001 sonuç raporu üzerinden incelendi ve geçiş uygun bulundu. RES-001 Mermaid görsel doğrulaması yapılmadı. RES-002’ye ilişkin geçiş kararı paylaşılan sonuç raporunun incelemesine dayanır. ChatGPT dokümanın tam metnini doğrudan incelemedi. Mermaid görsel doğrulaması yapılmadı. RES-003 geçiş kararı paylaşılan sonuç raporunun incelemesine dayanıyor. RES-003 Mermaid görsel doğrulaması yapılmadı. RES-004 sonuç raporu incelendi ve RES-005’e geçiş uygun bulundu. RES-005 geçiş kararı paylaşılan sonuç raporunun incelemesine dayanıyor. RES-005 Mermaid görsel doğrulaması ve ayrıştırıcı testleri yapılmadı. RES-006 incelemeye hazır. RES-007 ve RES-010 Grup 1’de incelemeye hazır. RES-011, RES-012 ve RES-013 incelemeye hazır. RES-014, RES-008 ve RES-009 incelemeye hazır.

[PLAN-001](PLAN-001-roadmap-baseline.md) sabit görev sırasını kaydeder. Grup 1’de RES-006 önceki teslimi doğrulandı, RES-007 ve RES-010 belgeleri eklendi. Önerilen teknolojiler ve yöntemler için [ayrı öğrenme kartları](../03-requirements/technology-study/README.md) hazırlandı.

Grup 1’den Grup 2’ye geçiş, paylaşılan sonuç raporunun incelenmesine dayanır. Grup 2’de beş araştırma belgesi hazırlandı. Model, yerel/bulut dağıtımı, embedding, arama ve saklama seçimleri SCP-005’e bırakıldı.

Grup 2 sonuç raporu incelendi ve Grup 3’e geçiş uygun bulundu. İnceleme paylaşılan sonuç raporuna dayanır. Grup 3’te beş belge eklendi. [Bütünleşik rapor](../01-domain-research/domain-research-report.md) 14 görevin kriter kontrolünü, açık doğrulama ve ölçüm işlerini içerir.

Benchmark Grup 1 sonuç raporu incelendi ve Grup 2’ye geçiş uygun bulundu. İnceleme paylaşılan sonuç raporuna dayanır.

Aşama 02 sonuç raporu 14 Aralık 2026’da kullanıcı tarafından incelendi ve Aşama 03’e geçiş uygun bulundu. İnceleme paylaşılan sonuç raporuna dayanır. Benchmark doküman temelliydi. Araçlar üzerinde çalışma zamanı deneyi, performans ölçümü veya çıktı şeması testi yapılmadı.

SCP-001–SCP-003 sonuç raporu 14 Aralık 2026’da kullanıcı tarafından incelendi ve Kapsam Grup 2’ye geçiş uygun bulundu. İnceleme paylaşılan sonuç raporuna dayanır.

SCP-004–SCP-006 incelemeye hazır. npm girdileri ADR-001’de, yazılım yığını ADR-002’de, AI ve RAG seçimi ADR-003’te öneri olarak kayıtlı. Nihai kapsam onayı SCP-009’a aittir. [Kapsam belgeleri](../03-requirements/README.md) ve [Kapsam Grup 2 teslimi](progress-log.md#kapsam-grup-2-teslimi).

SCP-004–SCP-006 sonuç raporu 15 Aralık 2026’da kullanıcı tarafından incelendi ve Kapsam Grup 3’e geçiş uygun bulundu. İnceleme paylaşılan sonuç raporuna dayanır.

Kullanıcı 15 Aralık 2026’da SCP-009 kapsam taban çizgisini, ADR-001 ve ADR-002’yi onayladı. ADR-003, API erişimi, maliyet ve model doğrulamasına bağlı olarak koşullu onaylandı. Aşama 03 kapatıldı. Aşama 04’te REQ-001–REQ-003 incelemeye hazır. [Kapanış kaydı](progress-log.md#aşama-03-kapanışı-ve-aşama-04-başlangıcı) ve [Gereksinim Grup 1 teslimi](progress-log.md#gereksinim-grup-1-teslimi).

REQ-001–REQ-003 sonuç raporu 15 Aralık 2026’da incelendi ve Gereksinim Grup 2’ye geçiş uygun bulundu. İnceleme paylaşılan sonuç raporuna dayanır.

REQ-004–REQ-006 incelemeye hazır. Canlı AI entegrasyonu zorunlu teslim hedefi. ADR-003 sağlayıcı koşulları açık. [Gereksinim Grup 2 teslimi](progress-log.md#gereksinim-grup-2-teslimi).

REQ-004–REQ-006 sonuç raporu 15 Aralık 2026’da incelendi ve Gereksinim Grup 3’e geçiş uygun bulundu. İnceleme paylaşılan sonuç raporuna dayanır.

REQ-007–REQ-009 ve Aşama 04 belgeleri kullanıcı incelemesine hazır. Kabul kriteri ve izlenebilirlik belge kontrolleri tamamlandı. Tasarım, uygulama ve test kanıtları gelecek aşamalarda izlenecek. [Gereksinim Grup 3 teslimi](progress-log.md#gereksinim-grup-3-teslimi) ve [SRS](../03-requirements/software-requirements-specification.md).

## Aşama 04 kapanışı ve Aşama 05 başlangıcı

Kullanıcı 15 Aralık 2026’da Aşama 04’ü paylaşılan sonuç raporu üzerinden belge düzeyinde kabul etti. Gereksinim aşaması kapatıldı ve onaylı gereksinimler üzerinden Aşama 05 başlatıldı. Uygulama, kabul testleri ve canlı AI doğrulaması ilgili sonraki aşamalara bırakıldı. [Kapanış kaydı](progress-log.md#aşama-04-kapanışı-ve-aşama-05-başlangıcı).

DES-001–DES-003 incelemeye hazır. 13 modül ve altı diyagram, 68 gereksinim ve 39 kabul kriterine bağlandı. Katmanlı modüler monolit, bağımsız teknik ve politika kararları, yazma yetkisi bulunmayan AI açıklama akışı ve değiştirilebilir sağlayıcı portu belgelendi. [Tasarım Grup 1 teslimi](progress-log.md#tasarım-grup-1-teslimi).

Canlı entegrasyon için sağlayıcı erişimi, bütçe ve model doğrulaması açık. Hedef ortam, yama sürümleri ve dosya boyutu, süre ve token sınırları açık. Uç nokta sözleşmeleri, veri şeması ve dağıtım ayrıntıları sonraki tasarım görevlerinde ele alınacak.

## Tasarım Grup 2

Kullanıcı 15 Aralık 2026’da DES-001–DES-003 sonuç raporunu inceledi ve Tasarım Grup 2’ye geçişi uygun buldu. İnceleme paylaşılan sonuç raporuna dayanır.

DES-004–DES-006 incelemeye hazır. SQLite modeli 12 tablo, REST sözleşmesi sekiz endpoint içerir. npm algoritması konum indeksinden kanıtlanabilen ilişkileri çıkarır ve BFS ile rolleri belirler. Veri, API ve algoritma tasarımı 37 kabul kriterine bağlandı. Saklama süresi ve erişim, hedef ortam, dosya boyutu ve ayrıştırma sınırları, süre, sayfalama, token, bütçe ve sağlayıcı doğrulamaları açıktır. [Tasarım Grup 2 teslimi](progress-log.md#tasarım-grup-2-teslimi).

## Tasarım Grup 3

Kullanıcı 15 Aralık 2026’da DES-004–DES-006 sonuç raporunu ve paylaşılan tasarım belgelerini inceledi. Tasarım Grup 3’e geçişi uygun buldu.

DES-007–DES-009 incelemeye hazır. SPDX 3.0.1 için sınırlandırılmış özyinelemeli iniş referans algoritması, 12 lisans için sürümlü madde erişimi ve ayrı teknik/kurum kuralları tanımlandı. 13 kabul kriterine ayrıntılı tasarım izi eklendi. Ayrıştırıcı kütüphanesi ve sürümü, yürütüm sınırları, ilk etkin bilgi ve kural/politika paketleri ile önceki ortam ve sağlayıcı doğrulamaları açık. [Tasarım Grup 3 teslimi](progress-log.md#tasarım-grup-3-teslimi).

## Tasarım son grup

Kullanıcı 15 Aralık 2026’da DES-007–DES-009 sonuç raporunu ve paylaşılan belgeleri inceledi. Tasarımın son çalışma grubuna geçişi uygun buldu.

DES-010–DES-013 incelemeye hazır. Sürümlü madde erişimi, AI yayın doğrulaması ve rezervasyon kurtarma, sekiz endpoint’e bağlı Türkçe wireframe ve test stratejisi belgelendi. Aşama 05’in 13 tasarım görevi, 68 gereksinim ve 39 kabul kriteri taban çizgisine bağlandı. Aşama 05 kullanıcı incelemesine hazır. Hedef ortam, sürüm yamaları, ilk etkin veri ve kural paketi, sayısal sınırlar, sağlayıcı erişimi ve maliyet doğrulaması açık. [Tasarım son grup teslimi](progress-log.md#tasarım-son-grup-teslimi).

## Aşama 05 onayı ve Aşama 06 başlangıcı

Kullanıcı, DES-013 sistem tasarımı taban çizgisi v0.1’i 15 Aralık 2026’da belge düzeyinde onayladı. Aşama 05 kapatıldı ve açık geliştirme önkoşulları korunarak Aşama 06 başlatıldı. ADR-003’ün koşullu onayı geçerlidir. Canlı sağlayıcı erişimi, model ve maliyet doğrulaması beklemededir. [Onaylanan tasarım taban çizgisi](../05-design/system-design-baseline.md).

## Geliştirme Grup 1

DEV-001–DEV-003 tamamlandı. Python 3.13.18 ARM64 ve sabit wheel sürümleriyle 67 backend testi geçti. Uvicorn sağlık kontrolü ve npm semver eşleşmesi doğrulandı. Statik analiz dört kapsam modunu korur. Registry entegrasyonu, nihai sınırlar ve canlı AI koşulları açık. [Geliştirme Grup 1 teslimi](progress-log.md#geliştirme-grup-1-teslimi) ve [çalıştırma rehberi](../../backend/README.md).

## Geliştirme Grup 2

Kullanıcı 15 Aralık 2026’da DEV-001–DEV-003 sonuç raporunu inceledi ve Geliştirme Grup 2’ye geçişi uygun buldu. DEV-004–DEV-006 tamamlandı. Sabit npm Registry erişimi, SPDX License List v3.29.0 ve SPDX 3.0.1 ayrıştırması eklendi. 57 yeni ve 67 önceki test geçti. Yerel npm node-semver 7.8.4 ile 594 karşılaştırmada fark yok. Tam metin eşleştirmesi, özel referans metninin doğrulanması, etkin bilgi tabanı ve canlı AI koşulları açık. Registry ve SPDX sınırları yerel varsayımlardır. [Grup 2 teslimi](progress-log.md#geliştirme-grup-2-teslimi).

## Geliştirme Grup 3

DEV-004–DEV-006 tesliminin paylaşılan sonuç raporu ve kod örnekleri üzerinden incelendiği 15 Aralık 2026’da kaydedildi. DEV-007–DEV-009 tamamlandı. 12 lisans ve bir ayrı istisnadan 50 sürümlü pasaj, salt okunur madde erişimi, yönlü teknik kurallar ve ayrı temsili kurum politikası eklendi. 51 yeni ve 124 önceki test geçti. Ek hukuki senaryolar ve istisnalar, gerçek kurum politikası, analiz/karar sonuçlarının kalıcı saklanması ve tam kabul koşusu açık. ADR-003 koşullu. [Grup 3 teslimi](progress-log.md#geliştirme-grup-3-teslimi).

## Geliştirme Grup 4

DEV-007–DEV-009 teslimi 15 Aralık 2026’da paylaşılan sonuç raporu ve kod örnekleri üzerinden incelendi. Geliştirme Grup 4’e geçildi.

DEV-010–DEV-012 incelemeye hazır. Sekiz REST ucu, atomik SQLite kayıtları ve sürümlü geçmiş, bütçe rezervasyonlu sağlayıcı portu ve metadata tabanlı erişim eklendi. 27 yeni ve 175 önceki test geçti. Yeni analizler `kb-1.1.0` ve `compatibility-1.0.1` ile kaydedilir. Tarihî analizler kendi sürümlerine bağlıdır. Yapılandırılmış açıklama yalnız eksiksiz ve doğrulanmış kaynak pasajlarını yayımlar. Hesap erişimi, onaylı bütçe, canlı model yanıtı, nihai sınırlar ve geniş AI kalite ölçümü açık. ADR-003 koşullu. [Teslim ve doğrulama](progress-log.md#geliştirme-grup-4-teslimi).

## Geliştirme Grup 5

DEV-010–DEV-012 teslimi 16 Aralık 2026’da paylaşılan sonuç raporu ve kullanıcının Swagger UI, sağlık kontrolü ve boş analiz geçmişi ekran görüntüleri üzerinden incelendi.

DEV-013 sürümlü Türkçe açıklama üretimi, DEV-014 Pydantic doğrulaması ve kaynak güvenliği, DEV-015 yerel backend doğrulaması incelemeye hazır. 202 regresyon ile 16 yeni test geçti. 162 çekirdek testi %94,66 satır kapsamı sağladı. ADR-003 koşullu. Canlı AI kabulü, bağımsız kalite ölçümleri ve tam kabul koşusu açık. Aşama 06 kesin kabul bekliyor. [Test ve kapanış kaydı](../06-testing/README.md).

## Aşama 07 başlangıcı

16 Aralık 2026’da DEV-013–DEV-015 teslimi paylaşılan sonuç raporu üzerinden incelendi. Kullanıcı Aşama 06 için koşullu geliştirme kabulü verdi ve Aşama 07’ye geçişi onayladı. ADR-003 koşullu. Canlı AI, hesap ve bütçe doğrulaması, bağımsız kalite ölçümleri, RES-014 deneyi ve tam kabul koşusu açık.

UI-001–UI-003 incelemeye hazır. Kontrol paneli ve yeni analiz formu gerçek API ile doğrulandı. [Uygulama planı](progress-log.md#aşama-07-uygulama-planı) ve [frontend rehberi](../../frontend/README.md).

## Arayüz Grup 2

UI-001–UI-003 teslimi paylaşılan sonuç raporu üzerinden incelendi. Kullanıcının kontrol paneli ve yeni analiz ekran görüntüleri incelendi. Kullanıcıya ait ek işlevsel test sonucu bildirilmedi.

UI-004–UI-006 incelemeye hazır. API-203–205 ile özet, bağımlılık kanıtı ve ayrı kurum kararı gösteriliyor. 218 backend ve 15 frontend testi geçti. Üst menü 320, 390 ve 1280 pikselde kontrol edildi. [Tarayıcı kanıtları ve sınırlılıklar](../../frontend/README.md#analiz-ayrıntıları).

## Arayüz Grup 3

UI-004–UI-006 teslimi paylaşılan sonuç raporu üzerinden incelendi. Kullanıcı UI-004–UI-006 ekran görüntülerini de paylaştığını teyit etti. Önceki paylaşım kaydı düzeltildi.

UI-007–UI-009 incelemeye hazır. 218 backend ve 25 frontend testi, tip kontrolü ve üretim derlemesi geçti. Sağlayıcı kapalıyken rapor erişimi sürdü. [Doğrulama ve sınırlar](../../frontend/README.md#açıklama-rapor-ve-geçmiş). ADR-003 koşullu, canlı AI kabulü açık.

## Aşama 07 kapanış değerlendirmesi

UI-007–UI-009 sonuç raporu incelendi. Önceki kullanıcı görüntüleri bu oturumda yeniden açılamadı. Görsel kontroller yerel uygulamada gerçekleştirildi.

UI-010 incelemeye hazır. 218 backend ve 28 frontend testi geçti. Dosya kaldırma ve sayfalama odağı düzeltildi. [Kabul kanıtları ve sınırlar](../06-testing/README.md#ui-010--16-aralık-2026). ADR-003 koşullu, canlı AI ve bağımsız kalite ölçümleri açık. Kesin kabul verilmedi.

## Henüz kesinleşmemiş kararlar

- Desteklenecek ilk lisans ve kural kümesi ile ayrıntılı kabul ölçütleri
- Onaylanan yığının yama sürümleri ve çalışma ortamı doğrulaması
- AI hesap erişimi, bütçe, gizlilik ve Türkçe atıf kalitesi
- Lisans/veri kaynakları ve eşleştirme stratejisi
- Uyumluluk ve risk sınıflandırma modeli
- Kuruma özgü politika değerlendirme yaklaşımı
- Veri tabanı, kullanıcı arayüzü ve dağıtım yaklaşımı
- Proje lisansı

## Mevcut dokümanlar

Yönetim belgeleri `docs/00-project-management/`, araştırma planı `docs/01-domain-research/`, gelecek aşamaların amaç dosyaları ilgili numaralı klasörlerde, ADR dizini `docs/adr/` ve doküman şablonu `docs/templates/` altındadır. Tam envanter [document-register.md](document-register.md) dosyasındadır.

## Açık sorunlar

- Sonraki canlı kullanım öncesi ücretsiz katman ve kalan kota yeniden doğrulanmalıdır.
- Teknoloji ve kapsam kararları, ilgili araştırma ve gereksinim aşamalarından önce alınmamalıdır.
- Yer tutucu klasörler çıktıların tamamlandığı anlamına gelmez.

## Aşama 07 kabulü — 17 Aralık 2026

UI-010 sonuç raporu ve test kayıtları incelendi. Kullanıcı Aşama 07 geliştirmesini ve yerel doğrulamayı kabul etti. Tam kabul, ADR-003, canlı AI ve bağımsız kalite ölçümleri açık.

[Aşama 08 uygulama planı](progress-log.md#aşama-08-uygulama-planı). INT-001–003 incelemeye hazır.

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

TST-001–003 kapsamında 68 gereksinim ve 39 AC eşlendi, 15 zorunlu kural vakası geçti, yanlış ALLOW 0/14. Sekiz yerel REST işlemi ve SQLite hata kurtarma doğrulandı.

[TST-001 planı](../06-testing/group-one-test-plan.md) · [Koşu ve ölçüm](../06-testing/README.md#aşama-09-grup-1). 257 backend ve 28 frontend testi geçti. Çekirdek %95,14 ve geniş ölçüm %95,13. Yeni canlı çağrı yok. SUC-001, SUC-004–006, bağımsız pilot incelemesi, RES-014 deneyi ve kesin performans/maliyet koşulları açık.

## Aşama 09 Grup 1 kabulü ve Grup 2

17 Aralık 2026’da kullanıcı TST-001–003 teslimini `8e8ed3e0e31dafd560db8b20e1868456d36b582e` sonuç raporuna dayanarak kabul etti. 257/257 backend, 28/28 frontend, toplam 285 başarılı test, %95,14 çekirdek kapsamı, 15/15 zorunlu kural, 0/14 yanlış ALLOW ve 8/8 REST işlemi kaydedildi. 68/68 gereksinim ve 39/39 kabul kriterinin test izi mevcut. Bu izler nihai kabul anlamına gelmez.

TST-004 tarayıcı akışları, TST-005 AI güvenliği ve TST-006 gecikme ölçümleri tamamlandı. Masaüstü odağı Grup 3’te düzeltildi. Fiziksel cihaz ve ekran okuyucu doğrulaması açık.

[Grup 2 test raporu](../06-testing/group-two-evaluation.md). 259 backend ve 28 frontend testi geçti. SUC-001 ve SUC-004–006 açık. ADR-003 koşullu. Kalan proje kotası doğrulanmadı. Üç tekrar ve yedi pilot korundu. 24 saatlik çağrı koruması değişmedi. Yeni canlı çağrı yapılmadı.

## Aşama 09 Grup 2 kabulü ve Grup 3

Kullanıcı TST-004–006 teslimini 17 Aralık 2026 tarihinde paylaşılan rapora dayanarak kabul etti. Akademik modun geliştirilmesine izin verdi. Canlı yürütüm onayı verilmedi.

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

## Yeni sohbet açıldığında okunacak dosyalar

1. `AGENTS.md`
2. `docs/00-project-management/roadmap.md`
3. `docs/00-project-management/progress-log.md`
4. `docs/00-project-management/handover.md`
5. Göreve ilişkin plan, gereksinim, tasarım veya ADR belgeleri

Yeni görevden önce `git status` ve uzak branch durumu kontrol edilmelidir.

## Değişiklik geçmişi

| Sürüm | Tarih | Açıklama |
|---|---|---|
| 0.1.0 | 2026-12-13 | İlk devir kaydı oluşturuldu |
| 0.2.0 | 2026-12-13 | ENV-006 tamamlanma ve push doğrulama sonuçları eklendi |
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
