# SPDX Lisans İfadelerinin Analizi

| Alan | Değer |
|---|---|
| Doküman kimliği | RES-EXP-005 |
| Başlık | SPDX Lisans İfadelerinin Analizi |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-13 |
| Güncellenme tarihi | 2026-12-13 |

## Amaç ve kapsam

SPDX 3.0.1 Ek B gramerini, 2.3.1 Ek D karşılaştırmasını ve ifade ayrıştırma yöntemlerini açıklamak. Örneklerin kimlik tabanı License List v3.29.0’dır.

## Girdiler ve yöntem

[Ana araştırmanın kaynakçası](spdx-and-osi.md#kaynakça) içindeki SRC-041, SRC-042 ve SRC-022 kullanıldı. Karakter ve token kuralları, gramer yapısı, kimlik çözümleme ve sonraki değerlendirmeler ayrı incelendi.

## Bulgular ve teknik açıklama

| Yapı | Anlam ve sınır | Örnek |
|---|---|---|
| AND | İki tarafın şartlarına birlikte uyulur. | `MIT AND Apache-2.0` |
| OR | Taraflardan geçerli bir lisans yolu seçilebilir. | `MIT OR BSD-3-Clause` |
| WITH | Solda basit ifade, sağda istisna veya 3.0.1’de özel ek referansı bulunur. Solda bileşik AND/OR bulunamaz. İki yanında boşluk gerekir. | `GPL-2.0-only WITH Linux-syscall-note` |
| + | Listelenen kimliğe boşluksuz eklenen son ektir. Belirtilen sürüm veya sonraki sürüm anlamı taşır. Özel referansa eklenmez. | `CDDL-1.0+` |
| Parantez | İçteki ifadeyi dış operatörlerden önce gruplar. AND/OR her iki tarafta boşluk ve/veya parantezle ayrılır. | `(MIT OR BSD-3-Clause) AND Apache-2.0` |

Sıkıdan gevşeğe öncelik **+ → WITH → AND → OR**. Örneğin `MIT OR BSD-3-Clause AND Apache-2.0` ifadesinin kökü OR’dur ve sağ taraf iki lisansın AND birleşimidir. Tag:value biçiminde ifade tek satırdır.

3.0.1 operatörlerde tamamen büyük veya tamamen küçük harfe izin verir. `OR` ve `or` kabul edilir, `Or` geçersizdir. 2.3.1 için büyük harfli `AND`, `OR` ve `WITH` kullanılır. Liste kimlikleri ve istisna kimlikleri harf duyarsız eşleştirilir, çıktı kanonik yazımı kullanır. 3.0.1’de `LicenseRef-`, `AdditionRef-` ve kullanılıyorsa `DocumentRef-` önekleri duyarlıdır. `LicenseRef-` ve `AdditionRef-` sonrasındaki değişken tanımlayıcı harf duyarsız eşleştirilir. Referans gövdesi en az bir ASCII harf, rakam, kısa çizgi veya noktadan oluşur. `DocumentRef-Partner:LicenseRef-Custom` ifadesinde harici belge ve gerçek lisans metni de çözümlenmelidir.

3.0.1, WITH sağında listelenen istisnaya ek olarak `AdditionRef-LocalTerms` biçimine izin verir. 2.3.1’de WITH sağında liste istisnası bulunur. Listelenmeyen istisna varsa 2.3.1 Ek D, lisans ve istisnanın tamamının tek `LicenseRef` ile temsil edilmesini belirtir. Geçerli referans biçimi, metnin veya söz konusu kapsamın doğrulandığını göstermez.

### AST örneği

`(MIT OR BSD-3-Clause) AND Apache-2.0` ifadesinde AND köktür. Sol alt ağaç MIT ile BSD-3-Clause arasında seçim, sağ yaprak Apache-2.0 şartlarını gösterir.

```mermaid
flowchart TD
    A["AND"] --> B["OR"]
    A --> C["Apache-2.0"]
    B --> D["MIT"]
    B --> E["BSD-3-Clause"]
```

### Teknik yöntem adayları

| Yöntem | Girdi ve önerilen çıktı | Kontrol |
|---|---|---|
| Tokenization | Ham girdi kimlik, son ek, operatör ve parantez parçalarına bölünür. Başlangıç ve bitiş konumu korunur. | Token sınırları ve boşluk bilgisi kaybolmamalı. |
| Lexical analysis | Token türleri ve karakter kuralları seçilen profile göre tanınır. | Karışık operatör yazımı ve hatalı referans gövdesi raporlanır. |
| Syntax validation | Token sırası, öncelik, gruplama ve WITH operand türleri kontrol edilir. | Geçersiz kısmi ifade kabul edilmiş AST üretmemeli. |
| Expression parsing | Geçerli token dizisi sürüme bağlı gramerle yapıya çevrilir. | AND/OR gruplaması ve WITH kapsamı korunur. |
| AST | Lisans, referans, ek ve işleç düğümleri kullanım ve kanonik çıktı için izlenebilir olur. | Grup ve kaynak konumu korunur. |
| Dictionary-based matching | Kimlikler ve kesin ad eşleşmeleri, sabit liste veya denetlenmiş tabloyla çözülür. | Aday eşleşme tam metin kanıtından ayrılır. |

| Ayrıştırma seçeneği | Sağladığı avantaj | İncelenecek maliyet ve kabul ölçütü |
|---|---|---|
| Hazır SPDX ayrıştırıcısı | Mevcut gramer uygulaması ve olgun test kapsamı sağlayabilir. | Seçilen sürüm, küçük harfli operatörler, AdditionRef, eski kimlikler, hata konumları, lisansı, bakım ve güncelleme davranışı örneklerle ölçülür. |
| Özel ayrıştırıcı | Tanı, izlenebilirlik, bellek ve sürüm davranışı üzerinde doğrudan kontrol sağlar. | Gramer kayması, derin girdiler, hatalı tokenlar, hata kurtarma ve kalıcı doğrulama sorumluluğu projeye kalır. |

Her iki seçenek için aynı [test adayları](license-normalization-concept.md#gelecekteki-test-adayları) kullanılabilir. Hataya göre otomatik operatör veya lisans değişikliği yapılması, ham ifadenin anlamını değiştirebilir.

### Politika değerlendirme önerisi

Sözdizimi sonucu, teknik uyumluluk ve politika kararı üç ayrı çıktıdır. Geçerli AST, maddelerin somut kullanımda birlikte karşılanabildiğini tek başına göstermez. WITH dalı, lisans ve bağlandığı ek birlikte çözüldükten sonra değerlendirilir. + ile açılan sürüm seçeneği de kanıt ve seçilen sürümle kaydedilir.

| Operatör | ALLOW | DENY | REVIEW |
|---|---|---|---|
| AND | Tüm zorunlu dallar ALLOW ve birleşik bağlam kontrolleri tamamlandı. | En az bir zorunlu dal kesin DENY. | Kesin DENY yok ve bir dal veya birleşik değerlendirme açık. |
| OR | En az bir dal ALLOW, hukuken ve teknik olarak kullanılabilir ve seçimi kaydedilmiş. | Tüm kullanılabilir yollar kesin DENY ve çözülmemiş olası yol yok. | İzin yolu doğrulanmadı, seçim yapılmadı veya kalan yol incelemede. |

Örneğin `MIT OR BSD-3-Clause` için MIT dalı izinli ve seçilmişse seçilen dal, gerekçe, politika sürümü ve bileşen kanıtı kaydedilir. Ham OR ifadesi korunur. `MIT AND BSD-3-Clause` ifadesinde bir dalın onayı diğer dalı ortadan kaldırmaz. Sonuç örnekleri bir politika taslağıdır (RES-004).

## Çıktılar ve ilgili gereksinimler ve kararlar

AST, yöntem karşılaştırması ve politika örnekleri Aday-02, Aday-04, Aday-06, Aday-08, Aday-09 ve Aday-10’u ayrıntılandırır.

## Doğrulama kriterleri

Öncelik ve harf davranışı ilgili Ek B/D ile uyumlu olmalı. AST’nin AND kökü, OR alt ağacı ve üç yaprağı metinde izlenebilmeli.

## Sınırlılıklar

Ayrıştırıcı seçimi veya uygulaması yapılmadı. Politika birleşim tablosu gelecekte değerlendirilecek bir öneridir.

## Kaynakça

[RES-005 kaynak ve erişim kayıtları](spdx-and-osi.md#kaynakça).

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Görev |
|---|---|---|---|
| 0.1 | 2026-12-13 | Araştırma çıktısı incelemeye sunuldu. | RES-005 |
