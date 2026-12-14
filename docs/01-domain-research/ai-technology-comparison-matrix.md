# AI Teknoloji Karşılaştırma Matrisi

| Alan | Değer |
|---|---|
| Doküman kimliği | RES-MTX-013 |
| Başlık | AI Teknoloji Karşılaştırma Matrisi |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-14 |
| Güncellenme tarihi | 2026-12-14 |

## Amaç ve kapsam

Aday üretim ve belge erişim yollarını SCP-005 kararına girdi olacak ortak ölçütlerle birlikte göstermek.

## Girdiler ve yöntem

[RES-013 kaynak ve maliyet hesabı](ai-model-and-tool-comparison.md#kaynakça) ile [RES-012 erişim karşılaştırması](rag-and-embeddings.md). Belgelenen özellik, temsili maliyet ve ölçülecek proje sonucu ayrı yorumlanır.

## Bulgular ve teknik açıklama

| Ölçüt | OpenAI API — GPT-6 Luna / GPT-6.2 Sol | Gemini API — Gemini 3.5 Flash-Lite | Ollama — yerel Qwen3 4B |
|---|---|---|---|
| Standart maliyet | 1M token girdi/çıktı için Luna 0,10/0,50, Sol 2,00/10,00 USD. | 1M token girdi/çıktı için 0,30/2,50 USD. | Yerel kullanımda API token tarifesi yok. Donanım ve işletim ölçülecek. |
| Erişilebilirlik | API projesi, hesap yetkisi, ağ ve kota. | API anahtarı, ağ ve kota. Bölge ve katman şartları incelenir. | Yerel erişim. İlk edinim için model paketi ve uygun ortam gerekir. |
| Model lisansı | Hizmet sözleşmesi. Model ağırlıklarının açık lisansı bu aday için belgelenmedi. | API hizmet koşulları. Model ağırlıklarının açık lisansı bu aday için belgelenmedi. | Qwen3-4B ve etiket Apache-2.0. Ollama çalışma zamanı MIT. |
| Yapılandırılmış çıktı | Belgede desteklenir. Şema alt kümesi ve ret senaryosu kontrol edilecek. | Belgede desteklenir. Şema alt kümesi ve anlamsal doğrulama kontrol edilecek. | Yerel şema desteği belgeleniyor. Özel model/etiket davranışı ölçülecek. |
| Gizlilik | Veri aktarımı, saklama ve uç ayarları incelenir. | Ücretsiz ve ücretli koşullar ile bölgesel istisnalar incelenir. | Yerel çalışma ve bulut özelliklerinin durumu doğrulanır. Yerel loglar ayrıca yönetilir. |
| Donanım | İstemci ve ağ. Model altyapısı sağlayıcıdadır. | İstemci ve ağ. Model altyapısı sağlayıcıdadır. | Etiket paketi 2,5 GB. RAM/VRAM, CPU/GPU, bağlam ve eşzamanlılık ölçülür. |
| Entegrasyon zorluğu | Anahtar, istek şeması, hata, kota ve bütçe kontrolü. | Anahtar, istek şeması, hata, kota ve katman kontrolü. | Yerel süreç, model etiketi, donanım ve dağıtım bakımı ek iş gerektirir. |
| Türkçe | Proje görevinde ölçülmedi. | Proje görevinde ölçülmedi. | Qwen3 dil listesinde Türkçe var. Kuantize adayda proje ölçümü yapılmadı. |
| Dayanak | SRC-087, SRC-092–SRC-093, SRC-095, SRC-100–SRC-102, SRC-108 | SRC-088, SRC-094, SRC-096, SRC-103 | SRC-089, SRC-097–SRC-099, SRC-104, SRC-109 |

| Erişim adayı | Girdi ve çıktı | Lisans, işletim ve entegrasyon | Türkçe ve kalite sınırı |
|---|---|---|---|
| Sentence Transformers | Metin → embedding veya yeniden sıralama skoru. | Kütüphane Apache-2.0, model lisansı ayrı. Yerel işlemci ve model belleği gerekir. | Çokdilli model ve Türkçe sorgular yeniden test edilir. |
| FAISS | Vektör → komşu kimlik ve skor. | MIT. CPU/GPU seçenekleri. Metin, kaynak kaydı ve sürüm filtresi uygulama tarafında tasarlanır. | Dil kalitesi embedding modeline bağlıdır. |
| ChromaDB | Belge, vektör ve metadata → filtreli sorgu sonucu. | Açık kaynak depo Apache-2.0. Yerel ve servis modellerinde saklama, erişim ve maliyet ayrı değerlendirilir. | Dil kalitesi seçili erişim ve embedding modeline bağlıdır. |
| BM25 | Tokenlaştırılmış sorgu ve belge → sözcüksel skor. | Yöntem. İncelenen Lucene belgesi uygulama örneğidir. Dizin, tokenization ve işletim maliyeti gerektirir. | Türkçe ekler, biçim ve özel lisans kimlikleri için çözümleme test edilir. |
| Basit metadata erişimi | Lisans ID, sürüm, madde → eşleşen kaynak. | Yöntem. Kullanılan saklama teknolojisinin lisansı ve maliyeti ayrı seçilir. Küçük ve doğrulanmış veri kümesinde başlangıç karşılaştırması sağlayabilir. | Kayıtlı anahtarlar dili aşabilir. Serbest Türkçe sorgu eşlemesi ayrıca gerekir. |

Erişim dayanakları SRC-085–SRC-086, SRC-090–SRC-091 ve SRC-105–SRC-107. Donanım, gecikme, gizlilik ve maliyet değerlendirmesi seçili dağıtım bağlamına bağlıdır.

## Çıktılar ve ilgili gereksinimler ve kararlar

Matristeki adayların gelecekte aynı kaynak ve Türkçe sorgu setinde şema geçerliliği, doğru madde, kaynak desteği, eksikte incelemeye yönlendirme, süre ve maliyetle değerlendirilmesi önerilir. Aday-04, Aday-08, Aday-09 ve Aday-11 ile ilişkilidir. Nihai karar SCP-005’tedir.

## Doğrulama kriterleri

Belge sürümü ve fiyat tarihi izlenebilir olmalı. Şema desteği, güvenilirlik ve Türkçe başarım birbirine karışmamalı.

## Sınırlılıklar

Tablo bir ölçüm veya sıralama sonucu içermez. Başarım ve altyapı uyumu açık konulardır.

## Kaynakça

[RES-013 kaynak ve erişim kayıtları](ai-model-and-tool-comparison.md#kaynakça).

## Değişiklik geçmişi

| Sürüm | Tarih | Açıklama | Görev |
|---|---|---|---|
| 0.1 | 2026-12-14 | İlk araştırma çıktısı incelemeye sunuldu. | RES-013 |
