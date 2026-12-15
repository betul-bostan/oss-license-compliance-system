# Modüler ve katmanlı mimari

| Alan | Değer |
|---|---|
| Doküman kimliği | DES-002 |
| Başlık | Modüler ve katmanlı mimari |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

## Amaç

Modüllerin karar, iş akışı, dış servis ve veri sunumu sorumluluklarını test edilebilir sınırlarla tanımlamak.

## Kapsam

Dört katman, modül sözleşmeleri ve kaynak dizini önerisi. Adlar ve veri biçimleri kavramsaldır.

## Girdiler

[Sistem mimarisi](system-architecture-design.md), [SRS](../03-requirements/software-requirements-specification.md), [MVP kapsamı](../03-requirements/mvp-scope-definition.md) ve ADR-001–ADR-003.

## Yöntem

Her modüle birincil sorumluluk ve girdi/çıktı sınırı ata. Dış etkileri uygulamanın sahip olduğu portların arkasında tut. Hata koşullarını gereksinimlerle ilişkilendir.

## Bulgular veya teknik açıklama

### Katmanlar ve bağımlılık yönü

- **Presentation** Türkçe web görünümlerini ve HTTP giriş/çıkış uyarlamasını içerir. Web, API’ye REST üzerinden erişir. API, Application kullanım akışlarını çağırır.
- **Application** analiz orkestrasyonuna, açıklama yayın denetimine, rapor ve geçmiş işlemlerine sahip olur. Domain’i çağırır ve dış etkiler için portları tanımlar.
- **Domain** statik npm, SPDX, teknik kural ve kurum politikası modellerini içerir. İşlevler açık girdilerden sonuç üretir. HTTP, veri tabanı, AI ve çerçeve bağımlılıkları bu katmanın dışındadır.
- **Infrastructure** uygulama portlarını npm, SQLite ve AI sağlayıcısı için uygular. Başlangıç bileşimi, somut adaptörleri uygulama servislerine bağlar. Çalışma anında uygulama adaptörü port üzerinden kullanır. Kaynak kodu bağımlılığı adaptörden portun sahibi olan Application katmanına yönelir.

### Modül sözleşmeleri

| Kimlik / modül | Katman | Sorumluluk ve ön koşul | Mantıksal arayüz ve girdi → çıktı | Hata ve doğrulama odağı |
|---|---|---|---|---|
| MOD-001 Türkçe arayüz | Presentation | API sözleşmesinden yükleme, sonuç, rapor ve geçmiş sunar. | Analiz gönderimi, rapor/geçmiş okuma → yerelleştirilmiş görünümler | Girdi ve servis hatası görünür. Teknik, politika ve AI alanlarının ayrı sunumu denetlenir. |
| MOD-002 HTTP sınırı | Presentation | İzinli dosya ve bağlam girdisini iş akışına aktarır. Yapısal ve boyut sınırını uygular. | Yükleme veya analiz kimliği → uygulama komutu ya da güvenli hata, yanıt DTO’su | Geçersiz istek, boyut sınırı ve bulunmayan kayıt açık sonuç verir. |
| MOD-003 Analiz orkestrasyonu | Application | Kullanılabilir statik girdiden çekirdek analiz yürütür. Kural, politika ve veri sürümlerini aynı analize bağlar. | Analiz isteği ve kullanım bağlamı → anlık görüntü ve kapsama uyarıları | Uyuşmazlıkta birleşim yok. Registry hatasında kısmi analiz. Çekirdek ve AI süreleri ayrı ölçülebilir. |
| MOD-004 npm çözümleyici | Domain | Verilen JSON verisinden çalıştırmadan envanter ve bilinen ilişkileri çıkarır. | Manifest/kilit içeriği → envanter, kaynak türü, rol, konum, sürüm kanıtı, dosya durumu | v2/v3, yalnız kilit/manifest, uyuşmazlık ve desteklenmeyen kaynak vakaları. |
| MOD-005 SPDX ve kanıt | Domain | Sürümlü sözlükle normalleştirir, ifadeyi ayrıştırır ve ham kanıtları korur. | Beyanlar ve veri sürümü → ifade yapısı, kimlik, kanıt listesi ve belirsizlik | Belirsiz, kapsam dışı, çatışan veya hatalı ifadeye uydurma kimlik verilmez. |
| MOD-006 Teknik uyumluluk | Domain | Yön, bağlam ve sürüme göre teknik kuralı ve yükümlülüğü değerlendirir. | Normalleştirilmiş lisans, kullanım bağlamı, kural ve dayanak → teknik karar, tetikleyici, ifa durumu | Kural/kanıt eksikliği `UNKNOWN`. Yükümlülük tespiti ifa kanıtından ayrıdır. |
| MOD-007 Kurum politikası | Domain | Teknik bulguyu ve politika dayanağını ayrı değerlendirir. | Bulgular, sürümlü politika → ayrı `ALLOW`, `DENY` veya `REVIEW` kararı ve gerekçe | Eksik kanıt, uygulanabilir yasak ve yanlış `ALLOW` vakaları denetlenir. |
| MOD-008 Lisans ve kaynak deposu | Infrastructure | Resmî pasaj, lisans özeti, SPDX veri sürümü ve sürümlü kural/politika kayıtlarını sağlar. | `KnowledgeReader`: kimlik, sürüm, madde → kaynak referansı, bütünlük bilgisi, pasaj veya eksiklik | Yanlış sürüm, kayıp, bozuk kaynak ve zorunlu çapraz referanslar denetlenir. |
| MOD-009 npm adaptörü | Infrastructure | Genel npm hedefinden yalnız uygun paketin tam sürüm kaydını okur. | `RegistryReader`: doğrulanmış paket ve tam sürüm → metadata veya gerekçeli başarısızlık | `latest`, özel hedef, bulunamadı ve zaman aşımı ayrı vakalardır. |
| MOD-010 AI açıklama akışı | Application | Yetki, bütçe, bağlam ve gizlilik kapıları, metadata erişimi ve yayın doğrulaması. | Salt okunur analiz → doğrulanmış açıklama veya gerekçeli durum | Eksik kaynak, kesinti, geçersiz şema/atıf ve manipülatif içerik reddedilir. Çekirdek kaydı korunur. |
| MOD-011 Sağlayıcı adaptörü | Infrastructure | Yalnız etkin sağlayıcıya ortak sözleşmeyi uyarlar. | `ExplanationProvider`: denetlenmiş bağlam → aday çıktı, tüketim bilgisi veya hata | Kota, zaman aşımı ve erişim hatası normalleştirilir. Otomatik başka sağlayıcıya geçiş yok. |
| MOD-012 Rapor ve geçmiş | Application | Çekirdek analizi ve doğrulanmış açıklama durumunu kaydeder ve geçmişi sunar. | Anlık görüntü veya kimlik → kayıt sonucu, özet liste veya sürüme bağlı rapor | Güncel kurallarla eski kaydı yeniden hesaplama yapılmaz. Kayıt hatası açık gösterilir. |
| MOD-013 SQLite geçmiş adaptörü | Infrastructure | Kalıcı anlık görüntü ve açıklama kayıtlarını ayrı yazma işlemleriyle saklar. | `AnalysisRepository`: kaydet, listele, kimlikle aç. Açıklama için sonuç alanlarına yazamayan ayrı işlem. | Çekirdek yazma atomiktir. Hata halinde kısmi çekirdek kayıt bırakılmaz. |

### Kaynak dizini önerisi

| Dizin | İçerik |
|---|---|
| `frontend/src/` | Türkçe ekranlar, görünüm bileşenleri ve REST istemcisi. MOD-001 |
| `backend/app/presentation/` | API sınırı, istek ve yanıt modelleri. MOD-002 |
| `backend/app/application/` | Analiz, açıklama, raporlama ve bunların ihtiyaç duyduğu portlar. MOD-003, MOD-010, MOD-012 |
| `backend/app/domain/` | npm, SPDX, teknik uyumluluk ve politika. MOD-004–MOD-007 |
| `backend/app/infrastructure/` | Kaynak, registry, AI ve SQLite geçmiş adaptörleri. MOD-008, MOD-009, MOD-011, MOD-013 |
| `backend/app/` | Uygulamanın başlangıcında port–adaptör bileşimi |
| `backend/tests/` | Planlanan domain birim testleri, port senaryoları ve API bütünleşimi |

### İlkelerin somut karşılığı

- **Tek sorumluluk ve separation of concerns.** Teknik kural, kurum kararı ve açıklama ayrı üretilir, kaydedilir ve gösterilir. Ayrıştırma ağdan ayrıdır.
- **Açık/kapalı ve yerine geçebilme.** Yeni sağlayıcı adaptörü aynı açıklama girdisi, aday çıktı ve hata sözleşmesine uyar. Sağlayıcı seçimi teknik modülleri değiştirmez.
- **Arayüz ayrımı ve dependency inversion.** Registry, lisans kaynak okuma, geçmiş ve açıklama ayrı portlardır. Yalnız açıklama üreten adaptöre veri tabanı veya karar yazma arayüzü verilmez.
- **Test edilebilirlik.** Domain sabit girdilerle sınanabilir. Uygulama akışları sahte portlarla, adaptörler sözleşme ve entegrasyon senaryolarıyla denetlenebilir. Sağlayıcı kesintisinden bağımsız rapor erişimi kaydedilmiş bir çekirdek analizle sınanabilir.

## Çıktılar

13 modül, dört katman ve dört dış etki portu için sorumluluk sınırları. [Diyagramlar](../05-design/uml-and-process-diagrams.md) bu sınırları farklı görünümlerde kullanır.

## İlgili gereksinimler ve kararlar

39 FR, 15 NFR ve 14 AI-R ile 39 AC bağlantısı [RTM’de](../03-requirements/requirements-traceability-matrix.md) tutulur. ADR-002 katmanları, ADR-003 sağlayıcı sınırını belirler.

## Doğrulama kriterleri

Katman yönleri çevrim oluşturmamalı. Her modülün tanımlı girdisi, çıktısı ve hata yolu olmalı. AI reddi veya sağlayıcı değişimi teknik karar ve politika yazma yetkisi oluşturmamalı.

## Sınırlılıklar

Dizin ve port adları öneridir. Uç nokta ve fiziksel veri sözleşmeleri, deneme/kullanım kayıtlarının şeması, erişim ve saklama ayrıntıları ile test gerçekleştirimleri sonraki görevlere bırakılır.

## Kaynakça

[ADR envanteri](../adr/README.md), [risk kaydı](../03-requirements/risk-register.md), [kabul kriterleri](../03-requirements/acceptance-criteria.md).

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Yazar / görev |
|---|---|---|---|
| 0.1 | 2026-12-15 | İlk tasarım incelemeye sunuldu. | DES-002 |
