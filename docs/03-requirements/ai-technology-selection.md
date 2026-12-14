# AI ve RAG teknolojisi seçimi

| Alan | Değer |
|---|---|
| Doküman kimliği | SCP-005 |
| Başlık | AI ve RAG teknolojisi seçimi |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-14 |
| Güncellenme tarihi | 2026-12-14 |

## Amaç

Teknik lisans bulgularını Türkçe ve kaynaklı açıklayacak, kural motorundan ayrılmış AI yaklaşımını ve işletim sınırlarını belirlemek.

## Kapsam

RES-013 model adayları, tarifeleri, erişim ve gizlilik koşulları ile RES-012 belge erişim yöntemleri. Model seçimi öneridir. Canlı API, yerel çıkarım ve kalite deneyi yapılmadı.

## Girdiler

CR-001, SCP-002, SCP-004, RES-012–RES-014, BEN-005 ve 14 Aralık 2026 tarihli resmî sağlayıcı dokümanı kontrolleri.

## Yöntem

RES-013’teki adaylar üzerinden model kimliği, standart fiyat ve yapılandırılmış çıktı desteği yeniden kontrol edildi. Düşük hacimde maliyet ve entegrasyon yükü, modelin lisans alanındaki performansından ayrı yorumlandı.

## Bulgular veya teknik açıklama

### Model ve erişim önerisi

| Seçenek | Erişim ve yapılandırılmış çıktı | Donanım, gizlilik ve entegrasyon | Türkçe ve rol |
|---|---|---|---|
| OpenAI API `gpt-6-luna` | Ücretli erişim hesabı ve sunucu kimliği gerekir. Ücretsiz API katmanı model sayfasında desteklenmiyor. Structured Outputs belgeli. [SRC-093, SRC-095] | Yerel çıkarım gerektirmez. API verisi açık katılım olmadan eğitim için kullanılmaz. Saklama ve uygulama durumu özelliklere bağlıdır. Yalnız izinli kaynak pasajları ve gerekli teknik özet gönderilir. [SRC-102] | **Birincil öneri.** İncelenen ücretli seçenekler içinde düşük token maliyeti ve şema desteği. Türkçe lisans açıklaması doğrulanacak. |
| Gemini API `gemini-3.5-flash-lite` | Kararlı kimlik, şemalı JSON desteği. Kota, ülke ve hesap uygunluğu ayrıca doğrulanır. [SRC-094, SRC-096] | Yerel çıkarım gerektirmez. Ücretli ve ücretsiz veri hükümleri ile bölgesel istisnalar ayrıdır. Başka sağlayıcıya veri aktarımı ayrı onaya bağlanır. [SRC-103] | **Alternatif bulut modeli.** Aynı şema taslağı ve Türkçe vaka setiyle değerlendirilir. Çalışma anında kendiliğinden devreye girmez. |
| Ollama, yerel `qwen3:4b` | Yerel sunucu ve model gerekir. JSON şema desteği yerel modda belgeli. İncelenen kısa kimlik `359d7dd4bcda`, Q4_K_M paket yaklaşık 2,5 GB. [SRC-089, SRC-097–099] | Çalışma zamanı MIT ve model kartı Apache-2.0. Yerel mod dış aktarımı azaltabilir. RAM, disk, CPU/GPU ve gecikme ayrıca test edilmeli. Aktif ortamda Ollama PATH’te görülmedi. [SRC-098, SRC-099, SRC-104] | Gizlilik veya çevrimdışı çalıştırma önceliğinde koşullu alternatif. Qwen3 dil ailesinde Türkçe listelenir. Bu modelin Türkçe lisans kalitesi ölçülmedi. [SRC-109] |
| OpenAI API `gpt-6.2-sol` | RES-013’te incelenen ücretli model ve şemalı çıktı desteği. [SRC-092, SRC-095] | Aynı sağlayıcı avantajları ve veri sınırları. İncelenen giriş/çıkış tarifesi Luna’dan yüksek. [SRC-087, SRC-102] | Gerekirse değerlendirme karşılaştırması. Başlangıç MVP sağlayıcısı olarak önerilmedi. |

Uygulamanın API kullanımı ChatGPT/Codex aboneliğiyle faturalandırılmaz. Hesap, erişim kotası, bölge, kimlik bilgisi ve gizlilik koşulları geliştirmeden önce kontrol edilmelidir. Bu çalışma mevcut hesaba veya modele API isteği göndermedi. [SRC-100, SRC-101].

### Maliyet varsayımları

14 Aralık 2026 tarihli resmî standart ücretli tarifeler, USD / 1 milyon token. Çıktı hesabına sağlayıcı tarafından ücretlendirilen çıktı tokenları dahildir. RES-013 örneği korundu. 100 açıklama örneğinde istek başına 4.000 ücretli girdi ve 500 ücretli çıktı tokenı varsayıldı. Bu hacim 0,4M girdi ve 0,05M çıktıdır. İki senaryo da önbelleksiz metin, standart mod ve tek başarılı istek kabul eder.

| Aday | Girdi / çıktı | RES-013, 1M / 0,25M | Temsili 100 açıklama |
|---|---:|---:|---:|
| `gpt-6-luna` | 0,10 / 0,50 | 0,225 USD | 0,065 USD |
| `gemini-3.5-flash-lite` | 0,30 / 2,50 | 0,925 USD | 0,245 USD |
| `gpt-6.2-sol` | 2,00 / 10,00 | 4,50 USD | 1,30 USD |
| Ollama yerel `qwen3:4b` | Sağlayıcı token tarifesi uygulanmaz | İşletim maliyeti ölçülecek | İşletim maliyeti ölçülecek |

Formül, her yöndeki milyon token sayısının ilgili tarifeyle çarpılıp toplanmasıdır. Yeniden deneme, ek araç, embedding, depolama, donanım, elektrik ve vergi hariçtir. Belge pasajları girdi bütçesine dahildir. Gerçek token kullanımı, ücret, hız veya kalite ölçülmedi. [SRC-087, SRC-088].

### RAG, doğrulama ve kesinti davranışı

1. **Kaynağa erişim.** Kural motorunun ürettiği salt okunur sonuçtan lisans SPDX kimliği, lisans sürümü ve kuralın dayanak madde kimliğini al. Sürümlü kaynak kayıtlarını `SPDX kimliği + lisans sürümü + madde kimliği` ile SQLite üzerinden tam eşleştir. İstisna ve çapraz referanslar ayrıca getirilebilir. SPDX kimliği bulunmayan veya doğrulanmamış özel lisans için açıklamayı incelemeye bırak.
2. **Kaynak ve bağlam.** Kaydın resmî adresi, sürümü, madde kimliği, metin bütünlük değeri ve erişim kaydı tutulur. Başlık ve madde sınırları korunur. Aynı adla başka lisans sürümü otomatik seçilmez. Bağlama sadece açıkça eşleşen pasajlar ve açıklama için gerekli onaylı, asgari teknik özet girer. Girdi dosyaları, paket adları ve özel adresler varsayılan olarak dış AI sağlayıcısına aktarılmaz.
3. **Üretim ve doğrulama.** İzinli bağlam ve tek yönlü teknik çıktı modele sunulur. Model sadece Türkçe açıklama ile kanıt kimliklerini döndürür. Pydantic alanları ve referans listesini doğrular. Her atıf, getirilen kaynakların kimlik/sürüm/madde üçlüsüne geri bağlanır. Metindeki iddia doğrulanmış kurallarla çelişirse veya pasajla desteklenemiyorsa otomatik yayınlanmaz. Şema ve atıf kimliği doğrulaması tek başına anlamsal doğruluk kanıtı sayılmaz. Belirsiz iddialar insan incelemesine gider. Modelin kural sonucu, politika veya yükümlülük alanlarına yazma yetkisi yoktur.
4. **Kesinti ve reddetme.** Kota, ağ hatası, eksik yanıt, izin eksikliği veya doğrulama hatasında analiz ve teknik/kurum sonuçları saklanır ve raporlanır. Kullanıcı AI açıklamasının durumu ile doğrulanmış deterministik gerekçeyi görür. Sağlayıcı değiştirme, yeniden gönderme ve tekrar deneme onaylı kapsam ile bütçe altında açıkça yapılandırılır. Varsayılan davranış başka sağlayıcıya veri göndermemektir.

Tam eşleştirme, küçük ve önceden seçilmiş bir resmî belge kümesinde izlenebilirliği artırır. Embedding veya FAISS farklı yazılmış serbest sorgular için faydalı olabilir. ChromaDB daha geniş vektör koleksiyonunun erişimini yönetebilir. İlk kapsamda kural zaten madde kimliğini ürettiği için bu ek dizinleri kurmanın kanıtlanmış bir ihtiyacı bulunmuyor. Ancak doğrudan erişim kapsaması RES-014 testlerinde yetersiz kalırsa öneri yeniden değerlendirilir. Anlamsal yakınlık hukuki eşdeğerlik kanıtı sayılmaz.

## Çıktılar

Birincil model ve alternatifler, tarihli maliyet senaryoları, SPDX kimliği ve madde temelli erişim, çıktı doğrulama ve kesinti davranışı. [ADR-003](../adr/ADR-003-ai-and-rag-approach.md).

## İlgili gereksinimler ve kararlar

CR-001, ADR-002 ve ADR-003. Aday-04 belirsizlik, Aday-08 teknik/politika ayrımı, Aday-09 sürümlü kanıt ve Aday-11 atfın izlenebilirliği. RSK-004–RSK-006.

## Doğrulama kriterleri

Tarife, kimlik ve şema desteği resmî belgelere bağlanmalı. RES-014 ile ileride Türkçe açıklama anlaşılabilirliği, kaynak desteği, atıf doğruluğu, gecikme ve maliyet ayrı ölçülmeli. Hatalı veya alınamayan açıklama teknik kararı değiştirmemeli.

## Sınırlılıklar

Yerel RAM yeterliliği, hesap erişimi, Türkçe kalite, destekli açıklama oranı, gecikme ve gerçek API maliyeti doğrulanmadı. Tarife ve veri koşulları sağlayıcı seçimi yürürlüğe alınmadan yeniden kontrol edilmeli.

## Kaynakça

| Kimlik | Kaynak | Sürüm veya kapsam | Kontrol tarihi |
|---|---|---|---|
| RES-012 | [RAG kavramsal mimarisi](../01-domain-research/rag-architecture-concept.md) | Madde sınırı ve köken | 2026-12-14 |
| RES-013 | [Model ve araç karşılaştırması](../01-domain-research/ai-model-and-tool-comparison.md) | Mevcut model, fiyat ve erişim analizi | 2026-12-14 |
| RES-014 | [AI değerlendirme planı](../01-domain-research/ai-evaluation-plan.md) | Gelecekteki kalite ölçümleri | 2026-12-14 |
| SRC-087 | [OpenAI API fiyatları](https://developers.openai.com/api/docs/pricing) | Standard USD | 2026-12-14 |
| SRC-088 | [Gemini API fiyatları](https://ai.google.dev/gemini-api/docs/pricing) | Paid Tier USD | 2026-12-14 |
| SRC-089 | [Ollama yerel çalışma SSS](https://docs.ollama.com/faq) | Yerel ve bulut davranışı | 2026-12-14 |
| SRC-092 | [GPT-6.2 Sol](https://developers.openai.com/api/docs/models/gpt-6.2-sol) | Karşılaştırma modeli | 2026-12-14 |
| SRC-093 | [GPT-6 Luna](https://developers.openai.com/api/docs/models/gpt-6-luna) | Model ve erişim katmanları | 2026-12-14 |
| SRC-094 | [Gemini 3.5 Flash-Lite](https://aistudio.google.com/docs/models/gemini-3.5-flash-lite) | Kararlı model kimliği | 2026-12-14 |
| SRC-095 | [OpenAI yapılandırılmış çıktı](https://developers.openai.com/api/docs/guides/structured-outputs) | JSON Schema | 2026-12-14 |
| SRC-096 | [Gemini yapılandırılmış çıktı](https://ai.google.dev/gemini-api/docs/structured-output) | JSON Schema | 2026-12-14 |
| SRC-097 | [Ollama yapılandırılmış çıktı](https://docs.ollama.com/capabilities/structured-outputs) | Yerel çalışma | 2026-12-14 |
| SRC-098 | [Ollama Qwen3 4B etiketi](https://ollama.com/library/qwen3:4b) | 359d7dd4bcda | 2026-12-14 |
| SRC-099 | [Qwen3 4B model kartı](https://huggingface.co/Qwen/Qwen3-4B) | Model lisansı | 2026-12-14 |
| SRC-100 | [OpenAI API ve ChatGPT faturalandırması](https://help.openai.com/en/articles/9039756-managing-billing-for-chatgpt-and-the-api-platform) | Ayrı faturalandırma | 2026-12-14 |
| SRC-101 | [Codex ve API anahtarı kullanımı](https://developers.openai.com/codex/pricing) | Abonelik ve API ayrımı | 2026-12-14 |
| SRC-102 | [OpenAI API veri kontrolleri](https://developers.openai.com/api/docs/guides/your-data) | Veri ve saklama koşulları | 2026-12-14 |
| SRC-103 | [Gemini API veri koşulları](https://ai.google.dev/gemini-api/terms) | Ücretli ve ücretsiz katmanlar | 2026-12-14 |
| SRC-104 | [Ollama çalışma zamanı lisansı](https://github.com/ollama/ollama/blob/main/LICENSE) | MIT | 2026-12-14 |
| SRC-109 | [Qwen3 dil kapsamı](https://qwenlm.github.io/blog/qwen3/) | Türkçe dil desteği | 2026-12-14 |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Yazar / görev |
|---|---|---|---|
| 0.1 | 2026-12-14 | İlk belge incelemeye hazırlandı. | SCP-005 |
