# Proje risk kaydı

| Alan | Değer |
|---|---|
| Doküman kimliği | SCP-007 |
| Başlık | Proje risk kaydı |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

## Amaç

MVP’nin teslimini, karar doğruluğunu ve işletimini etkileyebilecek riskleri izlemek.

## Kapsam

Mevcut RSK-001–RSK-006 kimlikleri korunur. Zaman, yanlış güvenli karar, API maliyeti, veri gizliliği, girdi güvenliği, sürüm uyumu ve öğrenme yükü için ayrı izleme kayıtları eklenir.

## Girdiler

Proje tanımlama belgesi, SCP-002, SCP-004–SCP-006, CR-001 ve RES-014.

## Yöntem

Olasılık ve etki düşük, orta ve yüksek olarak nitel değerlendirilir. Olasılık mevcut plan ve bağımlılıklara, etki teknik karar, veri veya teslim üzerindeki sonuca göre tahmin edilir. Kalan risk, önlem doğrulanırsa beklenen olasılık ve etkidir. Roller, görev ataması onaylanana kadar sorumluluk önerisidir.

## Bulgular veya teknik açıklama

| Kimlik | Risk ve gözlenecek işaret | Olasılık | Etki | Önlem ve gelecekteki doğrulama | Sorumluluk | Kalan risk (olasılık / etki) |
|---|---|---|---|---|---|---|
| RSK-001 | Yanlış lisans normalizasyonu veya eksik/çelişkili sürüm kanıtı | Yüksek | Yüksek | Ham ifade, sürüm ve kaynak saklanır. Geçersiz ve çok anlamlı ifadeler incelemeye gider. Sürümlü referans vakalarla sınanır. | Lisans veri ve kural sorumlusu | Orta / yüksek |
| RSK-002 | Kullanıcının teknik sonucu hukuki karar veya uygunluk garantisi olarak yorumlaması | Orta | Yüksek | Bağlam, teknik bulgu ve kurum kararı ayrı sunulur. Yükümlülük ve yerine getirildiğine dair kanıt ayrı tutulur. Kullanıcı senaryosuyla sınanır. | Ürün/dokümantasyon sorumlusu | Düşük / yüksek |
| RSK-003 | MVP kapsamının takvimi aşacak biçimde genişlemesi | Yüksek | Yüksek | npm ve sınırlı kural kümesine odaklanılır. SBOM ve CI/CD gibi işler sonraki önceliklerde tutulur. Değişiklikler onaya bağlanır. | Proje sorumlusu | Orta / yüksek |
| RSK-004 | Registry veya AI API erişimi yok, kota dolu ya da hizmet zaman aşımında | Orta | Yüksek | Çekirdek rapor ve doğrulanmış karar korunur. Kesinti simülasyonunda kısmi rapor ve durum mesajı kontrol edilir. | Entegrasyon sorumlusu | Orta / orta |
| RSK-005 | Veri aktarım ve bütçe kontrollerinin entegrasyonda atlanması | Orta | Yüksek | Onaylı asgari istek, sağlayıcı ayarı ve istek sınırının birlikte geçerli olduğu doğrulanır. Ayrı kabul dayanakları RSK-009 ve RSK-010’da izlenir. | AI entegrasyon sorumlusu | Düşük / yüksek |
| RSK-006 | AI halüsinasyonu, yanlış sürüm veya maddeyle açıklama | Yüksek | Yüksek | Sürümlü pasajlar, şema ve atıf kimliği kontrolü, iddia desteği incelemesi. Kanıt eksikse açıklama yayımlanmaz. | AI ve test sorumlusu | Orta / yüksek |
| RSK-007 | Eksik veya olumsuz bağlama rağmen `ALLOW` ya da eşdeğer güvenli karar üretilmesi | Orta | Yüksek | Beklenen `DENY`/`REVIEW` vakaları bağımsız etiketlenir. AI karar alanlarına yazamaz. Yanlış güvenli karar ve yanıt kapsamı birlikte ölçülür. | Kural ve test sorumlusu | Düşük / yüksek |
| RSK-008 | Kurulum, kural geliştirme veya doğrulama zamanının yetersiz kalması | Orta | Yüksek | Önce uçtan uca küçük senaryo hedeflenir. Kilometre taşları ve gerçek iş yükü gözden geçirilir. Test ve sunum provası için süre ayrılır. | Proje sorumlusu | Orta / yüksek |
| RSK-009 | Token ve tekrar sayısı artışıyla API maliyetinin öngörüyü aşması | Orta | Orta | Faturalanan token ve denemeler kaydedilir. Maliyet tahmini ve üst sınır kullanım örneğiyle onaylanır. Limitte açıklama askıya alınır. | Proje ve AI entegrasyon sorumlusu | Düşük / orta |
| RSK-010 | Özel paket adı, iç adres veya gizli bilginin dış istek, log veya geçmişe taşınması | Orta | Yüksek | Ham dosya dış AI isteğine girmez. Alan kısıtlama, erişim ve saklama kuralları sentetik işaretlerle sınanır. Başka sağlayıcıya aktarım ayrı onaya bağlıdır. | Veri ve entegrasyon sorumlusu | Düşük / yüksek |
| RSK-011 | Zararlı, hatalı veya aşırı büyük JSON ya da belge içeriğinin işlemi bozması | Orta | Yüksek | Boyut ve şema doğrulanır. Kullanıcı dosyasından komut çalıştırılmaz, URL takip edilmez. Kaynak metni veri olarak sınırlandırılır. Sentetik geçersiz girdi ve sınır vakaları kullanılır. | Uygulama ve test sorumlusu | Düşük / yüksek |
| RSK-012 | Python, Node.js, bağımlılık veya lockfile sürüm uyumsuzluğu | Orta | Yüksek | Temiz ortamda sürümler kaydedilip kilitlenir. Backend başlatma, frontend derleme ve npm v2/v3 örnekleri çalışma zamanı kanıtıyla doğrulanır. | Ortam ve test sorumlusu | Düşük / yüksek |
| RSK-013 | Öğrenme yükü nedeniyle teknoloji seçimlerinin veya çalışma mantığının açıklanamaması | Orta | Orta | Kartları örnek girdi/çıktıyla çalış, kullanılan sürümleri kartlarla eşleştir ve 10–15 dakikalık sunum provası yap. | Öğrenci/proje sorumlusu | Düşük / orta |

Yüksek etkili kalan riskler, ilgili kabul kanıtı ve açık sorumluyla taban çizgisine taşınır. Önlem başarısızsa veya açık varsayım değişirse olasılık ve etki tekrar değerlendirilir.

## Çıktılar

13 risk, önlem, önerilen sorumluluk ve kalan risk kaydı.

## İlgili gereksinimler ve kararlar

Aday-01, Aday-04, Aday-05, Aday-08, Aday-09 ve Aday-11. [Başarı kriterleri](project-success-criteria.md) ve [kapsam taban çizgisi](scope-and-technology-baseline.md).

## Doğrulama kriterleri

Kimlikler benzersiz ve eski kayıtlarla tutarlı olmalı. Her riskin bir gözlem işareti, önlem, sorumluluk ve kalan riski bulunmalı. Risk önlemleri test sonucu veya fiilî risk düşüşü olarak raporlanmamalı.

## Sınırlılıklar

Olasılıklar ve etkiler öngörüdür. Kesin süre/bütçe, çalışma zamanı ve risk önlemlerinin etkinliği henüz doğrulanmadı.

## Kaynakça

| Kayıt | Kaynak | Kapsam |
|---|---|---|
| SCP-002 | [Yapılabilirlik](feasibility-study.md) | RSK-001–RSK-006 |
| SCP-004 | [Yazılım seçimi](software-technology-selection.md) | Sürüm ve ortam |
| SCP-005 | [AI ve RAG seçimi](ai-technology-selection.md) | API, maliyet ve gizlilik |
| SCP-006 | [MVP kapsamı](mvp-scope-definition.md) | Girdi ve çıktı sınırları |
| RES-014 | [Değerlendirme planı](../01-domain-research/ai-evaluation-plan.md) | Referans ve hata senaryoları |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Yazar / görev |
|---|---|---|---|
| 0.1 | 2026-12-15 | İlk belge incelemeye sunuldu. | SCP-007 |
