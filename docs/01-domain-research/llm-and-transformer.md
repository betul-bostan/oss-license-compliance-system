# LLM ve Transformer Mimarisi

| Alan | Değer |
|---|---|
| Doküman kimliği | RES-011 |
| Başlık | LLM ve Transformer Mimarisi |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-14 |
| Güncellenme tarihi | 2026-12-14 |

## Amaç ve kapsam

Büyük dil modelinin (LLM) metni işleme ve üretme mantığını, eğitim ile kullanım arasındaki farkları ve lisans açıklamasında görev sınırını incelemek.

## Girdiler ve yöntem

[RES-010](ai-and-nlp-fundamentals.md), [CR-001](../00-project-management/change-requests/CR-001-ai-integration.md) ve Vaswani ve arkadaşlarının Transformer çalışması, arXiv:1706.03762v7, özellikle §§3–5. Özgün encoder–decoder mimarisi ile yaygın decoder-only üretim örneği kavramsal olarak ayrıldı.

## Bulgular ve teknik açıklama

| Kavram | İşlem, girdi ve çıktı | Avantaj, sınırlılık ve proje rolü |
|---|---|---|
| LLM | Büyük metin derlemlerinden dil örüntüleri öğrenen model. Token dizisinden dağılım ve metin üretebilir. | Doğal dilde açıklama taslağı sağlar. Öğrenilmiş bilgi, bileşenin lisans kanıtı yerine kullanılamaz. |
| Transformer | Embedding ve konum bilgisi içeren temsilleri attention ve konum başına ileri besleme katmanlarından geçirir. Çıktısı bağlamsal temsiller veya üretim için logitlerdir. | Bağlam içindeki ilişkileri işler. Uzun dizilerde standart attention hesap ve bellek gereksinimini artırır. |
| Tokenization | Metni karakter, kelime veya alt kelime birimlerine böler ve kimlik dizisi üretir. | Bilinmeyen sözcüklerin parçalanmasını sağlar. Türkçe ekler ve SPDX yazımı modelden modele farklı bölünebilir. SPDX grameri ayrı doğrulanır. |
| Embedding | Token kimliğini sayısal vektöre dönüştürür. Belge veya cümle embedding’i ise erişim için ayrı bir temsil olabilir. | Modelle hesap yapılmasını sağlar. Vektör benzerliği, lisans maddelerinin eşdeğerliğini kanıtlamaz. |
| Attention | Sorgu ve anahtarlar karşılaştırılır. Ölçeklenmiş skorların softmax ağırlıkları değer vektörlerine uygulanır. | İlgili konumlardan bilgi toplar. Ağırlıklar tek başına hüküm dayanağı sağlamaz. |
| Self-attention | Sorgu, anahtar ve değer aynı diziden türetilir. Üretici decoder’da nedensel maske sonraki konumları gizler. | Önceki tokenlarla ilişkileri işler. Kapsam dışındaki metin bu işlemle erişilebilir hale gelmez. |
| Context window | Talimat, soru, getirilen pasaj ve üretilen tokenlar modelin kapasitesiyle sınırlı bir dizi oluşturur. | Birkaç madde birlikte sunulabilir. Sınır aşımı veya kesme, istisnayı görünmez bırakabilir. |
| Inference | Eğitilmiş parametreler, yeni bir girdi ve çözümleme ayarlarıyla çalıştırılır. | Parametre güncellemesi olmadan taslak üretir. Çıktı bağlama, modele ve ayarlara bağlıdır. |
| Temperature | Destekleyen örnekleme yöntemlerinde logitleri pozitif sıcaklıkla ölçekler. Düşük değer dağılımı yoğunlaştırabilir, yüksek değer çeşitliliği artırabilir. | Üslup çeşitliliği ayarlanabilir. Düşük sıcaklık doğruluk, tekrar edilebilirlik veya kaynak garantisi vermez. Sağlayıcı desteği değişebilir. |
| Prompt | Talimat, istek, örnek ve kanıt bir girdi dizisinde modelle paylaşılır. | Cevap biçimi ve görevi sınırlandırabilir. Belgedeki talimat benzeri ifadeler veri olarak ele alınır. |
| Hallucination | Model bağlamdan desteklenmeyen ama ikna edici bir ifade, madde veya atıf üretebilir. | Hatalı cevap örnekleri değerlendirmeye girdi sağlar. Lisans açıklaması özgün metinle doğrulanır. |

Transformer bileşenleri SRC-083 §§3.1–3.5 ve §4’e, tokenization SRC-081’e, üretim ve risk terimleri SRC-079 ve SRC-082’ye dayanır. Proje rolleri kavramsal önerilerdir.

### Kavramsal decoder-only üretim akışı

Özgün çalışmadaki encoder–decoder mimarisi, hedef üretiminde encoder temsiline de bakar. Aşağıdaki diyagram bir decoder-only LLM için kavramsal akıştır.

```mermaid
flowchart TD
    A["Talimat, soru ve doğrulanabilir bağlam"] --> B["Tokenization"]
    B --> C["Token embedding ve konum bilgisi"]
    C --> D["Nedensel self-attention ve ileri besleme blokları"]
    D --> E["Sonraki token logitleri"]
    E --> F["Çözümleme veya örnekleme"]
    F -->|"Yeni token, üretim sürüyorsa"| C
    F -->|"Bitiş koşulu"| G["Metin taslağı"]
    G --> H["Kaynak, şema ve karar sınırı kontrolü"]
```

| Aşama | Girdi ve çıktı | Parametre durumu |
|---|---|---|
| Ön eğitim | Büyük derlemeler ve öğrenme hedefi → model ağırlıkları. | Parametreler öğrenilir. |
| Fine-tuning | Mevcut ağırlıklar ve görev örnekleri → uyarlanmış ağırlık veya adaptör. | Eğitilen parametreler değişir. |
| Inference | Model, prompt ve çözümleme ayarları → yanıt. | Normal çıkarımda ağırlıklar değişmez. |
| API entegrasyonu | Uygulama isteği, kimlik doğrulama, beklenen şema → yanıt, hata veya zaman aşımı. | Arayüz ve işletim sorumluluğudur. Eğitim veya fine-tuning işlemi ayrı uç ve izin gerektirir. |

## Çıktılar ve ilgili gereksinimler ve kararlar

| Bulgu | Projeye etkisi | Dayanak | Mevcut aday |
|---|---|---|---|
| FND-064 | Bağlam bütçesi, lisans maddesi ile istisnasının birlikte sunulmasını etkiler. Kesilen veya eksik kanıt görünür olmalı. | SRC-083 §§3–4, CR-001 çıkarımı | Aday-04, Aday-10, Aday-11 |
| FND-065 | Model kullanımı, parametre güncellemesi ve hizmet bağlantısı ayrı faaliyetlerdir. Açıklama çıktısı teknik kararı değiştirmeden değerlendirilebilir. | SRC-083 §5, SRC-082, CR-001 | Aday-08, Aday-11 |

## Doğrulama kriterleri

Kavramlarda girdi, çıktı, avantaj, sınır ve proje rolü anlaşılır olmalı. Diyagram orijinal encoder–decoder mimarisiyle karıştırılmamalı.

## Sınırlılıklar

Performans, sıcaklık etkisi veya model uygunluğu ölçülmedi. Mimari ve model seçimi açıktır.

## Kaynakça

14 Aralık 2026 tarihinde erişildi.

- SRC-083 [Vaswani ve diğerleri — Attention Is All You Need](https://arxiv.org/abs/1706.03762), [v7 tam metin](https://arxiv.org/html/1706.03762).
- SRC-079, SRC-081 ve SRC-082 için [RES-010 kaynakları](ai-and-nlp-fundamentals.md#kaynakça).

## Değişiklik geçmişi

| Sürüm | Tarih | Açıklama | Görev |
|---|---|---|---|
| 0.1 | 2026-12-14 | İlk araştırma çıktısı incelemeye sunuldu. | RES-011 |
