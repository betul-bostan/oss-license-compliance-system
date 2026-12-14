# AI Model ve Araç Karşılaştırması

| Alan | Değer |
|---|---|
| Doküman kimliği | RES-013 |
| Başlık | AI Model ve Araç Karşılaştırması |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-14 |
| Güncellenme tarihi | 2026-12-14 |

## Amaç ve kapsam

Bulut API ve yerel çıkarım adaylarını, belge erişiminde kullanılabilecek araç ve yöntemlerle birlikte karşılaştırmak. Nihai teknoloji seçimi SCP-005’e aittir.

## Girdiler ve yöntem

[RES-011 model kavramları](llm-and-transformer.md), [RES-012 erişim yolları](rag-and-embeddings.md), [CR-001](../00-project-management/change-requests/CR-001-ai-integration.md) ve resmî model, fiyat, lisans ve hizmet belgeleri. Model kimlikleri ve tarifeler 14 Aralık 2026 tarihli belge gözlemleridir. Model etiketleri değişebileceğinden karar aşamasında kimlik, sürüm ve tarife yeniden doğrulanacaktır.

## Bulgular ve teknik açıklama

| Seçenek | İncelenen aday | Entegrasyon ve kontrol noktası |
|---|---|---|
| OpenAI API | `gpt-6-luna`, `gpt-6.2-sol` | Hesap, erişim katmanı ve API kimliği gerekir. Model belgelerinde Structured Outputs desteklenir. Yerel model donanımı gerekmez. İstek sınırı, zaman aşımı, ret ve hata çıktıları işlenmelidir (SRC-087, SRC-092, SRC-093, SRC-095). |
| Gemini API | `gemini-3.5-flash-lite` | Resmî model sayfasında kararlı kimlik ve yapılandırılmış çıktı desteği vardır. Ücretsiz erişim, kota, bölge ve veri işleme koşullarına bağlıdır. Ücretli karşılaştırma Standart tarifeyi kullanır (SRC-088, SRC-094, SRC-096, SRC-103). |
| Ollama, yerel | `qwen3:4b` | Yerel çalışma zamanı, model indirme, CPU/GPU uyumu, bellek ve disk planı gerekir. Etiket 4,02 milyar parametre, Q4_K_M ve 2,5 GB paket olarak gösterilir. Dosya boyutu çalışma belleği ölçümü değildir. Yerel API şema çıktısını destekler. Model kartı ve etiket Apache-2.0, çalışma zamanı MIT gösterir (SRC-089, SRC-097–SRC-099, SRC-104). |

Uygulamanın OpenAI API kullanımı ayrı API organizasyonu ve faturalandırma kapsamındadır. ChatGPT planı içindeki kullanım ve Codex kotası uygulamanın API bütçesine aktarılmış varsayılmaz. Codex API anahtarıyla çalıştırılırsa ilgili oturum da API fiyatlandırmasına tabidir (SRC-100, SRC-101).

Bulut adayları hizmet koşullarıyla kullanılır. İncelenen model sayfalarında bu ağırlıklar için indirilebilir bir açık model lisansı belirtilmiyor. Sağlayıcı koşulları, SDK lisansı ile ayrı ele alınır (SRC-092–SRC-094, SRC-103, SRC-108). OpenAI API belgeleri, kullanıcı açıkça katılmadıkça API verisinin eğitimde kullanılmadığını, ancak kayıt ve uygulama durumunun özelliklere göre saklanabileceğini belirtir. Gemini için ücretli ve ücretsiz hizmet veri hükümleri ile bölgesel istisnalar ayrıdır. Ollama’nın yerel modu içerik aktarımını azaltabilir. Projede yerel istemci, kayıtlar ve bulut özelliklerinin durumu ayrıca kontrol edilir (SRC-089, SRC-102, SRC-103).

### Karşılaştırılabilir maliyet örneği

Standart ücretli mod, önbelleksiz metin girdisi ve ücretlendirilen çıktı varsayımı kullanıldı. Bir milyon girdi ve 250 bin çıktı tokenı için **maliyet = girdi tarifesi × 1 + çıktı tarifesi × 0,25**. Tarifeler **USD / 1 milyon token**. Örnek hesap gerçek fatura veya ölçüm içermez.

| Aday | Girdi | Çıktı | Temsili toplam |
|---|---:|---:|---:|
| gpt-6-luna | 0,10 | 0,50 | 0,225 USD |
| gpt-6.2-sol | 2,00 | 10,00 | 4,50 USD |
| gemini-3.5-flash-lite | 0,30 | 2,50 | 0,925 USD |
| Ollama yerel qwen3:4b | Sağlayıcı API token tarifesi uygulanmaz | Sağlayıcı API token tarifesi uygulanmaz | Donanım, elektrik, depolama ve bakım ölçülecek. |

Ek çağrı, embedding, önbellek, araç, depolama ve vergiler hariçtir. Üreticilerin faturalandırılan çıktı tokenı tanımları dikkate alınır (SRC-087, SRC-088). Maliyet örneğinde eşit token sayısı varsayılır. Aynı Türkçe metnin araçlar arasında farklı sayıda tokena bölünebilmesi ayrı bir değerlendirme konusudur.

### Erişim araçlarının rolleri ve değerlendirme

Sentence Transformers, sorgu ve belge için embedding üreten veya yeniden sıralama yapan kütüphanedir. FAISS yoğun vektör arama ve indeks kütüphanesidir. Chroma belge, vektör ve metadata kaydıyla sorgu ve filtrelemeyi bir araya getirir. BM25 bir sözcüksel sıralama tekniğidir. Basit metadata eşlemesi lisans/sürüm/madde anahtarının tam uyuşmasını kullanır. Bunlar tek başına aynı görevi yapan alternatifler değildir. Aday bileşimler [matriste](ai-technology-comparison-matrix.md) incelenir (SRC-085, SRC-086, SRC-090, SRC-091, SRC-105–SRC-107).

Türkçe desteği, belge ve örneklerin aynı Türkçe lisans sorgusu kümesinde sınanmasıyla karşılaştırılacak. Qwen ekibi Türkçeyi Qwen3 dil kapsamında listeliyor. Bu kapsam kuantize 4B etiketinin projedeki doğruluğunu kanıtlamaz. Bulut adayları için bu görevde Türkçe lisans metni başarımı ölçülmedi. Gelecekteki kontrol seti, sürüm ve istisna doğruluğu, Türkçe yanıt anlaşılabilirliği, şemaya uyum, yanlış atıf, çekimser kalma, gecikme ve maliyet kaydını içerebilir (SRC-094, SRC-099, SRC-109).

## Çıktılar ve ilgili gereksinimler ve kararlar

| Bulgu | Projeye etkisi | Dayanak | Mevcut aday |
|---|---|---|---|
| FND-068 | Şemaya uyan çıktı, atfın doğruluğunu kanıtlamaz. Yapı ve lisans dayanağı ayrı kontrol edilir. | SRC-095–SRC-097, CR-001 | Aday-04, Aday-08, Aday-11 |
| FND-069 | Model veya hizmet lisansı, çalışma zamanı lisansı ve erişim kütüphanesi lisansı ayrı izlenir. | SRC-098–SRC-099, SRC-103–SRC-106, SRC-108 | Aday-01, Aday-09, Aday-11 |
| FND-070 | Arama motoru, embedding modeli ve belge envanteri farklı sorumluluklar taşır. Basit metadata erişimi karşılaştırma temeli olarak ölçülebilir. | SRC-085, SRC-090–SRC-091, SRC-107 | Aday-07, Aday-09, Aday-11 |

## Doğrulama kriterleri

Model adları, ücretli standart tarife, para birimi, hesaplama varsayımları ve veri koşulları resmî kaynakla izlenebilir olmalıdır. Ölçülen durum varsa belge iddiasından ayrı kayıt gerekir.

## Sınırlılıklar

Bu çalışma belge karşılaştırmasıdır. API çağrısı, model indirme, yerel hız veya Türkçe kalite ölçümü yapılmadı. Yazılım ve indeks sürümleri SCP-005’te adaylarla birlikte değerlendirilecektir.

## Kaynakça

14 Aralık 2026 tarihinde erişim kontrolü yapıldı. Gemini fiyat, çıktı ve koşul adresleri Google AI Studio belgelerine yönlendi. Codex fiyat adresi ChatGPT Learn sayfasına yönlendi. Denenen Google dil listesi yolu (`/docs/supported-languages`) açılamadı. Türkçe lisans başarımı doğrulanmış olarak kaydedilmedi.

SRC-085 ve SRC-086 için [RES-012 kaynakçasına](rag-and-embeddings.md#kaynakça) bakın.

- SRC-087 [OpenAI API fiyatları](https://developers.openai.com/api/docs/pricing).
- SRC-088 [Gemini API fiyatları](https://ai.google.dev/gemini-api/docs/pricing).
- SRC-089 [Ollama belgeleri ve yerel SSS](https://docs.ollama.com/faq).
- SRC-090 [Meta — FAISS](https://github.com/facebookresearch/faiss).
- SRC-091 [Chroma belgeleri](https://docs.trychroma.com/).
- SRC-092 [OpenAI — GPT-6.2 Sol](https://developers.openai.com/api/docs/models/gpt-6.2-sol).
- SRC-093 [OpenAI — GPT-6 Luna](https://developers.openai.com/api/docs/models/gpt-6-luna).
- SRC-094 [Google — Gemini 3.5 Flash-Lite](https://aistudio.google.com/docs/models/gemini-3.5-flash-lite).
- SRC-095 [OpenAI — Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs).
- SRC-096 [Google — Structured output](https://ai.google.dev/gemini-api/docs/structured-output).
- SRC-097 [Ollama — Structured Outputs](https://docs.ollama.com/capabilities/structured-outputs).
- SRC-098 [Ollama — qwen3:4b etiketi](https://ollama.com/library/qwen3:4b).
- SRC-099 [Qwen ekibi — Qwen3-4B model kartı](https://huggingface.co/Qwen/Qwen3-4B).
- SRC-100 [OpenAI — ChatGPT ve API faturalandırması](https://help.openai.com/en/articles/9039756-managing-billing-for-chatgpt-and-the-api-platform).
- SRC-101 [OpenAI — Codex kullanım ve API anahtarı ayrımı](https://developers.openai.com/codex/pricing).
- SRC-102 [OpenAI API veri kontrolleri](https://developers.openai.com/api/docs/guides/your-data).
- SRC-103 [Gemini API ek hizmet koşulları](https://ai.google.dev/gemini-api/terms).
- SRC-104 [Ollama çalışma zamanı lisansı](https://github.com/ollama/ollama/blob/main/LICENSE).
- SRC-105 [Sentence Transformers kaynak deposu](https://github.com/huggingface/sentence-transformers).
- SRC-106 [Chroma kaynak deposu ve lisansı](https://github.com/chroma-core/chroma).
- SRC-107 [Chroma metadata filtreleme](https://docs.trychroma.com/docs/querying-collections/metadata-filtering).
- SRC-108 [OpenAI Services Agreement](https://openai.com/policies/services-agreement/).
- SRC-109 [Qwen ekibi — Qwen3 dil kapsamı](https://qwenlm.github.io/blog/qwen3/).

## Değişiklik geçmişi

| Sürüm | Tarih | Açıklama | Görev |
|---|---|---|---|
| 0.1 | 2026-12-14 | İlk araştırma çıktısı incelemeye sunuldu. | RES-013 |
