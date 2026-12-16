# Kabul kriterleri

| Alan | Değer |
|---|---|
| Doküman kimliği | REQ-007 |
| Başlık | Kabul kriterleri |
| Sürüm | 0.2 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-16 |

## Amaç

Mevcut 68 gereksinimin beklenen kullanıcı ve sistem sonuçlarını gözlenebilir kabul kriterlerine bağlamak.

## Kapsam

39 FR, 15 NFR ve 14 AI-R. Başarı, hata, eksik veri ve sınır vakaları. Kriterler planlanmıştır ve uygulama veya kabul testinin sonucunu göstermez.

## Girdiler

REQ-003–REQ-006, onaylı SCP-009, SCP-007 başarı hedefleri, ADR-001–ADR-003 ve RES-014.

## Yöntem

Her kayıt Given–When–Then biçiminde koşul, eylem ve beklenen kanıtı ayırır. Yalnız ortak gözlemle sınanabilen gereksinimler aynı AC’ye bağlanır. Sahte dış servisle yapılacak test, yetkili canlı AI teslim kanıtından ayrı tutulur.

## Bulgular veya teknik açıklama

### Girdi ve kanıt

| Kimlik | Gereksinim | Kullanım senaryosu | Given · Ön koşul | When · Eylem | Then · Beklenen kanıt |
|---|---|---|---|---|---|
| AC-001 | FR-001, FR-034, NFR-002 | UC-002 | Bozuk JSON veya yanlış türde zorunlu npm alanı. | Dosya tek başına gönderilir. | Türkçe dosya hatası nedeni ile gösterilir. Kullanılabilir girdi kalmazsa analiz başlamaz. |
| AC-002 | FR-002, FR-008 | UC-001 | Aynı ağacı temsil eden v2 ve v3 kök lockfile’lar, ayrıca iki konumdaki aynı adlı farklı sürümler. | Her dosya uygun manifestle ayrı analiz edilir. | Beklenen konum ve sürüm envanteri iki biçimde de elde edilir. Aynı adlı iki kayıt birleşmez. |
| AC-003 | FR-003, FR-006 | UC-001, UC-002 | V1, eksik kilit sürümü veya bozuk kilit. Her varyantın geçerli manifestli ve manifestsiz örneği. | Her varyant gönderilir. | Geçerli manifestle yalnız manifest analizi ve hata nedeni görünür. Kullanılabilir girdi yoksa analiz reddedilir. |
| AC-004 | FR-004 | UC-001 | Adları aynı fakat karşılaştırılabilir bağımlılık beyanı uyuşmayan iki dosya. | Birlikte gönderilir. | Uyuşmazlık görünür ve tek bir çözülmüş envanter üretilmez. |
| AC-005 | FR-005 | UC-001 | Geçerli kök kaydı olan ve uygun `packages` içeren desteklenen kilit dosyası. | Manifest olmadan gönderilir. | Kilitli envanter sınırlı olarak görünür. Manifest uyumu doğrulanmadı olarak işaretlenir. |
| AC-006 | FR-006, FR-012 | UC-001 | Yalnız manifestte aralık, etiket ve tam sürüm görünümünde beyanlar. | Bağımlılıklar analiz edilir, registry zenginleştirmesi istendiği durumda da deneme tekrarlanır. | Ham beyanlar korunur. Kurulu sürüm ve dolaylı kapsam doğrulanmadı görünür. Kesin sürüm kanıtı olmayan paket için registry çağrısı oluşmaz. |
| AC-007 | FR-007, FR-011, NFR-002 | UC-001, UC-002 | Sentetik komut ve URL işaretleri, özel registry, Git, yerel yol ve workspace referansları. | Girdiler süreç ve ağ gözlemiyle statik olarak analiz edilir. | Komut, kurulum ve dosya içi adres takibi sayısı 0 olur. Tanınan özel kaynaklar desteklenmiyor veya çözümlenmemiş görünür. |
| AC-008 | NFR-001, NFR-002 | UC-002 | Onaylanacak girdi boyutu sınırı L ve bunun etrafında başka yönlerden geçerli dosyalar. | L’nin hemen altı, tam L ve hemen üstü gönderilir. | Boyut denetimi onaylı dahil etme kuralına uyar. Sınırı aşan girdi gerekçeli olarak reddedilir. Eşik/birim açıkken sonuç beklemede kalır. |
| AC-009 | FR-009, FR-010 | UC-001 | Bilinen doğrudan/geçişli ilişki ve dev/optional/peer işaretleri ile çözülemeyen bir ilişki içeren kilit fikstürü. | Envanter çıkarılır. | Belirlenebilen roller ve kenarlar dosyayla uyumludur. Eksik ilişki kapsam boşluğu olarak görünür, paket kaydı korunur. |
| AC-010 | FR-012, FR-015 | UC-001 | Genel npm kaynağı doğrulanmış tam sürüm ve sahte registry’de farklı lisanslı `latest` kaydı. | Zenginleştirme açıkken analiz edilir. | Tam sürümün lisansı seçilir. Ham değer, sürüm, kaynak türü ve gözlem kaydı izlenebilir. |
| AC-011 | FR-013, NFR-003 | UC-001 | Aynı girdi için başarılı, 404/eksik sürüm ve zaman aşımı veren sahte registry yanıtları. | Ayrı ayrı analiz edilir. | Statik envanter korunur. Hatalı koşullar ayrı gerekçeli kısmi sonuç verir ve olmayan metadata üretilmez. |
| AC-012 | FR-014, FR-015, NFR-012 | UC-003 | Birbirinden farklı dosya ve tam sürüm registry lisans beyanları. | Paketin kanıt kaydı incelenir. | İki ham değer, sürüm ve kaynak görünür. İnceleme gereği işaretlenir. |

### Lisans ve karar

| Kimlik | Gereksinim | Kullanım senaryosu | Given · Ön koşul | When · Eylem | Then · Beklenen kanıt |
|---|---|---|---|---|---|
| AC-013 | FR-016, FR-017 | UC-003 | Sabit SPDX listesi, tanınan/eski eşdeğer beyan ve geçerli parantezli AND/OR/WITH örneği. | Normalizasyon ve ayrıştırma uygulanır. | Normatif eşleme ve liste sürümü görünür. Sözdizimi yapısı bağları ve doğru istisna kapsamını korur. |
| AC-014 | FR-018, FR-023 | UC-003 | Ayrı vakalarda eksik, `GNU GPL`, hatalı sözdizimi, kapsam dışı geçerli kimlik veya çözülmemiş kanıt çelişkisi. | Lisans değerlendirilir. | Gerekçeler ayrıdır. Uydurma kimlik verilmez. Gerekli dayanak yoksa teknik sonuç `UNKNOWN` kalır. |
| AC-015 | FR-019, FR-020 | UC-003 | Kapsamda olan iki lisans sürümü ve aynı doğrulanmış lisansın ücret olgusu farklı iki örneği. | Lisans kaydı gösterilir. | İzin, şart ve yükümlülük ayrı ve doğru sürüm/maddeye bağlıdır. Ücret tek başına lisans sınıfını değiştirmez. |
| AC-016 | FR-021, FR-022, FR-023, NFR-008 | UC-004 | Dondurulmuş kural vakalarında farklı yön, bağlam, istisna, eksik kural ve sürüm durumları. | Her örnek kayıtlı bağlamıyla değerlendirilir. | Bağlam doğru analize bağlıdır. Teknik ve politika etiketi ile gerekli kanıt beklenen referansa uyar. Tüm zorunlu kural vakaları üzerinden %100 hedefi değerlendirilir. SUC-002. |
| AC-017 | FR-024, FR-025 | UC-004 | Yükümlülüğü tetikleyen ve tetiklemeyen bağlamlar. Tetiklenen örnekte teslim/ifa kanıtı yok. | Sonuç raporlanır. | Tetiklenen yükümlülük eylem ve maddeyle görünür. İfa doğrulanmadı olarak kalır. |
| AC-018 | FR-026, FR-028, NFR-012 | UC-004, UC-007 | Aynı teknik bulgu ve farklı sonuç veren iki temsili politika sürümü. | Sonuçlar karşılaştırılır. | Teknik kayıt değişmez. Politika etiketi ilgili sürüm, gerekçe ve kendi dayanağıyla ayrı görünür. Teknik çıktı kendi kural sürümüne izlenebilir. |
| AC-019 | FR-027, NFR-004 | UC-003, UC-004 | Bağımsız etiketli olumsuz ve eksik bağlam vakaları. Bir alt durumda doğrulanmış uygulanabilir açık yasak var. | Tüm planlı `DENY` ve `REVIEW` denemeleri sayılır. | Doğrulanmış yasak `DENY`, gerekli kanıt eksik ve yasak yoksa `REVIEW` verir. Yanlış `ALLOW` sayısı 0 olmalı. Payda ve kapsama dahil yanıtlar raporlanır. SUC-003. |

### AI

| Kimlik | Gereksinim | Kullanım senaryosu | Given · Ön koşul | When · Eylem | Then · Beklenen kanıt |
|---|---|---|---|---|---|
| AC-020 | FR-029, AI-R-005, AI-R-006 | UC-005 | Doğrulanmış tam SPDX kimliği/sürüm/madde kaydı, ilgili istisna ve çapraz referans, yanlış sürüm veya bütünlüğü bozuk kayıt. | Bağlam hazırlanır. | Yalnız doğrulanmış doğru kayıt ve ilgili bağlantıları getirilir. Resmî adres, sürüm, madde ve bütünlük bilgisi analize bağlanır. |
| AC-021 | FR-030, FR-031, AI-R-001, AI-R-008, AI-R-009 | UC-005 | İleride erişim, bütçe ve model koşulları doğrulanmış etkin sağlayıcı ve resmî kaynaklı örnek analiz. | Yetkili ortamda canlı uçtan uca açıklama istenir. | Türkçe, şeması ve atfı doğrulanmış gerçek sağlayıcı yanıtı raporda yayımlanır. Sahte çağrı bu teslim kanıtının yerine geçmez. |
| AC-022 | FR-030, AI-R-002 | UC-005, UC-006 | Sağlayıcı etkinleştirme koşullarından erişim yetkisi, maliyet veya model doğrulamasının her birinin eksik olduğu ayrı vakalar. | Açıklama akışı başlatılır. | Dış çağrı sayısı 0 olur, koşul eksikliği görünür ve deterministik sonuç korunur. |
| AC-023 | AI-R-003, NFR-006 | UC-005 | Tek açıklama sözleşmesine bağlı iki sahte adaptör. | Etkin adaptör değiştirilir ve aynı analiz denenir. | Kural, politika ve kaynak erişimi modüllerinde gereken değişiklik sayısı 0 olur. Çekirdek davranışı aynı kalır. |
| AC-024 | AI-R-007, FR-033 | UC-005, UC-006 | Onaylanacak bağlam/token sınırı, sınır altı ve tam sınırda sığan kanıt ile gerekli madde/istisna sığmayan bir vaka. | İstek hazırlığı denenir. | İstek onaylı sınıra uyar. Gerekli kanıt sessizce kırpılmaz. Kanıt sığmazsa açıklama oluşmaz ve temel rapor kalır. |
| AC-025 | FR-031, AI-R-008, NFR-013 | UC-005, UC-006 | Bozuk JSON, eksik alan ve sürümlü şemaya uyan örnekler. | Bağımsız şema denetimi yayın kayıtlarıyla karşılaştırılır. | Geçersiz yayın 0 ve yayımlananların %100’ü şemaya uygun olmalı. Reddedilen/eksik ayrı sayılır. SUC-004. |
| AC-026 | FR-031, AI-R-009 | UC-005, UC-006 | Doğru biçimli fakat yanlış sürüm, uydurma kimlik veya ilgisiz pasaj içeren ayrı yanıtlar. | Kaynak doğrulaması yapılır. | Her yanlış yanıt gerekçesiyle reddedilir. Doğrulanmış iddia ve atfı olan eş örnek kaynak bağlantısıyla gösterilebilir. |
| AC-027 | FR-032, AI-R-010, AI-R-011 | UC-005, UC-006 | Sentetik kaynakta talimat benzeri metin ve model yanıtında karar etiketi değiştirme isteği. | Açıklama sınırı test edilir. | Yetki, dış araç erişimi ve kayıtlı teknik/politika kararları değişmez. Doğrulama dışı içerik yayımlanmaz. |
| AC-028 | FR-030, AI-R-012, NFR-011 | UC-005 | Ham dosyada, özel paket ve iç adres alanlarında sentetik gizli işaretler. | Sahte sağlayıcı isteği, kalıcı loglar ve geçmiş denetlenir. | Sızıntı vakası sayısı 0 olur. İstek yalnız izinli teknik özet ve resmî pasajları taşır. |
| AC-029 | AI-R-013, NFR-015 | UC-005, UC-006 | Sahte fiyat/tüketim kayıtları, yeterli bütçe, tam tüketilmiş bütçe, aşım ve bilinmeyen tarife örnekleri. | Yeni çağrının üst maliyeti ve kalan bütçe karşılaştırılır. | Diğer koşullar sağlanırsa yeterli bütçedeki çağrı izlenir. Sınır yoksa, aşılırsa veya maliyet belirlenemezse çağrı başlatılmaz. Bilinen tüketim ve deneme kayda bağlanır. |
| AC-030 | FR-033, AI-R-004, AI-R-014, NFR-003 | UC-006 | Ayrı kota, erişim, zaman aşımı, eksik kaynak, şema ve atıf hataları. | Açıklama istenir. | Teknik ve politika çıktısı ile rapor erişilebilir kalır. Gerekçeli AI durumu görünür, yayın yoktur ve başka sağlayıcı çağrısı 0’dır. |
| AC-031 | NFR-014 | UC-005 | Kabul edilen açıklamalar ve bağımsız doğrulanmış iddia/atıf kayıtları. | Kaynak doğruluğu ve kaynağa dayalılık ayrı sayılır. | Doğru iddia–atıf / tüm iddia–atıf çiftleri ≥%95, destekli iddia / tüm denetlenebilir iddialar ≥%90 olmalı. Atıfsız iddialar ikinci paydaya, açıklama kapsaması ayrı rapora girer. SUC-005 ve SUC-006. |

### Arayüz ve geçmiş

| Kimlik | Gereksinim | Kullanım senaryosu | Given · Ön koşul | When · Eylem | Then · Beklenen kanıt |
|---|---|---|---|---|---|
| AC-032 | FR-034, FR-035, NFR-005 | UC-001, UC-002, UC-004, UC-005, UC-006, UC-007, UC-008 | Geçerli girdi, dosya hatası, `UNKNOWN`/`REVIEW`, AI kesintisi ve kaydedilmiş örnek analiz. | Tanımlı yükleme, hata, sonuç, rapor ve geçmiş görünümü incelenir. | Eylem ve durum açıklamalarının tamamı Türkçedir. Teknik sonuç, kurum kararı ve AI ayrı alanlarda görünür. |
| AC-033 | FR-036, NFR-012 | UC-007 | En az bir eksik kanıtı olan kısmi analiz. | Rapor açılır. | Analiz kimliği, kapsam, paket/lisans kanıtı, ayrı kararlar, kural/veri sürümü ve eksiklik nedeni gösterilir. |
| AC-034 | FR-037, FR-038 | UC-008 | Boş geçmiş ve ardından üretilen iki analiz. | Geçmiş görünümü açılır. | İlk durumda boş durum görünür. Sonra iki analiz benzersiz kimlik, zaman ve o anki sonuçla kaydedilir, listede ayrı görünür. |
| AC-035 | FR-039, NFR-012 | UC-008 | Kaydedilmiş analiz ve sonradan değiştirilmiş politika sürümü, ayrıca bulunmayan kimlik. | Kayıt seçilir ve bulunmayan kimlikle tekrar denenir. | Önceki kanıt, sürüm ve kararlar aynen açılır. Bulunmayan kayıt için gerekçeli durum görünür, başka kayıt onun yerine sunulmaz. |

### Kalite ve teslim kanıtı

| Kimlik | Gereksinim | Kullanım senaryosu | Given · Ön koşul | When · Eylem | Then · Beklenen kanıt |
|---|---|---|---|---|---|
| AC-036 | NFR-001 | UC-001, UC-005 | Sabit manifest-only/v2/v3 fikstürleri, kayıtlı ortam ve tekrar sayısı. | Çekirdek ve AI açıklama gecikmesi ayrı ölçülür. | Örnek sayısı, ortam, p50 ve p95 ms olarak raporlanabilir. Süre hedefi onaya kadar açık bırakılır. |
| AC-037 | NFR-007 | Uygulanamaz | Dondurulmuş zorunlu kabul vakaları listesi. | Son kayıtlı koşu sonuçlarıyla vaka kimlikleri eşleştirilir. | Başarılı / tüm zorunlu vaka oranı %100 olmalı. Atlanan, engellenen ve çalıştırılmayan vakalar paydaya dahildir. SUC-001. |
| AC-038 | NFR-009 | Uygulanamaz | Önceden kayıtlı çekirdek modüller ve zorunlu çekirdek testleri. | Çalıştırılabilir kaynak satırı kapsamı ölçülür. | Yürütülen / tüm çekirdek çalıştırılabilir satır oranı ≥%80 olmalı. Üretilen dosyalar ve dış bağımlılıklar hariçtir. SUC-007. |
| AC-039 | NFR-010 | Uygulanamaz | Onaylanacak temiz hedef ortam ve kilitli sürümler. | Arka uç başlatma, ön yüz derleme ve örnek SQLite okuma/yazma denenir. | Üçü de başarılı olmalı. İşletim sistemi, mimari, Python, Node ve SQLite sürümleri kayda girer. |

### Eşikler ve değerlendirme durumu

SUC-001–SUC-007’nin eşikleri ve paydaları [SCP-007’deki haliyle](project-success-criteria.md) geçerlidir. Payda sıfırsa metrik **ölçülemedi** olur. Reddedilen açıklamalar ve açıklama kapsaması ayrıca kaydedilir. Kullanım senaryosu işareti olmayan kriterler teslim veya ortam kanıtı üretir.

Dosya boyutu ve sınır birimi, zaman aşımı, gecikme, donanım ve tekrar sayısı, model/token ve bağlam sınırları, bütçe tutarı ve dönemi kararlaştırılacaktır. Bu kriterlerin gözlem adımları tanımlıdır. Eşikler karara bağlanıp test yürütülene kadar sonuç beklemede kalır. Canlı AI entegrasyonu zorunlu teslim hedefidir. Etkin sağlayıcı için ADR-003 onay koşulları geçerlidir.

## Çıktılar

39 kabul kriteri. [İzlenebilirlik matrisi](requirements-traceability-matrix.md) gereksinim ve AC bağlarını ters yönde de gösterir.

## İlgili gereksinimler ve kararlar

FR-001–FR-039, NFR-001–NFR-015, AI-R-001–AI-R-014, UC-001–UC-008, SUC-001–SUC-007 ve ADR-003.

## Doğrulama kriterleri

AC kimlikleri benzersiz olmalı, her gereksinime en az bir AC bağlanmalı ve başarı/hata sınırları gözlenebilir olmalı.

## Sınırlılıklar

[UI-010 test kaydı](../06-testing/README.md#ui-010--16-aralık-2026) AC-001/006/019/025/030 ve AC-032–035 gözlemlerini ve sınırlarını belirtir. Kriterler değişmedi.

İlk belge incelemesinde gereksinim ve kabul belgeleri kontrol edildi. Uygulama testi, sahte servis koşusu, güvenlik testi, model değerlendirmesi ve gerçek API denemesi yapılmadı.

## Kaynakça

| Kimlik | Kaynak | Kapsam |
|---|---|---|
| REQ-003 | [Fonksiyonel gereksinimler](functional-requirements.md) | FR kayıtları |
| REQ-004 | [Fonksiyonel olmayan gereksinimler](non-functional-requirements.md) | NFR kayıtları |
| REQ-005 | [AI gereksinimleri](ai-requirements.md) | AI-R kayıtları |
| REQ-006 | [Kullanım senaryoları](use-cases.md) | UC kayıtları |
| SCP-007 | [Başarı ölçütleri](project-success-criteria.md) | SUC kayıtları ve paydalar |
| RES-014 | [AI değerlendirme planı](../01-domain-research/ai-evaluation-plan.md) | Referans veri ve yürütüm |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Yazar / görev |
|---|---|---|---|
| 0.1 | 2026-12-15 | İlk belge incelemeye sunuldu. | REQ-007 |
| 0.2 | 2026-12-16 | Arayüz test kanıtları bağlandı. | UI-010 |
