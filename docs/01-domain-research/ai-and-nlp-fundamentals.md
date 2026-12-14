# Yapay Zekâ ve NLP Temelleri

| Alan | Değer |
|---|---|
| Doküman kimliği | RES-010 |
| Başlık | Yapay Zekâ ve NLP Temelleri |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-14 |
| Güncellenme tarihi | 2026-12-14 |

## Amaç

Lisans analizinde metni işleme, aday bulgu çıkarma ve açıklama üretme seçeneklerinin çalışma mantığını ve sınırlarını açıklamak.

## Kapsam

Temel AI ve NLP kavramları ile kural tabanlı yöntemin karşılaştırması. Mimari, model ve araç seçimi sonraki araştırma görevlerine aittir.

## Girdiler

[CR-001](../00-project-management/change-requests/CR-001-ai-integration.md), [RES-005 lisans normalizasyonu](license-normalization-concept.md) ve [RES-007 bağımlılık analizi](dependency-analysis-concept.md). Lisans metni, manifest beyanı, ilgili sürüm ve kaynak konumu temsili girdi türleridir.

## Yöntem

IBM kavram dokümanları, özgün tokenization ve cümle gömme yayınları ve NIST risk rehberleri incelendi. Proje kullanım alanları araştırma çıkarımıdır. Bir model veya veri kümesi üzerinde ölçüm yapılmadı.

## Bulgular ve teknik açıklama

AI geniş bir alan, ML veriden örüntü öğrenen yöntemler, derin öğrenme ise çok katmanlı sinir ağlarına dayanan ML yaklaşımıdır. NLP insan diliyle çalışır ve kurallar, istatistik veya öğrenilmiş modeller kullanabilir. Üretken AI, girdi koşullarına göre yeni içerik oluşturma görevini üstlenebilir (SRC-075–SRC-079).

| Kavram/yöntem | Çalışma mantığı ve girdi | Çıktı | Avantaj | Sınırlılık | Lisans analizinde aday rol |
|---|---|---|---|---|---|
| AI | Kurallar veya öğrenilmiş modeller, tanımlanmış amaç için veriyi işler. Girdi bağlam ve gözlemlerdir (SRC-076). | Tahmin, öneri veya üretilen içerik. | Birden fazla görev tipine uygulanabilir. | Uygunluk, seçilen yöntem ve koşullara bağlıdır. | Kanıta dayalı inceleme ve açıklama desteğini araştırmak. |
| ML | Örnek veriden parametre öğrenir. Eğitim ve değerlendirme girdileri seçilen göreve göre hazırlanır (SRC-077). | Yeni örnek için sınıf veya skor. | Örneklerdeki kalıpları genelleyebilir. | Eğitim verisi yanlılığı ve dağılım değişimi hata doğurabilir. | Serbest metinli beyanlarda inceleme önceliği önermek. |
| Derin öğrenme | Çok katmanlı ağ girdi temsillerini işleyip öğrenir. Metin veya metnin sayısal temsili girdi olabilir (SRC-078). | Öğrenilmiş temsil, etiket veya üretilen dizi. | Bağlama duyarlı temsil öğrenebilir. | Veri, hesaplama ve açıklanabilirlik maliyetleri kullanım koşuluna bağlıdır. | Benzer madde adaylarını getirebilecek metin temsillerini incelemek. |
| NLP | İnsan dilini, göreve göre token, kural veya modelle çözümler. Girdi metin ve isteğe bağlı bağlamdır (SRC-072, SRC-075). | Etiket, yapılandırılmış alan, ilgili pasaj veya metin. | Yapılandırılmamış anlatımı işlenebilir hale getirebilir. | Dil, belge biçimi, olumsuzlama ve bağlaçlar sonucu etkiler. | Lisans açıklamasından inceleme için yararlı bölümleri çıkarmak. |
| Üretken AI | Öğrenilmiş örüntülere göre talimat ve bağlamdan yeni içerik üretir (SRC-079, SRC-082). | Açıklama taslağı veya özet. | Teknik sonucu okuyucuya uygun biçimde ifade edebilir. | Olmayan madde, hatalı kaynak veya fazla kesin yorum üretebilir. | Doğrulanmış lisans çıktısından açıklama taslağı oluşturmak. |
| Metin sınıflandırma | Metni kural veya öğrenilmiş özelliklerle önceden tanımlı etiketlere eşler (SRC-075, SRC-077). | Etiket ve varsa yöntem skoru. | Büyük bir aday kümesini inceleme için gruplar. | Benzer lisans varyantlarında yanlış sınıf üretebilir. Skor hukuki güven düzeyi değildir. | Belgeyi lisans, bildirim veya ilgisiz metin adayı olarak ayırmak. |
| Bilgi çıkarımı | Metindeki öğe veya ilişkiyi örüntü ya da model aracılığıyla bulur ve alana dönüştürür (SRC-073). | Değer, kaynak aralığı ve ilişki adayı. | Bulgu, özgün metin parçasıyla denetlenebilir. | Çapraz referans, istisna ve olumsuz şart gözden kaçabilir. | Sürüm, atıf ve koşul adaylarını pasajla birlikte incelemeye sunmak. |
| Tokenization | Metni kelime, karakter veya alt kelime birimlerine ayırır. Girdi ham metin ve seçili ayrıştırma kuralıdır (SRC-075, SRC-081). | Token dizisi ve mümkünse kaynak konumları. | Sonraki modelleme için düzenli bir temsil verir. | Sınırlar yönteme özgüdür. Tokenlar SPDX ifadesinin hukuki yapısını kendiliğinden taşımaz. | Ham metin için arama girdisi hazırlamak. SPDX operatörleri ayrı gramerle ayrıştırılır. |
| Semantic similarity | İki metni örneğin vektörle temsil edip kosinüs benzerliğiyle karşılaştırır (SRC-080). | Benzerlik skoru ve aday sırası. | Farklı sözcüklerle ifade edilen yakın pasajları bulabilir. | Yakın skor, aynı izin veya yükümlülüğü garanti etmez. Küçük bir olumsuzlama anlamı değiştirebilir. | Doğrulanacak lisans bölümlerini sıralamak. |

### Kural tabanlı ve AI yöntemleri

| Ölçüt | Kural tabanlı analiz | AI destekli analiz |
|---|---|---|
| Karar dayanağı | Sürümlü SPDX grameri, lisans metni ve açık koşul. Aynı girdi ve kural sürümünde sonuç izlenebilir. | Eğitim örüntüsü ve sağlanan bağlam. Model ve yapılandırma değiştiğinde çıktı yeniden değerlendirilir. |
| Güçlü kullanım | Kanıtlanmış SPDX ifadesinin ayrıştırılması, kural ve gerekçe yürütümü. | Serbest metinden aday bulma, önceliklendirme ve açıklama taslağı. |
| Hatalı veya eksik kanıt | Tanı ve inceleme durumu üretir. Kural kapsamı dışında sonuç açık kalır. | Olası aday önerebilir. Dayanaksız, yanlış veya kesin görünen açıklama üretebilir. |
| Doğrulama | Beklenen kural sonucu, kapsam ve madde dayanağı karşılaştırılır. | Aday, özgün lisans metni, madde ve ilgili sürümle doğrulanır. İnsan incelemesine yönlendirme gerektiğinde kayıtlıdır. |

Örnek olarak, model metinde bir yeniden dağıtım yükümlülüğü önerebilir. Öneri, ilgili paket sürümüne ait gerçek metinle ve kullanım senaryosuyla kontrol edilir. Kaynak bulunmazsa öneri incelemede kalır. **AI, doğrulanmış lisans kararını tek başına değiştiremez.** Doğrulanan yeni kanıt, denetim izinde saklanır ve yetkili süreçle kural değerlendirmesine girer. NIST’in AI RMF ve üretken AI risk profili, risklerin süreçte tanımlanması ve izlenmesi için başvuru kaynağıdır (SRC-074, SRC-082).

## Çıktılar ve ilgili gereksinimler ve kararlar

| Bulgu | Projeye etkisi | Dayanak | Mevcut aday |
|---|---|---|---|
| FND-061 | Sınıflandırma etiket, çıkarım konumu belirli alan, üretim açıklama taslağı verir. Çıktı tipleri farklı güvence gerektirir. | SRC-073, SRC-075, SRC-079 | Aday-01, Aday-04 |
| FND-062 | Benzerlik aday sırasını destekleyebilir. Kimlik eşitliği ve lisans kararı için metin dayanağı gerekir. | SRC-080, RES-005 | Aday-02, Aday-09, Aday-11 |
| FND-063 | Üretilen açıklamanın kaynak ve madde kontrolü, lisans kararı ve kurumsal karardan ayrı izlenmelidir. | SRC-074, SRC-082, CR-001 | Aday-04, Aday-08, Aday-11 |

## Doğrulama kriterleri

Her yöntem için çalışma mantığı, girdi/çıktı, avantaj, sınır ve temsili rol bulunur. AI önerisi, kanıt ve doğrulanmış karar ayrı kaydedilir.

## Sınırlılıklar

Kaynak incelemesi ve temsili senaryolarla sınırlıdır. Performans ölçümü yapılmadı. Model, tokenization yöntemi ve karar eşikleri seçilmedi.

## Kaynakça

14 Aralık 2026 erişim kontrolü. Aşağıdaki kaynaklara erişildi. Ek olarak denenen IBM semantic similarity sayfası açılamadı. Benzerlik açıklaması özgün Sentence-BERT yayınına dayandırıldı.

- SRC-072 [IBM Developer — NLP](https://developer.ibm.com/technologies/natural-language-processing/).
- SRC-073 [IBM — Bilgi çıkarımı](https://www.ibm.com/think/topics/information-extraction).
- SRC-074 [NIST — AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework).
- SRC-075 [IBM — NLP kavramları](https://www.ibm.com/think/topics/natural-language-processing).
- SRC-076 [IBM — Yapay zekâ](https://www.ibm.com/think/topics/artificial-intelligence).
- SRC-077 [IBM — Makine öğrenmesi](https://www.ibm.com/think/topics/machine-learning).
- SRC-078 [IBM — Derin öğrenme](https://www.ibm.com/think/topics/deep-learning).
- SRC-079 [IBM — Üretken yapay zekâ](https://www.ibm.com/think/topics/generative-ai).
- SRC-080 [Reimers ve Gurevych (2019) — Sentence-BERT](https://aclanthology.org/D19-1410/).
- SRC-081 [Kudo ve Richardson (2018) — SentencePiece](https://aclanthology.org/D18-2012/).
- SRC-082 [NIST AI 600-1 — Üretken yapay zekâ risk profili](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence).

## Değişiklik geçmişi

| Sürüm | Tarih | Açıklama | Görev |
|---|---|---|---|
| 0.1 | 2026-12-14 | İlk araştırma çıktısı incelemeye sunuldu. | RES-010 |
