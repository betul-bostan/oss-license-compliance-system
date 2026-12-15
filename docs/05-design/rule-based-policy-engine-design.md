# Kural tabanlı teknik uyumluluk ve politika motoru tasarımı

| Alan | Değer |
|---|---|
| Doküman kimliği | DES-009 |
| Başlık | Kural tabanlı teknik uyumluluk ve politika motoru tasarımı |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

## Amaç

Sürümlü ve yönlü lisans kurallarından teknik sonuç üretmek, ardından kurum politikasını kendi kuralları ve kanıtıyla ayrı değerlendirmek.

## Kapsam

MOD-006 ve MOD-007, SPDX AST bileşimleri, kural önceliği, yükümlülükler, karar kaydı ve hata davranışları. Örnekler uygulamaya etkin kural yüklemez.

## Girdiler

[RES-004 uyumluluk matrisi](../01-domain-research/license-compatibility-matrix.md), [CMP-001–CMP-013 örnekleri](../01-domain-research/compatibility-rules-concept.md), [OpenChain yönetişim akışı](../01-domain-research/governance-workflow-concept.md), [SRS](../03-requirements/software-requirements-specification.md) ve [DD-03](data-dictionary.md#dd-03--kanıt-bilgi-tabanı-ve-karar).

## Yöntem

Kanonik SPDX AST ve doğrulanmış kaynak maddeleriyle önce teknik yolu değerlendir. Kurum politikası yalnız ortaya çıkan bulgu, aynı bağlam ve kendi kanıtlarıyla karar verir.

## Bulgular veya teknik açıklama

### RULE-01 — Sürümlü kural paketi

| Alan | Teknik paket | Kurum politikası paketi |
|---|---|---|
| Paket ve kural kimliği | `schemaVersion`, `ruleSetVersion`, `ruleId`, `revision`, `knowledgeVersion` ve uyumlu SPDX liste sürümü | `schemaVersion`, `policyVersion`, `ruleId`, `revision`, kurum kapsamı |
| Eşleme | `sourceLicense → targetLicense` yönü, kesin lisans/belge sürümü, kapsam ve varsa doğrulanmış ek | Karar kapsamı, teknik bulgu türü ve doğrulanmış kurum olguları |
| Ön koşul | Veri türü belirtilmiş olgular için sınırlı `ALL`, `ANY`, `NOT`, eşitlik ve küme üyeliği. Eksik değer bilinmiyor. Koşul ifadesi çalıştırılabilir kod içermez. | Aynı sınırlı koşul modeli, kurum belgesi ve kontrol kanıtı |
| Öncelik | Tamsayı `priority`, büyük değer önce. İstisna temelli kural yalnız doğrulanmış kapsam için öncelik alabilir. | Doğrulanmış açık `DENY` ilk güvenlik kapısı. Diğer uygulanabilir kurallar için tamsayı öncelik. |
| Sonuç | Teknik etiket, gerekçe, gerektiğinde seçilen sürüm/dal, dayanak maddeleri, yükümlülük listesi | Kurum etiketi, gerekçe, politika kural kimliği ve dayanak |
| İz | Gerekli bilgi maddesi anahtarları ve varsa araştırma kaynak referansları | Politika kaynağı, teknik kanıt/madde referansları ve kurum kontrolü |

Paket yükleme önkoşulları, tekil kural kimliği, sabit ve bilinen sürüm, geçerli yön, kapalı koşul sözlüğü ve gereken kaynak maddeleridir. Aynı kapsam ve öncelikte açıkça çelişen sonuçlar etkinleştirilmez. Çalışma sırasında beliren eş öncelikli çakışma, farklı sonuç veya bağdaşmayan yükümlülük doğuruyorsa gerekçeli belirsizlik üretir. Kural kimliği, eşdeğer sonuçları sıralamak ve izlemek için kullanılır. Çelişkiyi çözmek için kullanılmaz.

Eşleme bağlamı hedef SPDX, birleşim, dağıtım ve değişiklik bilgilerini API-03’ten alır. Kural ek olarak ikili/kaynak dağıtım, bağlantı, NOTICE, ayrı izin veya teslim kanıtı istiyorsa ancak doğrulanmış girdi varsa bu olgu bilinir. Mevcut API’nin sunmadığı bilgi bilinmiyor kalır. Paket adı, lisans ailesi, fiyat, AI yanıtı veya varsayılan kullanım senaryosu kanıt yerine geçmez. Ters yön ancak ayrı kaynaklı kural varsa değerlendirilir. Eşit kimlik veya eski ad eşlemesi tek başına teknik karar üretmez.

Temsilî teknik kural şekli aşağıdadır. Sürüm etiketleri yer tutucudur. Üretim paketi, gerçek sürüm ve madde UUID eşlemesini etkinleştirme öncesinde doğrular.

```json
{
  "schemaVersion":"0.1",
  "ruleSetVersion":"example-rules",
  "knowledgeVersion":"example-knowledge",
  "spdxListVersion":"3.29.0",
  "ruleId":"CMP-001",
  "revision":1,
  "priority":100,
  "direction":{"source":"MIT","target":"GPL-3.0-only"},
  "when":{"all":[
    {"fact":"integration","op":"EQ","value":"COMBINED"},
    {"fact":"distribution","op":"CONTAINS","value":"DISTRIBUTED"},
    {"fact":"distributionForm","op":"EQ","value":"SOURCE"}
  ]},
  "outcome":"CONDITIONAL",
  "rationale":"MIT bildirimi ile birleşik çalışmanın GPLv3 kaynak dağıtımı şartlarını koru.",
  "sourceSections":[
    {"spdxId":"MIT","documentVersion":"example-snapshot","sectionKey":"permission-notice"},
    {"spdxId":"GPL-3.0-only","documentVersion":"3.0","sectionKey":"5"}
  ],
  "obligations":[
    {"action":"KEEP_MIT_NOTICE","sourceSection":0},
    {"action":"MEET_GPL_SOURCE_DISTRIBUTION_TERMS","sourceSection":1}
  ]
}
```

Paket sürümleri ve kural kimlikleri boş olmayan dizgeler, `revision` pozitif tamsayı, `priority` tamsayıdır. Örnekteki `sourceSection` sıfır tabanlı madde dizini, etkinleşirken doğrulanır ve UUID’ye bağlanır. Kurum paketi aynı koşul zarfını kullanır, yön alanı yerine `scope` ve gerekçeli etki için `policySourceRef` taşır. Dayanak ve koşul karşılanmadan yalnız `outcome` alanına bakılarak karar verilmez.

### RULE-02 — Teknik değerlendirme ve ifade bileşimi

Ön koşul sonucu `TRUE`, `FALSE` veya `UNKNOWN` olur. `FALSE` kuralı uygulanamaz kılar. `UNKNOWN` olan aynı veya daha yüksek öncelikli aday, bilinen kuralın sonucunu veya yükümlülüklerini değiştirebiliyorsa seçim durur. Eksik temel olgu `UNKNOWN` üretir. `CONDITIONAL` için dayanağı doğrulanmış izin yolunun ve açıkça belirtilen koşullarının bulunması gerekir.

| Durum | Teknik çıktı ve davranış |
|---|---|
| Dayanak ve yön doğrulanmış, koşullar birlikte uygulanabilir | `COMPATIBLE`. Uygulanabilir hükümleri ve dayanağı yine kaydet. |
| Dayanaklı izin yolu belirli, uygulanacak koşul veya doğrulanacak ifa var | `CONDITIONAL`. Eylem, tetikleyici, madde ve ifa durumunu kaydet. |
| Doğrulanmış kapsamda gerekli koşullar beraber karşılanamaz | `INCOMPATIBLE`. Belirleyici engeli ve dayanağını kaydet. |
| Eksik kural, bozuk kaynak, kanıt/bağlam/istisna belirsizliği veya çakışma | `UNKNOWN`. Eksik olguyu veya kural çatışmasını gerekçelendir. |

- **AND.** Bütün gerekli şartlar seçilen tek yol üzerinde beraber değerlendirilir. Kesin engel tüm olası tamamlamaları etkiliyorsa `INCOMPATIBLE`. Aksi halde zorunlu dal belirsizse `UNKNOWN`. Uyumlu dalların yükümlülükleri kapsam, eylem ve maddeye göre birleştirilir. Aynı eylemin farklı dayanakları korunur. Ayrı ayrı izinli dalların şartları birlikte çelişirse doğrulanmış çatışma `INCOMPATIBLE`, çözümlenmemiş çatışma `UNKNOWN`. Bütün şartlar bağdaşırsa varsa koşullu yolu `CONDITIONAL` olarak taşı.
- **OR ve sürüm seçeneği.** Kaynak veya hedef ifade OR ise doğrulanabilir alternatifleri dal sırasıyla değerlendir. Her alternatif tüm ilgili AND gereksinimlerini ve WITH bağını koruyan tek bir yol olmalı. Ayrı alt değerlendirmelerden birbirine uymayan dallar birleştirilmez. Doğrulanmış `COMPATIBLE` yolu önce, doğrulanmış `CONDITIONAL` yolu sonra değerlendir. Aynı etiketli uygun yollar için özgün ifade sırası ve ardından kanonik anahtar kararlılık sağlar. Tamamı doğrulanmış biçimde elenirse `INCOMPATIBLE`. Başarı yok, bir aday hâlâ belirsizse veya değerlendirme tamamlanamadıysa `UNKNOWN`. `+` veya `or-later` ancak bildirimin ve kaynakların izin verdiği belgelenmiş sürümlere açılır. Son sürüm otomatik seçilmez.
- **WITH.** İstisna veya ek metnini ana lisans ve bileşen kapsamıyla birlikte değerlendir. Liste kimliği, metin ve somut uygulanabilirlik doğrulanmalıdır. Ek belirsizse `UNKNOWN`. Bir kural temel hükme ancak etkinin uygulanmadığını doğrulayıp bu olguyu açıkça kapsıyorsa dönebilir. Metindeki yükümlülükleri otomatik kaldırma.

OR seçiminde taraf ve dal yolu, seçilen sürüm, neden, incelenen alternatiflerin sonuçları ve gerekli dayanaklar DD-03’teki `rationale`, `rules`, `evidence_ids` ve `source_section_ids` alanlarında kaydedilir. API-03 mevcut sonuç yapısını korur. Kurum politikası farklı bir yol gerektirirse mevcut teknik seçimi yeniden yazmaz. Yeni, yetkili bağlam ayrı analizde değerlendirilebilir. Gerekli yürütüm sınırı aşılırsa tam değerlendirilmemiş alternatifler varsayımla onaylanmaz. Açık bir teknik yol kaydedilebilirse diğer dalların tamamlanmama nedeni raporlanır.

### RULE-03 — Kurum kararı ve ifa

| Öncelik | Gözlem | Politika kararı |
|---|---|---|
| 1 | Mevcut senaryoya uygulanabildiği doğrulanan açık kurum yasağı | `DENY`. Kesin yasağın kendi politika dayanağı kaydedilir. |
| 2 | Kanıt veya kapsam eksik, olası yasak çözümlenmemiş, teknik sonuç `UNKNOWN`, şart/ifa açık veya politika çakışmalı | `REVIEW`. Eldeki ve eksik kanıt ayrılır. |
| 3 | Seçilen teknik yol uygulanabilir, gerekli koşul ve ifa kanıtları mevcut, sürümlü kurum izni uygulanabiliyor | `ALLOW`. Gerekçe yalnız analizdeki bağlamı ve yolu kapsar. |
| 4 | Açık izin dayanağı yok veya teknik engel için uygulanabilir özel politika yasağı yok | `REVIEW`. Teknik engel aynı statüsüyle görünür. |

Yükümlülük tespiti ifa kanıtı değildir. `obligations` öğesi eylem, kaynak maddesi, ifa durumu ve varsa kanıt referansı taşır. Kanıt yoksa `UNVERIFIED` ve null referans kullanılır. İfa doğrulandıysa `VERIFIED`, belirli ihlal doğrulandıysa `NOT_FULFILLED`. Henüz belirlenebilir bir tetikleyici yoksa gerekçe yazılır ve yükümlülük tamamlanmış sayılmaz. Politika dayanağı teknik kural ve AI açıklamasından ayrı saklanır. `REVIEW` manuel inceleme gereksinimini gösterir. Yeni kanıt önceki kararın üstüne yazılmaz. OpenChain örneği kurumsal yönetişim sürecini gösterir, zorunlu bir lisans listesi belirlemez.

### RULE-04 — Sözde kod ve örnek değerlendirme

```text
anlıkSürüm = spdxListesi, bilgiSürümü, kuralPaketi, kurumPolitikası
kanıt = aynı bağımlılık ve sürümün çözümlenmiş lisans beyanı
eğer gerekli kanıt eksik ise teknik = UNKNOWN ve açık gerekçe
aksi halde:
    adaylar = kaynakHedefASTYolları(kanıt.ast, hedef.ast, kullanımBağlamı)
    her aday için:
        yönlüKurallarıVeKaynaklarıBul(aday, anlıkSürüm)
        önKoşulVeÖnceliğiDenetle()
        birlikteUygulanabilirliğiVeYükümlülükleriDeğerlendir()
    teknik = seçilenTamYolVeyaGerekçeliBelirsizlik(adaylar)
politika = doğrulanmışYasakVeyaİzinYaDaİnceleme(teknik, kurumPolitikası, kanıt)
teknik ve politika kayıtlarını ayrı alanlara yaz
açıklama isterse yalnız salt okunur anlık sonuç ve doğrulanmış dayanak ver
```

Kaynak bileşen bildirimi `MIT OR GPL-2.0-only`, hedef `GPL-3.0-only`. Tasarım vakasında birleşik çalışmanın kaynak dağıtımı ve yeniden lisans yetkisinin bulunmadığı doğrulanmıştır. MIT dalı, izin ve bildirim şartları korunursa CMP-001 ile `CONDITIONAL`. GPL-2.0-only dalı CMP-005’in verilen bağlamında `INCOMPATIBLE`. MIT dalı seçilir, `OR[0]`, CMP-001, koşul ve diğer dalın elenme gerekçesi kaydedilir. Bildirimin fiilen eklendiğine dair kanıt yoksa ifa `UNVERIFIED`, kurum kararı `REVIEW`. Bu belgede temsili olgular kullanıldı. Aynı olgular uygulamaya verilmezse eksik kapsam `UNKNOWN` kalır. [CMP-001 ve CMP-005 dayanakları](../01-domain-research/compatibility-rules-concept.md).

| Hata veya sınır vakası | Beklenen davranış |
|---|---|
| Uyuşan kural yalnız ters yönde | `UNKNOWN`, varsayılan karşılıklılık yok |
| AND içinde ayrı ayrı açık yolların yükümlülüğü birlikte çakışıyor | Doğrulanmış bağdaşmazlık varsa `INCOMPATIBLE`. Kanıt eksikse `UNKNOWN`. |
| OR’da bir dal elendi, diğerinin istisnası doğrulanamadı | `UNKNOWN`, gerekçe ve açık istisna kaydedilir. |
| Eksik kural/bağlam ve kanıtlanmış kurum yasağı | Teknik `UNKNOWN`, kurum `DENY`. |
| Eş öncelikli teknik hükümler çelişiyor | Teknik `UNKNOWN`; kanıtlı bağımsız yasak yoksa kurum `REVIEW`. |
| Kullanılan kaynak yanlış sürüm veya bütünlük doğrulaması başarısız | Etkilenen teknik yol belirsiz, doğrulanmamış madde açıklamaya gönderilmez. |
| AI çıktısı durum değiştirmeye çalışıyor veya doğrulama başarısız | Açıklama reddedilir. Çekirdek kayıt ve rapor korunur. |

Kural araması yön ve kapsam anahtarlarıyla daraltılabilir. Alternatif yolların birleşimi en kötü durumda üstel büyüyebilir. Bütün ifadeyi açıp kopyalamadan doğrulanabilir yolları sırayla değerlendir. Yürütüm ve dal sınırları açık kararlardır.

## Çıktılar

RULE-01–RULE-04, ayrı teknik/politika sonuçları ve mevcut karar kayıtlarına uyumlu OR seçimi.

## İlgili gereksinimler ve kararlar

FR-021–FR-028, FR-032, NFR-004, NFR-008, NFR-012, AI-R-010 ve [RTM](../03-requirements/requirements-traceability-matrix.md#ayrıntılı-tasarım--des-007des-009).

## Doğrulama kriterleri

Yön, öncelik, AND/OR/WITH, şart tespiti ve ifa farkı, bağımsız yasak ve yanlış ALLOW senaryoları AC-016–AC-019 ile izlenebilir olmalı. AI karar izolasyonu AC-027 üzerinden korunmalı.

## Sınırlılıklar

Örnekler araştırma ve tasarım düzeyindedir. Etkin kural/politika paketi, desteklenen kullanım olguları ve yürütüm sınırları henüz doğrulanmadı.

## Kaynakça

[OpenChain yönetişimi ve SRC-047](../01-domain-research/governance-workflow-concept.md), [uyumluluk matrisi](../01-domain-research/license-compatibility-matrix.md), [bilgi tabanı tasarımı](license-knowledge-base-design.md), [REST API](api-design.md).

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Yazar / görev |
|---|---|---|---|
| 0.1 | 2026-12-15 | İlk tasarım incelemeye sunuldu. | DES-009 |
