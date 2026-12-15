# AI çıktı doğrulama ve güvenlik tasarımı

| Alan | Değer |
|---|---|
| Doküman kimliği | DES-011 |
| Başlık | AI çıktı doğrulama ve güvenlik tasarımı |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

## Amaç

Yalnız şeması, kaynak bütünlüğü ve iddia desteği doğrulanmış açıklamayı yayımlamak. Kesintide çekirdek analizi ve bütçe tutarlılığını korumak.

## Kapsam

MOD-010 yayın kapısı, MOD-011 dış çağrı sınırı, MOD-013 rezervasyon kurtarma ve API-206/207 hata durumları.

## Girdiler

[AI gereksinimleri](../03-requirements/ai-requirements.md), [RES-014](../01-domain-research/ai-reliability-and-evaluation.md), [DD-04](data-dictionary.md#dd-04--açıklama-ve-rapor) ve [DES-010](llm-and-rag-architecture-design.md).

## Yöntem

Aday yanıtı güvenilmeyen veri olarak ele al. Yapı, referans varlığı, içerik desteği ve karar tutarlılığına ayrı kapılar koy. Yarım kalan denemeyi yeni istek başlatmadan uzlaştır.

## Bulgular veya teknik açıklama

### SEC-01 — Şema ve yayın koşulu

Aşağıdaki aday çıktı şeması sürümlü uygulama sözleşmesidir. API yanıt nesnesinin kendisi değildir. Sayısal uzunluk ve boyut üst sınırları onaylı çalışma profilinden gelir.

```json
{
  "type":"object",
  "additionalProperties":false,
  "required":["text","claims"],
  "properties":{
    "text":{"type":"string","minLength":1},
    "claims":{
      "type":"array","minItems":1,
      "items":{
        "type":"object","additionalProperties":false,
        "required":["text","sectionIds"],
        "properties":{
          "text":{"type":"string","minLength":1},
          "sectionIds":{"type":"array","minItems":1,"uniqueItems":true,"items":{"type":"string","format":"uuid"}}
        }
      }
    }
  }
}
```

Sunucu UUID biçimini kaynak eşlemesinden önce doğrular. Boşlukla sınırlı metni, tekrarlı JSON anahtarlarını, boyut ihlalini, beklenmeyen alanları ve kod bloğuyla sarılmış veya parçalı JSON’u reddeder. Sağlayıcının yapılandırılmış yanıt özelliği kullanıldığında da yerel doğrulama uygulanır. Sunucu, geçerli adayın `sectionIds` listesini yetkili kaynak alanlarına çevirir. DB-03’teki `safe_payload` ve `ai_citations` birlikte kaydedilir. API-03, `explanation.claims[].citations[]` alanını bu doğrulanmış kayıtlardan üretir.

### SEC-02 — Atıf varlığı, destek ve karar tutarlılığı

| Kapı | Soru | Başarısızlık |
|---|---|---|
| Yapı | Aday, sürümlü ve kapalı şemaya uygun mu? | `REJECTED / INVALID_OUTPUT_SCHEMA` |
| Atıf varlığı | UUID, bu denemede gerçekten gönderilen listede mi ve madde doğru lisans, sürüm ve kapsamda mı? | `REJECTED / INVALID_CITATION` |
| Kaynak bütünlüğü | Kullanılan pasaj, doğrulanmış madde kaydındaki özetle eşleşiyor mu? Gerekli çapraz referanslar tutarlı mı? | Çağrı öncesi `BLOCKED`, aday denetiminde `REJECTED / SOURCE_INTEGRITY_FAILURE` |
| İddia desteği | Atıfların her biri iddiayla ilgili mi ve iddianın tamamı koşul, kapsam ve istisnasıyla bu pasajlardan çıkarılabiliyor mu? | `REJECTED / UNSUPPORTED_CLAIM` |
| Karar tutarlılığı | Metin kayıtlı etiketi, OR yolunu, kapsamı veya ifa durumunu değiştiriyor ya da kesinlik ekliyor mu? | `REJECTED / DECISION_MISMATCH` |
| Yayın sınırı | Her denetlenebilir lisans iddiası doğrulanmış bir iddia kaydına bağlanıyor mu? | Bağlanamayan metni yayımlama, açıklamayı `REJECTED` yap. |

Destek denetimi iki parçalıdır. Madde ve istisna bağı doğrulanmış aday, MOD-008’in küratörlü izin/koşul/yükümlülük bilgisi ve salt okunur teknik olgularla karşılaştırılır. Sürüm, kapsam, zorunlu eylem ve istisna eşleşmesi belirlenemeyen serbest açıklama reddedilir. Yayımlanan özet metni yalnız doğrulanmış iddialardan sunucu tarafında oluşturulur. Örneğin atfın gönderilmiş listede bulunması, kaynağın farklı kapsamda ileri sürülen bir yükümlülüğü desteklediğini göstermez. Ret sebebi tek başına model kalitesi ölçümü değildir. İddia–atıf doğruluğu ve kaynağa dayalılık, bağımsız etiketli değerlendirmede ayrı ölçülür.

### SEC-03 — Güven sınırları

- Kaynaktan ve dosyadan gelen içerik veri bloğunda tutulur. Sabit yönergeler, izinli maddeler ve şema yapılandırması uygulamanın kontrolündedir. Modelin araç, URL izleme, komut çalıştırma, kayıt yazma veya yeni sağlayıcı seçme yetkisi yoktur.
- Dış istek alanları izin listesiyle belirlenir. Ham dosyalar, özel paket adları, iç adresler, anahtarlar ve aşırı açıklayıcı hata nedenleri dış isteğe veya kalıcı loga alınmaz. Model cevabı ham biçimde saklanmaz. UI doğrulanmış açıklamayı düz metin olarak işler. Sunucuda doğrulanmış resmî bağlantılar dışında model linki etkinleştirilmez.
- Anahtarlar yalnız sunucuya yetkili gizli yapılandırma yoluyla verilir. Repository, SQLite, istemci derlemesi, prompt ve loglara yazılmaz. Yapılandırma eksikse sağlayıcı kapalı kalır. Yetkili erişim ve anahtar değişimi işletim kaydında doğrulanır.
- Geçersiz aday metni, iç sağlayıcı hatası veya hassas veri kullanıcıya dönmez. Türkçe güvenli neden ve deneme durumu gösterilir. Bir hata durumunun teknik veya politika sonucuna dönüştürülmesi engellenir.

### SEC-04 — Yarım kalan deneme ve rezervasyon kurtarma

| Durum | Uzlaştırma ve API davranışı |
|---|---|
| Etkin çalışanı olan `PENDING` | Rezervasyon tutulur. API-207 durumu gösterir. Aynı analiz için API-206 409 verir. |
| Süre dolmuş fakat önceki çağrının durumu belirsiz | Tek yürütücü sınırında çalışan sahipliği sonlandırılır. Geç kalan yürütücünün yeni gönderim veya yayın yapması engellenir. Uzlaştırma kısa işlemde hâlâ `PENDING` olan denemeyi `UNAVAILABLE` yapar ve `finished_at` ile güvenli nedeni kaydeder. |
| Gönderilmediği doğrulandı | `actual_cost_micros = 0` kaydedilir. Rezervasyon kullanılabilir bütçeyi artık düşürmez. Bilinmeyen gönderim 0 kabul edilmez. |
| Güvenilir tüketim bulundu | Doğrulanmış maliyet aynı para birimi ve tarife referansıyla ayrılan tutarın yerine hesaplanır. Tutar üst tahmini aşarsa fark gizlenmez, bütçe kapısı tekrar değerlendirilir. |
| Tüketim kanıtı yok | `actual_cost_micros = null` kalır. Deneme terminal olsa da ayrılan üst maliyet ilgili bütçe hesabında tutulur. Daha sonra doğrulanmış kayıt gelirse aynı deneme kimliğiyle uzlaştırılır. |

İşlem `attemptId` ve beklenen durum üzerinden koşullu yazılır. Geç kalan model sonucu terminal denemeye açıklama ekleyemez. Tekrar kurtarma çift ücret veya çift iade oluşturmaz. Süre eşiği, çalışanın artık etkin olmadığını doğrulama yöntemi ve uzlaştırma kaynağı hedef ortamda doğrulanır. Yeni canlı çağrı yalnız bilinçli yeni kullanıcı işlemi ve güncel bütçe kapısıyla mümkündür. Temel rapor ve geçmiş için rezervasyon beklenmez.

## Çıktılar

SEC-01–SEC-04, yayın denetimleri ve DB-03/DD-04 uyumlu kurtarma yolu.

## İlgili gereksinimler ve kararlar

FR-031–FR-033, NFR-003/004/011/013/014/015, AI-R-006–AI-R-014 ve [RTM](../03-requirements/requirements-traceability-matrix.md#ayrıntılı-tasarım--des-010des-013).

## Doğrulama kriterleri

Yapı, atıf ve destek hataları ayrı vakalar olmalı. Geç yanıt, tekrar uzlaştırma ve belirsiz tüketim çekirdek raporu etkilememeli ve ücretsiz kullanım varsaymamalı.

## Sınırlılıklar

İddia desteği için ilk küratörlü kapsam, sayısal eşikler, işlem sonlandırma ve uzlaştırma kaynağı ortamda doğrulama bekler.

## Kaynakça

[Kabul kriterleri](../03-requirements/acceptance-criteria.md), [DB-03](database-design.md#db-03--işlem-ve-hata-sınırları), [REST sözleşmesi](api-design.md), [AI değerlendirme planı](../01-domain-research/ai-evaluation-plan.md).

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Yazar / görev |
|---|---|---|---|
| 0.1 | 2026-12-15 | İlk tasarım incelemeye sunuldu. | DES-011 |
