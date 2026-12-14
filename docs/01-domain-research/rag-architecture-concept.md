# Kavramsal Lisans Metni RAG Akışı

| Alan | Değer |
|---|---|
| Doküman kimliği | RES-RAG-012 |
| Başlık | Kavramsal Lisans Metni RAG Akışı |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-14 |
| Güncellenme tarihi | 2026-12-14 |

## Amaç ve kapsam

Resmî lisans kaynaklarından alınan pasajları, madde sınırları ve kaynak bağlarıyla açıklama bağlamına taşımak. Akış kavramsal bir tasarım girdisidir.

## Girdiler ve yöntem

[RES-012 erişim araştırması](rag-and-embeddings.md), [RES-005 normalizasyon kaydı](license-normalization-concept.md) ve [RES-004 karar ayrımı](compatibility-rules-concept.md). Kaynak kabulü, parça üretimi, erişim ve doğrulama ayrı adımlardır.

## Bulgular ve teknik açıklama

```mermaid
flowchart TD
    A["Doğrulanmış lisans metni ve sürüm"] --> B["Madde sınırlarına göre parçala"]
    B --> C["Pasaj, üst madde ve kaynak referansı"]
    C --> D["Aday dizinler ve kesin alan eşlemesi"]
    E["Analiz kimliği, lisans ifadesi ve soru"] --> F["Lisans, sürüm ve kapsam filtresi"]
    D --> F
    F --> G["Top-k seçimi ve çapraz referans kontrolü"]
    G --> H["Bağlam ve açıklama taslağı"]
    H --> I["Pasaj, atıf ve iddia doğrulaması"]
    I -->|"Yeterli kaynak"| J["Kanıta bağlı açıklama"]
    I -->|"Eksik veya çelişkili"| K["Manuel inceleme"]
```

| Adım | Girdi | Çıktı ve sınır |
|---|---|---|
| Kaynak kabulü | Resmî metin, SPDX kimliği ve sürümü | Belge ve URL referansı, erişim tarihi, belge dili ve içerik özeti. Çeviri ve kanonik metin ayrı kaydedilir. |
| Bölümleme | Madde başlığı, alt bent, paragraf ve istisnalar | Parça kimliği, üst madde, özgün konum, kardeş parça ve çapraz referans. Numarasız metin paragraf ve sürümle izlenir. |
| Erişim | Doğrulanmış ifade, kanıt kapsamı, soru | Sürüm ve kimlik eşleme, ardından seçilen sorgu ve aday listesi. `WITH` istisnası ayrı kaynak olarak bağlanır. |
| Bağlam ve doğrulama | Pasajlar, madde bağları ve token bütçesi | Açıklama, iddia başına kaynak ve kanıt durumu. Kaynak içindeki talimat benzeri metin veri olarak kalır. |
| Sonuç | Analiz kimliği, kaynak sürümü ve doğrulanmış iddialar | Denetlenebilir açıklama veya REVIEW. Lisans kararı kural tabanlı akışta kalır. |

Örneğin Apache-2.0 NOTICE sorusunda aday erişim, §4(d) ile §4’ün dağıtım koşullarını ve özgün eserde NOTICE bulunması ön koşulunu birlikte getirir. Yanlış sürüm, gerekli madde veya bağlantılı istisna eksikse sonuç kesin yükümlülük olarak yazılmaz. Kanıt sağlanamazsa ilgili iddia manuel incelemeye gider. Örnek kaynak SRC-027, [RES-003 kaynakçası](license-taxonomy.md#kaynakça).

## Çıktılar ve ilgili gereksinimler ve kararlar

Akış ve kayıt alanları Aday-01, Aday-04, Aday-09, Aday-10 ve Aday-11’i destekler.

## Doğrulama kriterleri

Önerilen kontroller yanlış sürüm filtresi, eksik istisna, geçersiz paragraf atfı ve doğrulanmamış önerinin kararı değiştirememesi vakalarını kapsar. Kaynak bütçesi dolduğunda kapsam kaybı raporlanabilir olmalı.

## Sınırlılıklar

Dizin, dağıtım mimarisi ve saklama biçimi belirlenmedi. Diyagram ve kontrol vakaları temsili tasarım girdisidir.

## Kaynakça

[RES-012 erişim ve kaynak kayıtları](rag-and-embeddings.md#kaynakça).

## Değişiklik geçmişi

| Sürüm | Tarih | Açıklama | Görev |
|---|---|---|---|
| 0.1 | 2026-12-14 | İlk araştırma çıktısı incelemeye sunuldu. | RES-012 |
