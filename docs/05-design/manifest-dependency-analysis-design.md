# Manifest ve bağımlılık analizi algoritması

| Alan | Değer |
|---|---|
| Doküman kimliği | DES-006 |
| Başlık | Manifest ve bağımlılık analizi algoritması |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

## Amaç

npm girdilerinden statik, sürüme ve konuma duyarlı bir envanter ve kanıtlanabilir bağımlılık grafı çıkarmak.

## Kapsam

Kök `package.json` ve `package-lock.json` v2/v3, sürüm kanıtı, grafik, isteğe bağlı genel npm metadata erişimi ve kısmi sonuçlar.

## Girdiler

[ADR-001](../adr/ADR-001-manifest-ecosystem.md), [REQ-003](../03-requirements/functional-requirements.md), [RES-007 bağımlılık analizi](../01-domain-research/dependency-analysis-concept.md) ve [veri sözlüğü](data-dictionary.md).

## Yöntem

Girdi doğrulama, konum indeksi, ilişki çıkarımı ve erişilebilirlik ayrı adımlardır. Manifest bildirimi, kilitle doğrulanan sürüm ve registry beyanı ayrı kanıt türleri olarak korunur.

## Bulgular veya teknik açıklama

### ALG-01 — Dosya doğrulama ve kapsam seçimi

1. Dosyayı UTF-8 JSON nesnesi olarak statik ayrıştır. Yinelenen JSON anahtarları ile kullanılan alanların yanlış tipini bildir. Kabul edilen parçalar üzerinden çalış. Dosya içindeki betik, komut, bağımlılık veya URL çalıştırılmaz. Dosya ve işlem sınırları API katmanında uygulanır.
2. Manifestte kök kimliği (varsa) ve `dependencies`, `devDependencies`, `optionalDependencies`, `peerDependencies` map’lerini oku. İsteğe bağlı eksik map’leri boş olarak temsil et. Ham belirtecin aralık, etiket, tam görünümlü sürüm veya desteklenmeyen referans olduğunu ayır. Aynı ad birden fazla türdeyse bir manifest düğümü, tür başına ayrı ilişki kaydı üret. npm optional bildirimi aynı adın runtime bildirimini gölgeliyorsa etkili hedefi optional belirler. Daha az öncelikli bildirimi kanıt olarak koru ve hedef doğrulaması gerektiren durumda `DECLARATION_SHADOWED` ile işaretle.
3. Kilitte `lockfileVersion` kesin tamsayı 2 veya 3 olmalı. `packages` nesnesi ve `packages[""]` kök nesnesi gerekli. V2’nin geriye dönük `dependencies` ağacını ikinci bir envanter olarak kullanma. Karşılaştırılabilir kök adı/sürümü ve etkili kök bağımlılık türü, ad ve ham belirteç beyanlarını kontrol et. Güvenle eşleştirilemeyen kök bilgisine tanı ekle. Açık uyuşmazlıkta dosyaları birleştirme veya çözümlenmiş envanter çıkarma.
4. Geçerli uyumlu çift `LOCKED`. Geçerli yalnız kilit `LOCK_ONLY`, manifest uyumu doğrulanmamış. Geçerli yalnız manifest veya hariç bırakılan geçersiz kilit `MANIFEST_ONLY`. İki geçerli, çelişkili girdi `INPUT_CONFLICT`. Kullanılabilir girdi yoksa analiz reddedilir. Geçersiz manifest ile geçerli kök kilit varsa `LOCK_ONLY` ve manifest hatası döner. `AVAILABLE` yalnız desteklenen dosya kapsamını ifade eder ve eksikler `PARTIAL` olarak görünür.

### ALG-02 — Envanter ve ilişkiler

- Kilitte kökü sanal düğüm olarak temsil et. Boş kök anahtarı paket olarak sayılmaz. Kurulum konumlarının POSIX ayraçlı göreli anahtarlarını doğrula. Fiziksel dosya yoluna erişme. Nokta/üst dizin, mutlak yol veya normalizasyon çakışması varsa kaydı güvenli şekilde dışla ve tanı üret. `node_modules` kurulum anahtarında scoped adı tek paket olarak ayır. Bilinen konumu düğüm anahtarına, tam geçerli kilit sürüm değerini `resolvedVersion` alanına koy. Link/yerel/workspace veya desteklenmeyen referans, doğrulanmış genel paket veya tam kurulum kanıtı olarak kabul edilmez. Güvenli konumu ve bildirim ilişkisini belirlenebildiği kadar koru. Yalnız manifestte `location` ve `resolvedVersion` NULL’dır.
- Aynı ad ve sürüm farklı konumlarda ayrı düğümlerdir. Geçerli eşsiz konum tek düğümdür. Fiilen farklı iki anahtar aynı konuma çökerse tahminle birleştirme. Aynı hedefe giden ayrık bildirim türlerini koru. Tam eş aynı kenar gözlemi bir kez yazılır. Registry isteği gerekirse aynı doğrulanmış ad/sürüm için analiz içinde tek kez planlanabilir.
- İlişkiyi bildiren kök veya paket için kurulum konumu indeksinde en yakından dışa doğru npm yerleşim adaylarını ara. Paketin kendi `node_modules/<name>` konumundan başla, sonra üst paket ortamlarının `node_modules/<name>` konumlarına çık. Scope segmentlerini ve gerçek `node_modules` sınırlarını paket bağlamında ele al. Örnek `node_modules/a/node_modules/b` içinden normal `c` isteği için sırasıyla `node_modules/a/node_modules/b/node_modules/c`, `node_modules/a/node_modules/c`, `node_modules/c`. Peer bildirimi için ilk aday paketin kendi alt dizini yerine paketin barındığı üst kurulum ortamıdır. Belirsiz peer, alias veya link çözümlemesi eksik ilişki olarak kaydedilir.
- İlk mevcut adayın konumunu ve desteklenen semver beyanıyla tutarlılığını kontrol et. Aralığın çözülmesi için yeni kurulum hesaplama. En yakın aday çelişkili veya belirsizse daha uzaktaki bir sürümü tahminen seçme. Hedef ve kapsam doğrulanırsa `CONFIRMED`, yalnız manifest bildirimi ise `DECLARED_ONLY`, hedef veya bağ şüpheliyse `UNRESOLVED` oluştur. Kök kenarının kaynak kimliği NULL, çözülemeyen ilişki hedefi NULL’dır. Paket kaydı ilişkisi bulunmasa da envanterde kalır.
- Doğrulanmış kök kenarları `DIRECT`. Bunlardan doğrulanmış kenarlarla erişilen diğer düğümler `TRANSITIVE`. Hem kök hem dolaylı erişim varsa `DIRECT` öncelikli. Kilitte erişilemeyen düğüm `UNKNOWN`. Manifestte bildirilen kök düğümler `DIRECT`. Dev, optional ve peer işaretlerini dosyadaki kayıt ve belirlenebilir gelen ilişki türlerinden koru. `peerDependenciesMeta` üzerinden bilinen optional peer yokluğu, eksik zorunlu hedefle aynı tanıyı üretmez.

| Gezinme | Değerlendirme |
|---|---|
| BFS | Kökten erişilebilirliği seviye sırasıyla belirler. Doğrudan/dolaylı ayrımını denetlenebilir kılar. Geniş katmanda kuyruk artabilir. |
| İteratif DFS | Erişilebilirlik ve derin dalları incelemek için uygundur. İlk ziyaret sırası en kısa kök uzaklığını garanti etmez. |
| Seçim | Konum indeksinden kenar çıkarıldıktan sonra BFS. Ziyaret kümesi tekrar ve döngüyü sınırlar. BFS konum eşleşmesi veya sürüm seçimi yapmaz. |

### ALG-03 — Sürüme özgü npm metadata ve kanıt

Zenginleştirme talebi varsa yalnız doğrulanmış genel npm kökeni ile geçerli tam `resolvedVersion` birleşiminden istek anahtarı kur. Genel köken için izinli biçime uyan kilit kaydı provenansı gerekir. Belirsiz ana makine, eksik provenans, alias ve linkler için ağ erişimi yoktur. Kayıt içindeki `resolved` alanı güvenilir hedef olarak izlenmez. Sunucu izinli genel npm taban adresinden, scoped adı tek kodlanmış parametre ve tam sürümü ayrı parametre olarak kullanarak sürüme özgü kaydı ister. Yönlendirme izlenmez. Dönen paket adı ve sürümü istek anahtarıyla tam eşleşmeli. `latest`, etiket veya üst düzey farklı sürüm metadata’sı kullanılmaz.

`NOT_FOUND`, `NO_LICENSE`, `UNAVAILABLE` veya `RESPONSE_MISMATCH` ayrı gerekçelerdir ve statik envanter korunur. Zenginleştirme kapalıysa `NOT_REQUESTED`, açık fakat kayıt uygun değilse `INELIGIBLE`. Başarılı metadata `FOUND` olarak işaretlenir. Sürüme bağlı lisans beyanı `rawDeclaration`, `sourceKind`, `sourceRef`, `observedVersion` ve `observedAt` olarak taşınır. Dosya beyanıyla çelişirse ikisini de koru ve `LICENSE_EVIDENCE_CONFLICT` bildir. Projenin kök lisansı bağımlılıklara atanmaz. Doğrudan bildirilen tam sürüm dahil manifest-only analiz registry çağrısı başlatmaz.

### ALG-04 — Sözde kod ve karmaşıklık

```text
dosyaDurumları = girişleriDoğrula(manifest, kilit)
mod = kapsamıBelirle(dosyaDurumları, karşılaştırılabilirKökBeyanları)
eğer mod kullanılamaz ise dosyaHatalarıylaReddet()
eğer mod INPUT_CONFLICT ise kapsamVeTanıDöndür(boşEnvanter)

eğer mod MANIFEST_ONLY ise:
    düğümler, kenarlar = doğrudanBildirimleriKoru(manifest)
aksi halde:
    düğümler, konumİndeksi = kökDışındakiKilitKayıtlarınıOku()
    kenarlar = her bildirim için konumİndeksindeki ilk mevcut adayın kanıtını denetle
    rolleriAta(BFS(sanalKök, doğrulanmışKenarlar), düğümler)

kanıtlar = dosyadakiPaketBeyanlarınıTopla()
eğer izinliZenginleştirmeİstendi ise:
    her eşsiz doğrulanmış genel paketAdı ve tamSürüm için:
        sürümKaydınıİsteVeYanıtKimliğiniDenetle()
        kanıtıVeyaKapsamTanısınıEkle()
döndür mod, dosyaDurumları, düğümler, kenarlar, kanıtlar, tanılar
```

`B` okunan girdi baytları, `V` düğüm sayısı, `E` ilişki bildirimi sayısı, `H` en büyük kurulum derinliği. Konum indeksleme ve hashing için ortalama maliyetle, anahtar oluşturma/karşılaştırma uzunluklarını hariç tutan çözümleme `O(B + V + E·H)` ve BFS `O(V + E)`. Dize maliyeti için oluşturulan konum adaylarının toplam bayt uzunluğu ayrıca eklenir. Birlikte tutulan girdi, indeks, kenarlar, tanılar ve ziyaret kümesi için alan `O(B + V + E)`, dış metadata içeriği hariç. Ağ maliyeti en fazla uygun eşsiz ad/sürüm kadar istek ve alınan yanıtların büyüklüğüne bağlıdır. Ağ gecikmesi bu statik karmaşıklık hesabına dahil değildir.

### ALG-05 — Temsilî örnek ve sınamalar

```json
{"name":"example-app","version":"1.0.0","dependencies":{"a":"^1.0.0","shared":"^1.0.0"}}
```

```json
{
  "name":"example-app","version":"1.0.0","lockfileVersion":3,
  "packages":{
    "":{"name":"example-app","version":"1.0.0","dependencies":{"a":"^1.0.0","shared":"^1.0.0"}},
    "node_modules/a":{"version":"1.1.0","dependencies":{"shared":"^2.0.0"}},
    "node_modules/shared":{"version":"1.2.0"},
    "node_modules/a/node_modules/shared":{"version":"2.1.0"}
  }
}
```

| İlişki | Bildirim | Hedef `location` | `resolvedVersion` | Hedef rolü |
|---|---|---|---|---|
| Kök → a | `^1.0.0` | `node_modules/a` | `1.1.0` | `DIRECT` |
| Kök → shared | `^1.0.0` | `node_modules/shared` | `1.2.0` | `DIRECT` |
| a → shared | `^2.0.0` | `node_modules/a/node_modules/shared` | `2.1.0` | `TRANSITIVE` |

Bu örnekte paket provenansı eksik olduğundan kaynak `UNKNOWN` kalır, istense dahi registry sorgusu açılmaz. Yalnız manifest verilirse iki doğrudan bildirim korunur, konum ve sürüm null, kapsam tanısı `MANIFEST_SCOPE_ONLY` olur.

| Gelecekteki vaka | Beklenen kayıt |
|---|---|
| Bozuk JSON veya tekrar eden anahtar | `INVALID_JSON` veya `DUPLICATE_KEY`. Geçerli başka dosya yoksa `NO_USABLE_INPUT`. |
| V1 veya tanınmayan kilit, manifest geçerli | `UNSUPPORTED_LOCK_VERSION` ve `MANIFEST_ONLY`. |
| Kök beyanları çelişiyor | `ROOT_DECLARATION_MISMATCH`, `INPUT_CONFLICT` ve birleşik düğüm yok. |
| Geçerli yalnız kilit | `LOCK_ONLY` ve `MANIFEST_NOT_VERIFIED`. |
| En yakın aday yok ya da sürüm çelişiyor | `TARGET_NOT_FOUND` veya `TARGET_VERSION_MISMATCH`, `UNRESOLVED`, hedef null. |
| Gömülü link, Git, workspace veya özel registry | `UNSUPPORTED_SOURCE` ve sorgu yok. |
| Zorunlu olmayan peer yok | `OPTIONAL_PEER_ABSENT` ile bilinçli kapsam boşluğu. |
| 404, zaman aşımı, sürüm/isim uyuşmazlığı veya eksik lisans | İlgili metadata durumuyla gerekçeli kısmi çıktı, statik düğümler korunur. |

## Çıktılar

Dosya, graf ve metadata akışlarına ilişkin ALG-01–ALG-05 tasarımı. Envanter, kenar, kanıt ve tanı [veri sözlüğüne](data-dictionary.md) ve [API sözleşmesine](api-design.md) bağlanır.

## İlgili gereksinimler ve kararlar

FR-001–FR-018, NFR-001–NFR-003, NFR-011–NFR-012 ve [RTM](../03-requirements/requirements-traceability-matrix.md#ayrıntılı-tasarım--des-004des-006).

## Doğrulama kriterleri

v2 ve v3’te aynı `packages` kanıtı aynı grafı vermeli. Farklı konumlar korunmalı. Eksik hedef görünür kalmalı, kesin sürüm veya bilinmeyen kenar uydurulmamalı. Registry erişimi sadece izinli tam sürüm adayıyla sınırlı olmalı.

## Sınırlılıklar

npm kurucusunun tüm çözümleme davranışları bu statik MVP’nin kapsamını aşar. Kesin sınırlar, semver doğrulama ayrıntıları ve çalışma zamanı deneyleri açıktır. Örnekler belge verisidir.

## Kaynakça

[ADR-001](../adr/ADR-001-manifest-ecosystem.md), [ekosistem seçimi](../03-requirements/manifest-ecosystem-selection.md), [kabul kriterleri](../03-requirements/acceptance-criteria.md).

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Yazar / görev |
|---|---|---|---|
| 0.1 | 2026-12-15 | İlk tasarım incelemeye sunuldu. | DES-006 |
