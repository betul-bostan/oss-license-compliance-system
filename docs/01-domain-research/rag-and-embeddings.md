# RAG, Embedding ve Belge Erişimi

| Alan | Değer |
|---|---|
| Doküman kimliği | RES-012 |
| Başlık | RAG, Embedding ve Belge Erişimi |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-14 |
| Güncellenme tarihi | 2026-12-14 |

## Amaç ve kapsam

Lisans metinlerinden denetlenebilir bağlam elde etmek üzere sözcüksel, kesin alan eşlemeli ve anlamsal erişim yollarını karşılaştırmak.

## Girdiler ve yöntem

[RES-010](ai-and-nlp-fundamentals.md), [RES-011](llm-and-transformer.md), Lewis ve arkadaşları §§2.1–2.5, Sentence-BERT ve resmî araç belgeleri. Özgün RAG çalışmasının erişici ve üretici birleşimi, bu proje için kavramsal erişim ve açıklama akışıyla ilişkilendirildi.

## Bulgular ve teknik açıklama

RAG, bir soruyla ilgili kaynak parçalarını erişim katmanından getirir ve üretime bağlam olarak verir. Özgün çalışma erişici ile üreticiyi birleştiren iki model biçimi tarif eder (SRC-084 §§2.1–2.5). Projedeki aday akış, resmî lisans maddesini bulmak ve kanıta dayalı açıklama taslağı üretmektir.

- **Chunking** metni erişilebilir parçalara ayırır. Madde ve alt madde sınırı korunur. Uzun bölüm parçalanırsa üst madde, konum ve çapraz referans bağları tutulur.
- **Metadata** belge kimliği, lisans kimliği, sürüm, madde, dil, URL ve kaynak bütünlüğü bilgisini tutar. Bu alanlar uygun metinlerin kapsamını sınırlar.
- **Embedding** sorguyu ve belge parçasını karşılaştırılabilir vektörlere dönüştürür. Aynı seçili kodlayıcı ve uyumlu temsil gerekir (SRC-080, SRC-085).
- **Top-k retrieval** sıralanan adaylardan en çok k parça döndürür. İlk k içinde bulunmak doğruluk kanıtı değildir. Kapsam ve atıf zinciri ayrıca kontrol edilir.
- **Bağlam oluşturma** ilgili pasaj ve tanımları sınırlı token bütçesine alır. Tamamlayıcı istisnalar ve çapraz referanslar korunur. Kanıt sığmazsa kısmi analiz açıkça kaydedilir.
- **Kaynak doğrulaması** atfın seçili lisans sürümünde mevcut olduğunu, pasajın iddiayı desteklediğini ve alıntının doğru kapsamda kullanıldığını kontrol eder.

### Kosinüs benzerliği

Sıfır olmayan iki vektör için **cos(a,b) = (a · b) / (‖a‖₂ × ‖b‖₂)**. Örneğin a = (1, 0) ve b = (3, 4) olduğunda nokta çarpımı 3, normlar 1 ve 5’tir. Sonuç **3 / (1 × 5) = 0,6**. Sıfır vektör için oran tanımsızdır. Bu sayı geometrik yakınlık gösterir. Anlamsal benzerlik, hukuki lisans eşdeğerliği değildir (SRC-080).

| Erişim | Ne zaman elverişli | Sınır |
|---|---|---|
| Anahtar kelime / BM25 | Nadiren geçen sözcükler ve tam terimleri bulma. BM25 terim sıklığı doygunluğunu ve belge uzunluğu etkisini hesaba katar (SRC-086). | Eşanlamlı ifade, farklı dil veya yazım kaçabilir. |
| Lisans kimliği ve madde | SPDX kimliği, sürüm ve madde biliniyorsa kesin filtre veya doğrudan anahtar. | Belirsiz kimlik ve eksik metadata ile kapsam kesinleştirilemez. |
| Embedding | Farklı sözcüklerle yazılmış fakat anlamca yakın pasajlara aday sırası (SRC-080, SRC-085). | Benzer sürümler, olumsuzlama ve farklı istisnalar yanlış yakınlık üretebilir. |
| Hibrit | Kesin sürüm filtresi, sözcüksel ve vektör adayları, tekilleştirme ve ortak sıralama. | Skorlar doğrudan aynı ölçek sayılmaz. Arama kalitesi ve işletim yükü ölçülmeli. |

## Çıktılar ve ilgili gereksinimler ve kararlar

[Kavramsal RAG akışı](rag-architecture-concept.md) uygulama tasarımı için girdi sağlar.

| Bulgu | Projeye etkisi | Dayanak | Mevcut aday |
|---|---|---|---|
| FND-066 | Kesin lisans ve sürüm filtreleri, skora göre seçilen yanlış sürümün bağlama girmesini önlemeye yardımcı olur. | SRC-084 §2, SRC-086 ve proje çıkarımı | Aday-09, Aday-11 |
| FND-067 | Yükümlülük ve istisnayı ayıran parça sınırı anlam kaybına yol açabilir. Üst madde ve çapraz referans saklanır. | SRC-084 §2, SRC-080 ve proje çıkarımı | Aday-04, Aday-10, Aday-11 |

## Doğrulama kriterleri

Kosinüs örneği yeniden hesaplanabilir olmalı. Dört erişim seçeneğinde girdi, yarar, sınır ve kaynak belirtilmeli.

## Sınırlılıklar

Arama ölçümü, embedding üretimi veya model çalıştırma yapılmadı. K, parça boyutu, sıralama yöntemi ve benzerlik eşiği açıktır.

## Kaynakça

14 Aralık 2026 tarihinde erişildi. Sentence Transformers dokümantasyon adresi resmî ana belgeye yönlendi.

- SRC-084 [Lewis ve diğerleri — Retrieval-Augmented Generation](https://arxiv.org/abs/2005.11401), [v4 tam metin](https://arxiv.org/html/2005.11401).
- SRC-080 [Sentence-BERT, RES-010 kaydı](https://aclanthology.org/D19-1410/).
- SRC-085 [Sentence Transformers belgeleri](https://www.sbert.net/docs/).
- SRC-086 [Apache Lucene 9.12.2 — BM25Similarity](https://lucene.apache.org/core/9_12_2/core/org/apache/lucene/search/similarities/BM25Similarity.html).

## Değişiklik geçmişi

| Sürüm | Tarih | Açıklama | Görev |
|---|---|---|---|
| 0.1 | 2026-12-14 | İlk araştırma çıktısı incelemeye sunuldu. | RES-012 |
