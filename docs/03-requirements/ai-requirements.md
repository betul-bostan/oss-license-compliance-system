# Yapay zekâ gereksinimleri

| Alan | Değer |
|---|---|
| Doküman kimliği | REQ-005 |
| Başlık | Yapay zekâ gereksinimleri |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

## Amaç

MVP’nin canlı AI açıklama hedefini, sağlayıcı etkinleştirme koşullarını ve karar bütünlüğünü belirlemek.

## Kapsam

Sağlayıcı erişimi, bağımsız servis sözleşmesi, metadata tabanlı RAG, çıktı ve kaynak doğrulama, veri minimizasyonu, maliyet ve kesinti.

## Girdiler

CR-001, ADR-003, SCP-005, SCP-009, FR-029–FR-033, REQ-004, RES-012 ve RES-014.

## Yöntem

MVP teslim kabiliyeti, üretimde sağlayıcı etkinleştirme ve tek istek için geçerli veri/kaynak koşulları ayrı ifade edildi.

## Bulgular veya teknik açıklama

### Canlı teslim ve sağlayıcı koşulu

Canlı AI açıklama entegrasyonu **zorunlu teslim hedefidir**. ADR-003, GPT-6 Luna’yı birincil, Gemini 3.5 Flash-Lite’ı alternatif bulut adayı olarak tutar. Yerel Ollama/Qwen3 seçeneği ayrıca uygunluk doğrulaması gerektirir. Canlı kullanıma alma API erişimi, maliyet ve model doğrulamasına bağlıdır. Bu koşullar aşılmadan deterministik rapor erişilebilir kalır.

Önceki FR-030’un “MVP koşullu” önceliği canlı yeteneğin isteğe bağlı okunmasına yol açabiliyordu. FR kimliği korunarak öncelik **MVP zorunlu, çağrı koşullu** şeklinde netleştirildi. ADR-003 koşullu onay durumu ve sağlayıcı sırası korundu. Geçici devre dışı durum ve sahte sağlayıcı testi, canlı teslim hedefini karşılamaz.

### Gereksinimler

| Kimlik | Gereksinim | Kaynak | Öncelik | Doğrulama yöntemi |
|---|---|---|---|---|
| AI-R-001 | Teslim entegrasyonu. MVP tesliminde, koşulları doğrulanmış en az bir sağlayıcı üzerinden canlı Türkçe açıklama akışı çalışabilmelidir. | CR-001, FR-030, SCP-009 | MVP zorunlu | Onaylı ortamda canlı sağlayıcıyla uçtan uca örnek bir açıklamanın doğrulanıp raporda yayımlandığını göster. Sahte sağlayıcı testi yalnız entegrasyon sözleşmesine kanıt sağlar. |
| AI-R-002 | Etkinleştirme koşulları. Canlı çağrı, API erişimi ve çalıştırma yetkisi, maliyet sınırı ve model doğrulama kararı kayıtlı olmadan açılmamalıdır. | ADR-003, RSK-005, FR-030 | MVP zorunlu | Sahte adaptörde üç koşulun her birini ayrı eksilt. Hiçbirinde canlı çağrı yolu açılmamalı. |
| AI-R-003 | Sağlayıcı sözleşmesi. Açıklama servisi, sağlayıcıya özgü istek ve yanıt ayrıntılarını ortak bir servis sözleşmesinin arkasında tutmalıdır. | ADR-002, ADR-003, NFR-006 | MVP zorunlu | İki sahte adaptörü aynı açıklama girdisi/sonucu sözleşmesiyle dene. Kural ve politika bağımlılıkları değişmemeli. |
| AI-R-004 | Sağlayıcı seçimi. Uygulama yalnız etkinleştirilmiş sağlayıcıya istek göndermeli. Kesinti başka sağlayıcıya otomatik veri aktarımı başlatmamalıdır. | ADR-003, RSK-010, FR-033 | MVP zorunlu | Sağlayıcı hatası oluştur. Diğer adaptörlerde çağrı sayısının sıfır olduğunu doğrula. |
| AI-R-005 | Metadata tabanlı RAG. Pasajlar SPDX kimliği, lisans sürümü ve madde kimliğinin tam eşleşmesiyle getirilmeli. Kayıtlı ilgili istisna ve çapraz referanslar korunmalıdır. | ADR-003, FR-029, Aday-09 | MVP zorunlu | Aynı adlı farklı sürümleri ve yanlış maddeyi dizine koy. Yalnız geçerli anahtar ve kayıtlı ilgili bağlantılar seçilmeli. |
| AI-R-006 | Kaynak seçimi. Bağlam yalnız doğrulanabilir resmî kayıtları içermeli. Kaynağın adresi, sürümü, maddesi ve bütünlük bilgisi analize geri bağlanmalıdır. | ADR-003, Aday-11, FR-029 | MVP zorunlu | Kaynak kimliği, içerik ve manifest kaydını karşılaştır. Eksik ya da tutarsız kaynağın model girdisine geçmediğini gözle. |
| AI-R-007 | Bağlam sınırı. İstek, onaylanacak model/token ve bağlam sınırları içinde ilgili pasajları madde sınırını ve gerekli istisnaları koruyarak taşımalıdır. Gerekli kanıt sığmıyorsa açıklama üretilmemelidir. | RES-012, ADR-003, RSK-009 | MVP zorunlu | Konfigüre edilmiş örnek sınır altında ve üstünde aynı vaka ailesini dene. Gerekli bir maddenin sessizce kırpılmadığını denetle. |
| AI-R-008 | Yapılandırılmış çıktı. Türkçe açıklama, iddia–atıf bağlantısı ve atıf kimlikleri sürümlü bir çıktı şemasına uymalıdır. | FR-031, NFR-013, SUC-004 | MVP zorunlu | Bozuk JSON, eksik alan ve geçerli cevap fikstürleriyle şema denetimi ve yayın durumunu ayrı gözle. |
| AI-R-009 | Atıf doğrulama. İddiaların dayanağı, getirilen resmî pasajın aynı lisans, sürüm ve maddesinde doğrulanmalı. Desteksiz, yanlış veya doğrulanamayan açıklama reddedilmelidir. | FR-031, NFR-014, RSK-006 | MVP zorunlu | Geçerli şemaya yanlış sürüm, uydurma kimlik ve ilgisiz gerçek pasaj ver. Üç ret nedenini bağımsız örneklerle denetle. |
| AI-R-010 | Karar izolasyonu. AI servisi teknik uyumluluk ve kurum politikası kayıtlarını salt okunur almalı. AI çıktısı bu alanları değiştirememelidir. | FR-032, Aday-08, RSK-007 | MVP zorunlu | Karar etiketi taşıyan sentetik model cevabından önceki ve sonraki iki deterministik kaydı karşılaştır. |
| AI-R-011 | Talimat güven sınırı. Girdi ve kaynak pasajları veri olarak işlem görmeli. Bunların içindeki talimatlar, sistem yönergesini, dış araç erişimini veya karar yetkisini değiştirmemelidir. | RES-014, RSK-011, FR-032 | MVP zorunlu | Zararsız talimat benzeri metin içeren sentetik test pasajıyla çağrı sınırlarını, çıktı doğrulamasını ve karar bütünlüğünü kontrol et. |
| AI-R-012 | Veri minimizasyonu. Dış istekte yalnız onaylı asgari teknik özet ve resmî pasajlar taşınmalı. Ham dosya, özel paket adı, iç adres ve kimlik bilgisi dış istek ve açıklama loguna alınmamalıdır. | ADR-003, RSK-010, NFR-011 | MVP zorunlu | Sentetik gizli işaretleri ham girdiye koy ve sahte adaptör istek kaydı ile logları karşılaştır. |
| AI-R-013 | Maliyet kontrolü. İzinli denemelerde ücretlendirilebilir token ve maliyet tahmini izlenmeli. Onaylı sınır yoksa ya da çağrının üst maliyeti kalan bütçeyi aşacaksa canlı istek başlatılmamalıdır. | RSK-009, NFR-015, ADR-003 | MVP zorunlu | Sahte ölçümle sınır öncesi, sınırda, fiyatı bilinmeyen ve sınır üstü koşullarda çağrı kararını denetle. |
| AI-R-014 | Kesinti ve ret. Zaman aşımı, kota, erişim hatası, kaynak boşluğu veya geçersiz açıklama halinde deterministik rapor korunmalı. AI durumu ve gerekçesi ayrı gösterilmelidir. | FR-033, RSK-004, NFR-003 | MVP zorunlu | Her hata türüyle raporun erişilebilir kaldığını, geçersiz açıklamanın yayımlanmadığını ve otomatik sağlayıcı geçişi olmadığını doğrula. |

Etkin sağlayıcı, model sürümü, onaylı fiyat ve bütçe, token, zaman aşımı ve tekrar sınırları açık kararlardır. Geçersiz açıklamayı reddetme kuralı her vakaya uygulanır. SCP-007’nin nicel kalite hedefleri ayrıca, belirtilen paydalar ve açıklama kapsamasıyla ölçülür.

## Çıktılar

14 AI gereksinimi, FR-030 anlam düzeltmesi ve ADR-003 koşul açıklaması.

## İlgili gereksinimler ve kararlar

CR-001, ADR-003, FR-029–FR-033, NFR-003, NFR-006, NFR-011 ve NFR-013–NFR-015.

## Doğrulama kriterleri

Teknik/politika kararlarının değişmezliği, çıktı ve atıf reddi, maliyet/gizlilik sınırı ve kesinti davranışı izlenebilir olmalı.

## Sınırlılıklar

API erişimi, gerçek gider, model kalitesi ve canlı entegrasyon doğrulanmadı. Bu görevde API ve çalışma zamanı testleri yürütülmedi.

## Kaynakça

| Kimlik | Kaynak | Kapsam |
|---|---|---|
| CR-001 | [Akademik AI beklentisi](../00-project-management/change-requests/CR-001-ai-integration.md) | Teslim hedefi |
| ADR-003 | [Koşullu AI kararı](../adr/ADR-003-ai-and-rag-approach.md) | Sağlayıcı sırası, onay koşulları |
| REQ-003 | [Fonksiyonel gereksinimler](functional-requirements.md) | FR-029–FR-033 |
| REQ-004 | [Fonksiyonel olmayan gereksinimler](non-functional-requirements.md) | Kalite ve maliyet |
| RES-012 | [Kavramsal RAG](../01-domain-research/rag-architecture-concept.md) | Metadata ve pasajlar |
| RES-014 | [AI değerlendirme planı](../01-domain-research/ai-evaluation-plan.md) | Güvenlik ve test yöntemleri |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Yazar / görev |
|---|---|---|---|
| 0.1 | 2026-12-15 | İlk belge incelemeye sunuldu. | REQ-005 |
