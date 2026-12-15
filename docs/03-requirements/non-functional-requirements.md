# Fonksiyonel olmayan gereksinimler

| Alan | Değer |
|---|---|
| Doküman kimliği | REQ-004 |
| Başlık | Fonksiyonel olmayan gereksinimler |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

## Amaç

Onaylı MVP’nin kalite, güvenlik ve işletim beklentilerini ölçülebilir hedeflerle tanımlamak.

## Kapsam

Performans, güvenlik, güvenilirlik, kullanılabilirlik, bakım, test, taşınabilirlik, gizlilik, izlenebilirlik, AI çıktı kalitesi ve maliyet kontrolü.

## Girdiler

REQ-003’teki 39 FR, SCP-007 başarı hedefleri ve riskleri, SCP-009, ADR-001–ADR-003 ve RES-014.

## Yöntem

Her hedef için gözlenen değer veya payda ile ileride uygulanacak yöntem ayrıldı. Zorunlu hedefler SCP-007 paydalarıyla yorumlanır.

## Bulgular veya teknik açıklama

| Kimlik | Boyut | Kaynak | Öncelik | Ölçülebilir hedef | Doğrulama yöntemi |
|---|---|---|---|---|---|
| NFR-001 | Performans | SCP-007, SCP-009, FR-036 | MVP zorunlu | Sabit v2/v3 ve manifest-only örnek gruplarında deterministik sonuç ve AI açıklaması için ayrı süre dağılımları ölçülebilmeli. Ölçüm birimi ms, p50/p95, örnek boyutu ve ortam kayıtlı olmalı. Gecikme ve girdi boyutu eşikleri açık. | Aynı fikstürleri sabit ortamda tekrarla. AI kapalı çekirdek süresini ve sağlayıcı çağrısı olan süreyi ayrı kaydet. |
| NFR-002 | Güvenlik | ADR-001, RSK-011, FR-007 | MVP zorunlu | Sınama kümesindeki tüm geçersiz girdiler gerekçeli hata ile ele alınmalı. Kullanıcı girdisinden başlatılan komut, paket kurulumu ve dosya içi URL takibi sayısı sıfır olmalı. | Geçersiz JSON, alan tipi ve sentetik komut/URL işaretleriyle süreç/ağ gözlemi yap. Boyut sınırı kararlaştırılınca sınır altı ve üstünü de dene. |
| NFR-003 | Güvenilirlik | RSK-004, FR-013, FR-033 | MVP zorunlu | Simüle registry veya AI kesintisi vakalarının tamamında mevcut statik envanter ve oluşturulmuş deterministik kararlar erişilebilir kalmalı. Eksik hizmet sonucu ayrı durum göstermeli. | Sabit analizi hizmetler çalışırken ve kesintide karşılaştır. Registry eksikliğinde kapsamı işaretle, AI kesintisinde önceden doğrulanmış kararların aynı kaldığını denetle. |
| NFR-004 | Güvenilirlik | SUC-003, RSK-007, FR-027 | MVP zorunlu | Tanımlı referans kümesinde beklenen DENY/REVIEW olan planlı denemeler arasında 0 yanlış ALLOW. Payda ve yanıt kapsamı birlikte raporlanmalı. | Dondurulmuş olumsuz ve belirsiz vakalarla yanlış ALLOW sayısını ve açık inceleme durumlarını doğrula. |
| NFR-005 | Kullanılabilirlik | REQ-001, FR-034, FR-035, FR-038 | MVP zorunlu | Tanımlı yükleme, hata, sonuç, rapor ve geçmiş ekranlarında eylem ve durum metinlerinin tamamı Türkçe olmalı. Teknik sonuç, kurum kararı ve AI açıklaması ayrı etiketlenmeli. | Sabit vaka listesini baştan sona gözden geçir. SPDX kimlikleri gibi standart terimleri koru ve her durumun Türkçe açıklamasını denetle. |
| NFR-006 | Bakım yapılabilirlik | ADR-002, ADR-003, FR-032 | MVP zorunlu | Sağlayıcı adaptörü değiştirme testinde kural, politika ve kaynak erişimi modüllerinde gereken değişiklik sayısı sıfır olmalı. | İkinci bir sahte adaptörü aynı sözleşmeye bağla. Bağımlılık yönünü ve çekirdek davranışın aynı kaldığını gözden geçir. |
| NFR-007 | Test edilebilirlik | SUC-001, FR-001, FR-039 | MVP zorunlu | Dondurulmuş zorunlu kabul vakalarının %100’ü geçmeli. Atlanan, engellenen ve çalıştırılmayan vakalar paydaya dahil. | Son kayıtlı koşunun vaka kimliği ve sonucu ile tanımlı zorunlu listeyi karşılaştır. |
| NFR-008 | Test edilebilirlik | SUC-002, FR-022, FR-026 | MVP zorunlu | Dondurulmuş zorunlu kural vakalarının %100’ünde beklenen teknik etiket, kurum etiketi ve gerekli kanıt birlikte doğrulanmalı. | Yön, bağlam, istisna ve eksik kanıt örnekleriyle sabit kural vakalarının sonuçlarını karşılaştır. |
| NFR-009 | Test edilebilirlik | SUC-007, ADR-002 | MVP zorunlu | Tanımlı çekirdekte çalıştırılabilir satırların en az %80’i zorunlu çekirdek testlerinde yürütülmeli. Çekirdek kapsamı ölçüm öncesi kaydedilmeli. | Ayrıştırma, SPDX, kural, politika ve açıklama doğrulaması için satır kapsamı raporunun paydasını denetle. Üretilen dosya ve dış bağımlılıkları hariç tut. |
| NFR-010 | Taşınabilirlik | ADR-002, RSK-012 | MVP zorunlu | Onaylanacak hedef temiz ortamda kilitli sürümlerle arka uç başlatma, ön yüz derleme ve örnek SQLite okuma/yazma kontrollerinin tümü başarılı olmalı. Yama sürümleri ve hedef ortam açık. | Temiz kurulum kaydında işletim sistemi, mimari, Python, Node ve SQLite sürümleriyle kontrol sonuçlarını kaydet. |
| NFR-011 | Veri gizliliği | RSK-010, ADR-003, FR-030 | MVP zorunlu | Sentetik gizli işaretlerin dış istek, log ve analiz geçmişine sızdığı vaka sayısı sıfır olmalı. Saklama süresi ve erişim kurallarının ayrıntıları açık. | İşaretli ham veriyle yakalanan sağlayıcı isteklerini, kalıcı logları ve geçmiş kayıtlarını denetle. |
| NFR-012 | İzlenebilirlik | Aday-09, Aday-11, FR-028, FR-039 | MVP zorunlu | Sınanan kayıtlarda teknik ve politika sonuçlarının tamamı analiz kimliği, sürümlü kural/politika ve dayanağa geri bağlanmalı. Eksik dayanak gerekçesi kayıtlı olmalı. | Bir politika sürümü değişiminden sonra eski raporu yeniden aç. Önceki kimlik, dayanak ve sonuçları doğrula. |
| NFR-013 | AI çıktı kalitesi | SUC-004, ADR-003, FR-031 | MVP zorunlu | Yayımlanan AI çıktılarının %100’ü kayıtlı şema denetiminden geçmeli. Geçersiz çıktının yayımlandığı test vakası sayısı sıfır olmalı. | Yayımlanan ve reddedilen kayıtları bağımsız biçim denetimiyle karşılaştır. Boş payda ölçülemedi olarak raporlanır. |
| NFR-014 | AI çıktı kalitesi | SUC-005, SUC-006, FR-031 | MVP zorunlu | Yayımlanan açıklamalarda iddia–atıf çiftleri için kaynak doğruluğu en az %95, denetlenebilir lisans iddiaları için kaynağa dayalılık en az %90 olmalı. İki payda ve açıklama kapsaması ayrı gösterilmeli. | Bağımsız referans incelemesiyle doğru madde/sürüm ve iddia desteğini iki ayrı sayımda raporla. Atıfsız iddiayı dayalılıkta say. |
| NFR-015 | Maliyet kontrolü | SCP-007, RSK-009, ADR-003 | MVP zorunlu | Deneme kimliği ve ücret bilgisi mevcutsa token/hesaplama kaydı tutulmalı. Onaylı tüketim sınırı aşıldığında veya yeni isteğin üst maliyeti kalan bütçeyi aşacağında yeni canlı çağrı başlatma sayısı sıfır olmalı. Tutar ve dönem açık. | Sahte sayaç, fiyat ve kota eşiğiyle normal, sınıra ulaşmış ve tüketimi bilinmeyen koşulları ayır. |

SUC-001–SUC-007’nin eşikleri korunur. Referans vakalar ve kapsam önceden dondurulur. Payda sıfırsa sonuç **ölçülemedi** olarak kaydedilir. Kesinti ve reddedilen açıklamalar ayrıca sayılır. Test sonuçları henüz yoktur.

### Açık ölçüm kararları

Gecikme hedefi, girdi boyutu sınırı, ölçüm donanımı ve tekrarı, istek zaman aşımı, tekrar ve token sınırları, bütçe tutarı/dönemi, saklama ve erişim ayrıntıları ve yama sürümleri doğrulama bekler. Önceki maliyet örnekleri temsili hesap olarak kalır.

## Çıktılar

15 NFR ve ilişkili ölçüm yöntemleri.

## İlgili gereksinimler ve kararlar

FR-001–FR-039, SUC-001–SUC-007, ADR-001–ADR-003. AI hizmet davranışı [REQ-005](ai-requirements.md), kullanıcı akışları [REQ-006](use-cases.md) ile ilişkilidir.

## Doğrulama kriterleri

Her NFR’de benzersiz kimlik, kaynak, öncelik, ölçüm hedefi ve yöntem bulunmalı. Açık eşikler sonuç gibi raporlanmamalı.

## Sınırlılıklar

Performans, test kapsamı, güvenlik ve gerçek gider ölçülmedi. Nihai kabul kriterleri sonraki gereksinim görevine aittir.

## Kaynakça

| Kimlik | Kaynak | Kapsam |
|---|---|---|
| REQ-003 | [Fonksiyonel gereksinimler](functional-requirements.md) | 39 FR |
| SCP-007 | [Proje başarı kriterleri](project-success-criteria.md) | SUC-001–SUC-007 |
| SCP-007 | [Risk kaydı](risk-register.md) | RSK kayıtları |
| SCP-009 | [Onaylı taban çizgisi](scope-and-technology-baseline.md) | Kapsam ve açık doğrulamalar |
| RES-014 | [AI değerlendirme planı](../01-domain-research/ai-evaluation-plan.md) | Referans veri ve ölçüm |
| ADR | [Mimari kararlar](../adr/README.md) | Karar durumları |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Yazar / görev |
|---|---|---|---|
| 0.1 | 2026-12-15 | İlk belge incelemeye sunuldu. | REQ-004 |
