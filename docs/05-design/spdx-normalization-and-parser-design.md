# SPDX normalizasyonu ve ifade ayrıştırma tasarımı

| Alan | Değer |
|---|---|
| Doküman kimliği | DES-007 |
| Başlık | SPDX normalizasyonu ve ifade ayrıştırma tasarımı |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

## Amaç

Ham lisans bildirimini koruyarak SPDX sözdizimini, kimlik doğrulamasını ve kanıtın değerlendirmeye elverişliliğini ayrı belirlemek.

## Kapsam

MOD-005 için statik npm bildirimleri, yerel SPDX sözlüğü ve ifade AST’si. Tam lisans metni eşleştirmesi ve özel referans çözümleme için davranış sınırları belirlenir.

## Girdiler

[RES-005 ifade grameri](../01-domain-research/spdx-expression-analysis.md), [26 NRM test adayı](../01-domain-research/license-normalization-concept.md#gelecekteki-test-adayları), [DD-03](data-dictionary.md#dd-03--kanıt-bilgi-tabanı-ve-karar) ve [API-03](api-design.md#api-03--istek-ve-yanıt-şemaları).

## Yöntem

RES-005’te kaydedilen SPDX 3.0.1 Ek B ve License List v3.29.0 esas alındı. Ayrıştırma profili, liste sürümü ve kanıt durumu ayrı tutulur. 2.3.1 karşılaştırma vakaları kendi etiketiyle sınanır.

## Bulgular veya teknik açıklama

### SPDX-01 — Kanıt ve normalizasyon hattı

1. `rawDeclaration` güvenli özgün değer olarak korunur. `sourceKind`, `sourceRef`, `observedVersion` ve `observedAt` DES-006’dan gelir. Hassas değerler DD-03 kurallarına göre redakte edilir. Redakte değer parser’a verilmez.
2. Boş ve eksik girdileri ayır. Bütün girdiyi oluşturan `NONE`, `NOASSERTION` ve npm `UNLICENSED` göstergelerini ayrı gerekçelerle incelemeye aktar. Bunları gramer yaprağı veya izin kanıtı olarak kullanma.
3. Tanınan SPDX kimliği veya ifade için sözcükleri ayrıştır. Ad sözlüğü yalnız tek ve açık sürümlü tam ad eşleşmelerinde aday önerir. Örneğin `Apache License, Version 2.0` sözcük eşlemesi, dosyadaki hükümlerin doğrulandığı anlamına gelmez. `BSD License` ve `GNU GPL` belirsiz kalır. Hatalı bir SPDX ifadesini ad eşlemesine düşürerek düzeltme.
4. Sabit listedeki lisans ve istisna kimliklerini ayrı doğrula. Listelenen eski kimlikler için açık, tek anlamlı ve sürümlü eşleme kullan. Örneğin `GPL-2.0 → GPL-2.0-only`, `GPL-2.0+ → GPL-2.0-or-later`. Eşlemeyi önce tüm basit ifadeye uygula, aksi halde `+` ile taşınan sürüm seçeneği kaybolabilir. Doğrulanmış eşdeğer yoksa eski beyanı incelemeye bırak. Ham değer ve köken değişmez.
5. Bilgi kapsamını ayrı denetle. Sözdizimi geçerli ama listede tanınmayan kimlik ile listede tanınan ancak bilgi tabanında kapsam dışı lisans farklı neden kodları taşır. Bir lisansın kimliğini doğrulamak, o koşulların ilgili bileşene uygulandığını kanıtlamaz. Dosya ve registry çelişkisi iki kanıt satırı ve `LICENSE_EVIDENCE_CONFLICT` tanısı olarak kalır.

Tam lisans metni eşleştirmesi için RES-005’in SPDX 3.0.1 Ek C profili kullanılır. Şablonda izin verilen değişken alanlar dışında ek hüküm içeren metin, standart kimliğe indirgenmez. Bu paket metin eşleştirme, harici belge çekme veya kaynak kodu tarama uygulaması içermiyor. Özel lisansın ve ek metnin kapsamı yerel, açık bir dayanak varsa değerlendirilebilir. Sözlük veya parser tek başına bu dayanağı üretmez.

### SPDX-02 — Token, gramer ve AST

Tek geçişli tarayıcı tanımlayıcıları, `+`, `(`, `)` ve operatör sözcüklerini ham konum aralıklarıyla çıkarır. ASCII harf, rakam, kısa çizgi ve nokta referans gövdesinde kullanılabilir. Dış belge referansındaki ayırıcı iki nokta yalnız ilgili referans biçiminde kabul edilir. `WITH` iki yanda boşluk ister. `AND` ve `OR` boşluk veya parantezle ayrılır. `+` önceki liste kimliğine bitişiktir. Profil 3.0.1 tamamen büyük veya tamamen küçük operatörü kabul eder, karışık harfi reddeder. Liste kimliği harf duyarsız eşleşir, çıktı kanonik yazımı kullanır. `DocumentRef-`, `LicenseRef-`, `AdditionRef-` önekleri profil yazımına göre tanınır. Referans gövdesinin karşılaştırma anahtarı ile ham yazımı ayrı tutulur.

```text
expression  := or
or          := and (OR and)*
and         := term (AND term)*
term        := "(" expression ")" | simple (WITH addition)?
simple      := listed-id "+"? | license-ref
addition    := listed-exception | addition-ref
```

Bu tasarım grameri 3.0.1 profilini özetler. 2.3.1 karşılaştırma profilinde listelenmeyen `AdditionRef` sağ operand değildir. `WITH` basit sol terime bir istisna/ek bağlar. Parantezlenmiş AND/OR alt ağacına uygulanmaz. `+` en sıkı bağdır, onu WITH, AND ve OR izler. Gruplama ve dal sırası AST’de korunur. Art arda gelen aynı operatörler sıralı çocuklar halinde tutulabilir. Parantezle içe alınmış alt ağaç korunur. WITH sağında liste istisnası tanınsa dahi ilgili bileşende ve lisans sürümünde uygulanabilirliği ayrıca kanıtlanır.

`(MIT OR BSD-3-Clause) AND Apache-2.0` bildirimi için `normalizedExpression` aynı ifadedir. `expressionTree` JSON örneği.

```json
{
  "profile": "SPDX-3.0.1",
  "method": "SPDX_EXPRESSION",
  "root": {
    "kind": "AND",
    "children": [
      {"kind":"OR","children":[{"kind":"LICENSE","id":"MIT"},{"kind":"LICENSE","id":"BSD-3-Clause"}]},
      {"kind":"LICENSE","id":"Apache-2.0"}
    ]
  }
}
```

Yapraklar `LICENSE` (kimlik, varsa sürüm seçeneği) veya `LICENSE_REF` (referans, varsa belge kapsamı). `WITH` düğümü `license` alt ağacı ile tek `addition` nesnesini taşır. Ekin türü `EXCEPTION` veya `ADDITION_REF` olur. `method` doğrulanmış SPDX ifadesi veya uygulanan küratörlü eşleme yolunu gösterir. Eski kimlik dönüşümü varsa eşleme sürümü ve özgün terim AST zarfında izlenir. Liste sürümü analizdeki `spdxListVersion` alanından okunur.

### SPDX-03 — Ayrıştırıcı yöntemi ve doğrulama

| Seçenek | Kontrol edilmesi gerekenler | Tasarım kararı |
|---|---|---|
| Hazır SPDX kütüphanesi | 3.0.1 profili, AdditionRef, boşluk/harf kuralları, AST yapısı, hata aralığı, sürüm ve lisans, NRM testlerinin tamamı | Ürün ve sürüm seçimi açık. Sözleşmeyi karşılayan bir aday varsa aynı AST adaptörü kullanılabilir. |
| Sınırlandırılmış özyinelemeli iniş | Öncelik katmanı başına ayrıştırma, AND/OR zinciri için döngü, yalnız parantezde sınırlandırılmış özyineleme, girdi sonu ve token sınırı | Referans algoritma. Açık öncelik ve hata konumu sağlar. Üretim tercihi mevcut vakalarla karşılaştırmadan kesinleşmez. |

```text
eğer eksik, redakte veya belirsiz girdi ise kanıt durumu ve nedeni döndür
eğer açık ad eşlemesi varsa aday ve yöntem kaydet, izin kanıtı olarak işaretleme
tokenları tara ve ayırıcı kurallarını denetle
ağaç = OR düzeyinden başla, AND ve WITH katmanlarını ayrıştır
girdi sonunu doğrula, yapısal hata varsa kısmi ağaç yayımlama
liste anahtarlarını, eski eşlemeleri ve referans kapsamını denetle
kanıt durumunu ve kanonik ifadeyi çıkar
çatışan aynı kapsamlı kanıtları birleştirmeden incelemeye bırak
```

| Girdi veya hata | DD-03 karşılığı |
|---|---|
| `mIt`, doğru bileşik ifade, doğrulanmış eski eşleme | `NORMALIZED`. Ham değer kalır. Kanonik ifade ve AST eklenir. |
| `MIT Or Apache-2.0`, eksik operand/parantez, `CDDL-1.0 +` | `INVALID`. Geçerli kanonik ifade ve AST yok. Konum ve hata nedeni kanıt tanısında. |
| Kapsam dışı listelenen kimlik, sözdizimi doğru fakat bilinmeyen kimlik | `UNSUPPORTED`. Farklı neden kodları. Kanonik ifade yalnız liste kimlikleri doğrulanabiliyorsa verilir. |
| `BSD License`, `GNU GPL`, ad eşleşmesi adayı | `AMBIGUOUS`. Varsa aday tanıda belirtilir. Kanonik ifade olarak yayımlanmaz. |
| `LicenseRef-PartnerTerms`, `DocumentRef-Partner:LicenseRef-Terms`, `MIT WITH AdditionRef-LocalTerms` | Profil uygunsa AST korunabilir. Çözümlenmemiş veya kural kapsamı dışındaki referans `UNSUPPORTED` ve ayrı inceleme nedeni alır. Aynı ad farklı belge kapsamında eşdeğer sayılmaz. |
| Boş alan, redakte değer veya çelişki | Sırasıyla `MISSING`, `REDACTED` veya ayrı kanıt kayıtları ve çatışma tanısı. |

`n` girdi uzunluğu, `t` token sayısı, `h` parantez derinliği. Sabit katalog ve ortalama sabit zamanlı sözlük erişimiyle tarama, ayrıştırma ve doğrulama `O(n + t)`, token/AST alanı `O(t)`, çağrı yığını `O(h)`. Bu sınırlar haricî belge çözümleme ve tam metin karşılaştırmasını içermez. Kanonik yazımı tek çıktı tamponunda üret. Dosya, ifade, token ve parantez sınırları onaylanana kadar değerleri açık tut. Sınır aşıldığında kısmi ifade karara girmez.

## Çıktılar

SPDX-01–SPDX-03 ve MOD-005 için sürümlü AST sözleşmesi.

## İlgili gereksinimler ve kararlar

FR-014–FR-018, FR-023, AC-012–AC-014 ve NRM-001–NRM-026. [RTM](../03-requirements/requirements-traceability-matrix.md#ayrıntılı-tasarım--des-007des-009).

## Doğrulama kriterleri

Öncelik, ham kanıt saklama, eski kimlik eşlemesi, belirsizlik, özel referans ve yanlış sözdizimi izleri NRM-001–NRM-026 ile doğrulanabilir olmalı. İşlevsel test yürütümü beklemede.

## Sınırlılıklar

Kütüphane/sürüm seçimi, limitler ve tam metin karşılaştırma uygulaması açıktır. Tasarım, RES-005’teki sürüm kaydını kullanır.

## Kaynakça

[RES-005 ve SRC-018/022/041/042/044](../01-domain-research/spdx-and-osi.md#kaynakça), [veri sözlüğü](data-dictionary.md), [npm algoritması](manifest-dependency-analysis-design.md).

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Yazar / görev |
|---|---|---|---|
| 0.1 | 2026-12-15 | İlk tasarım incelemeye sunuldu. | DES-007 |
