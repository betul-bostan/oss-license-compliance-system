# ADR-003 — AI sağlayıcısı ve RAG yaklaşımı

| Alan | Değer |
|---|---|
| Doküman kimliği | ADR-003 |
| Başlık | ADR-003 — AI sağlayıcısı ve RAG yaklaşımı |
| Sürüm | 0.7 |
| Durum | Koşullu onaylandı |
| Oluşturulma tarihi | 2026-12-14 |
| Güncellenme tarihi | 2026-12-19 |

## Amaç

Kaynak destekli açıklama için sağlayıcı ve erişim yaklaşımını, karar bütünlüğünü koruyan sınırlarıyla kaydetmek.

## Kapsam

Model adayları, RAG ve açıklama kesintisi. SCP-009 kapsamı onaylandı. Bu karar koşullu onay kapsamındadır.

## Girdiler

SCP-005, RES-012–RES-014 ve CR-001.

## Yöntem

Yapılandırılmış çıktı, maliyet, veri aktarımı, model erişimi ve kaynak izlenebilirliği üzerinden seçenekler karşılaştırıldı.

## Bulgular veya teknik açıklama

### Bağlam ve seçenekler

Küçük bir resmî lisans metni kümesi ve doğrulanmış kural çıktıları var sayılır. LLM’nin işi Türkçe açıklama oluşturmaktır. Bulut API seçenekleri düşük yerel donanım gerektirir. Ollama yerel hizmetini kullanmak veri aktarımını azaltabilir ve doğrulanmış donanım kapasitesi gerektirir. Vektör erişimi açık uçlu sorgularda yararlı olabilir. Kuralın belirlediği kaynak kimlikleri için tam eşleştirme daha az işletim bileşeni gerektirir.

### Koşullu onaylanan karar

17 Aralık 2026’da kullanıcı ücretli OpenAI yerine ücretsiz Gemini kullanımını tercih etti. INT-004 ile birincil aday `gemini-3.5-flash-lite` oldu. Önceki `gpt-6-luna` adaptörü korunur, otomatik geçiş yapılmaz. Bu karar SCP-005 sırasını günceller. [Google model kartı](https://ai.google.dev/gemini-api/docs/models/gemini-3.5-flash-lite) ücretsiz standart metin katmanı ve [yapılandırılmış çıktı](https://ai.google.dev/gemini-api/docs/structured-output) desteğini gösteriyor. [Proje limitleri](https://ai.google.dev/gemini-api/docs/rate-limits) kullanıcı hesabında doğrulanmalıdır. API anahtarının yerel terminalde tanımlanması erişim kanıtı sayılmaz. Yalnız ücretsiz katmanı ve kotası teyit edilmiş projede tek küçük doğrulama denemesi öngörülür. INT-006 sırasında kullanıcı kendi terminalinde bir başarılı çağrı yaptı. [İnceleme kanıtları](../06-testing/README.md#aşama-08-grup-3) Türkçe yapılandırılmış yanıtın ve dört atfın raporda görüntülendiğini gösterir. Bu örnekte erişim ve model doğrulandı. Tek etkin sağlayıcı, ücretsiz proje teyidi, sıfır bütçe ve veritabanı başına 24 saatte bir gönderim korunur.

 Yerel `qwen3:4b` Ollama seçeneği donanım ve performans doğrulamasına bağlıdır. MVP’de SQLite üzerinden **SPDX kimliği + lisans sürümü + madde kimliği** ile sürümlü kaynak pasajı getirilir. Embedding, FAISS ve ChromaDB ilk dağıtımda kullanılmaz.

### Sonuçlar

AI modeline yalnız onaylı, asgari teknik özet ve resmî pasajlar iletilir. Kural motoru ve kurum politikası sonuçlarına yazma yolu kapalıdır. Şema, kaynak kökeni ve destek kontrolünden geçmeyen açıklama yayımlanmaz. Kesintide deterministik gerekçe ve analiz sonucu kullanılabilir kalır. Başka sağlayıcıya otomatik aktarım yapılmaz. Doğrulanmış kalite, gizlilik veya kullanım kapsamı tam eşleşmeyi yetersiz kılarsa karar yeniden değerlendirilecektir.

15 Aralık 2026 tarihli kullanıcı onayı **API erişimi, maliyet ve model doğrulamasına** bağlıdır. Onay koşullu kalır. Tek örnek, sonraki isteğin ücretsiz olacağını veya AC-031 hedeflerinin sağlandığını göstermez. Kota ve katman her etkinleştirme öncesi denetlenir. Bağımsız kalite ölçümü bekleniyor. Kesinti veya koşul eksikliğinde deterministik rapor kullanılır. [SCP-009 kapsam onayı](../03-requirements/scope-and-technology-baseline.md).

Canlı AI entegrasyonu zorunlu akademik teslim hedefidir. Koşullu onay, hangi sağlayıcının hangi koşulda etkinleştirileceğini belirler. Deterministik geri dönüş, çalışma sırasında sonucu korur. Teslim hedefi için koşulları sağlanmış sağlayıcıyla canlı açıklama kanıtı gerekir. [REQ-005 AI gereksinimleri](../03-requirements/ai-requirements.md).

## Çıktılar

SCP-005 ile izlenebilir model sırası ve kaynak erişimi kararı.

## İlgili gereksinimler ve kararlar

ADR-002, CR-001, RSK-004–RSK-006 ve Aday-04, Aday-08, Aday-09, Aday-11.

## Doğrulama kriterleri

Model rolleri, maliyet varsayımları ve kesinti davranışı INT-004 değişikliği ve SCP-005 kaynak erişimiyle uyumlu olmalı. Teknik karar, geçersiz çıktı veya API kesintisi vakasında değişmemeli.

## Sınırlılıklar

Kullanıcının [tek küçük canlı çağrısında](../06-testing/README.md#aşama-08-grup-3) Gemini 3.5 Flash-Lite modeline erişim doğrulandı. Sürekli erişim, kapsamlı Türkçe kalite ve atıf doğruluğu, performans, gerçek maliyet ve yerel model kapasitesi doğrulanmadı. Entegrasyon kabulü bu koşulları kapatmaz.

19 Aralık [kapanış incelemesinde](../06-testing/final-test-evaluation.md) koşullu karar korundu. İki yerel ret, bir zaman aşımı ve bir HTTP hatası sonrasında pilotta yayın oluşmadı. Önceki tekil bağlantı kanıtı kalıcı erişimi veya bağımsız kaliteyi doğrulamaz. Yeni model, tarife veya protokol seçilmedi.

## Kaynakça

| Kimlik | Kaynak | Sürüm veya kapsam | Kontrol tarihi |
|---|---|---|---|
| SCP-005 | [AI ve RAG seçimi, resmî kaynaklar](../03-requirements/ai-technology-selection.md#kaynakça) | 0.1 | 2026-12-14 |
| RES-014 | [Değerlendirme planı](../01-domain-research/ai-evaluation-plan.md) | Ölçülecek göstergeler | 2026-12-14 |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Yazar / görev |
|---|---|---|---|
| 0.1 | 2026-12-14 | İlk belge incelemeye hazırlandı. | SCP-005 |
| 0.2 | 2026-12-15 | Koşullu kullanıcı onayı ve açık doğrulamalar kaydedildi. | SCP-009 |
| 0.3 | 2026-12-15 | Zorunlu canlı teslim hedefi ve koşullu sağlayıcı seçimi ayrı ifade edildi. | REQ-005 |
| 0.4 | 2026-12-17 | Ücretsiz Gemini adayına geçiş ve canlı doğrulama koşulları kaydedildi. | INT-004 |
| 0.5 | 2026-12-17 | Gerçek kullanıcı çağrısıyla bağlantı koşulu yeniden değerlendirildi. | INT-009 |
| 0.6 | 2026-12-17 | Sınırlılıklar INT-006 erişim kanıtıyla tutarlı hale getirildi. | TST-001 |
| 0.7 | 2026-12-19 | Koşullu durum pilot sınırlılıklarıyla değerlendirildi. | TST-012 |
