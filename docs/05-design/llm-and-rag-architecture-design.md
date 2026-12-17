# LLM ve RAG mimarisi tasarımı

| Alan | Değer |
|---|---|
| Doküman kimliği | DES-010 |
| Başlık | LLM ve RAG mimarisi tasarımı |
| Sürüm | 0.2 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-17 |

## Amaç

Kaydedilmiş teknik lisans analizine, resmî maddelerle doğrulanabilen Türkçe açıklama eklemek.

## Kapsam

MOD-010 açıklama akışı, MOD-008 KnowledgeReader, MOD-011 sağlayıcı portu ve MOD-013 deneme kaydı. DB-03 ve API-206/207 sözleşmeleri esas alınır.

## Girdiler

[AI gereksinimleri](../03-requirements/ai-requirements.md), [ADR-003](../adr/ADR-003-ai-and-rag-approach.md), [KB-02](license-knowledge-base-design.md#kb-02--ortak-salt-okunur-erişim) ve [API tasarımı](api-design.md).

## Yöntem

Sürümlü kesin madde erişimi, asgari bağlam, tek etkin adaptör ve doğrulama sonrası yayın. Çekirdek sonuç ile açıklama arasında salt okunur veri akışı kullanılır.

## Bulgular veya teknik açıklama

### LLM-01 — Girdi ve kaynak planı

API-206, kayıtlı `analysisId` alır. İstek gövdesi, kullanıcı promptu, model seçimi veya dış adres kabul etmez. Çekirdek anlık görüntü kaydedilmiş olmalıdır. Teknik sonuç, seçilen lisans/OR yolu ve yapılandırılmış yükümlülük dayanakları salt okunur alınır. Teknik ve politika sonuçları açıklamadan önce belirlenir. Kurum kararı arayüzde kendi yetkili kaydından gösterilir.

1. Çekirdek kararın `sourceSectionIds` ve kayıtlı bilgi sürümünden aday maddeleri çıkar. Her adayı KnowledgeReader üzerinden `(knowledgeVersion, spdxId, documentVersion, sectionKey)` ile doğrula. UUID, resmî adres ve bütünlük bilgisi doğru olan maddeyi bağlama al.
2. Gerekli `REQUIRES_SECTION`, doğrulanmış istisna ve diğer uygulanabilir çapraz referansları izle. Aynı bilgi sürümü ve madde kimliğiyle tekilleştir. Döngü veya eksik zorunlu madde çözülmezse isteği durdur. Bağlamsal maddeler öncelik sırasına göre elenebilir. Ana hüküm ve onu değiştiren ek birlikte korunur.
3. İstem sırası ve her pasajın yerel atıf kimliği kararlı olmalı. Kaynak kimliği, SPDX, belge sürümü ve madde bilgisi doğrulayıcıya birlikte taşınır. Kullanıcıya gösterilen resmî URL’yi sunucu KnowledgeReader kaydından çözer. Model veya kullanıcı tarafından verilen URL takip edilmez.

### LLM-02 — İstem, bağlam ve sağlayıcı sözleşmesi

İstem şablonu sürümlüdür. Sabit yönerge, erişim yetkisi olmayan açıklama rolünü, Türkçe kısa anlatımı, gönderilmiş madde dışında kanıt kullanmama kuralını ve yapılandırılmış çıktı zarfını tanımlar. Ayrı veri blokları onaylı teknik özeti ve kimlikli lisans pasajlarını taşır. Pasajlar veya bileşen verileri yönergeye dönüşemez. Ham dosya, özel paket adı, iç adres, kimlik bilgisi ve sağlayıcı anahtarı gönderilmez.

Bağlam üst sınırına sabit yönerge, teknik özet, pasajlar, sağlayıcı zarfı ve ayrılan çıktı bütçesi birlikte dahil edilir. Onaylı modelin sayımı veya doğrulanmış korumalı üst tahmin kullanılır. Madde sınırları korunur. Gerekli kaynak/istisna çifti sığmazsa azaltılmış kanıtla açıklama yapılmaz ve `BLOCKED` kaydedilir.

| Port öğesi | Anlamı |
|---|---|
| İstek | Sürümlü yönerge, izinli özet, izinli madde listesi, çıktı şeması, bağlam ve süre sınırları |
| Yanıt | Sınırlandırılmış aday JSON, sağlayıcı/model ve varsa sunulan model revizyonu, güvenilir token ve ücret bilgileri veya tipli hata |
| Etkin sağlayıcı | Yalnız sunucu yapılandırmasında onaylı adaptör. Model seçimi ADR-003’te koşullu. Erişim, model ve maliyet doğrulanmadan canlı çağrı açılmaz. |
| Dönüşüm | Aday JSON ve sağlayıcı hataları ortak sözleşmeye çevrilir. Yayımdan önce [DES-011 doğrulaması](ai-output-validation-and-security-design.md) zorunludur. |

Aday JSON yalnız açıklama metni ve atıf kimlikli iddialar içerir. Kabulden sonra API-03 `ExplanationResult` kullanılır. Sağlayıcı kimliği ve sürümü DB-03/DD-04 verisinden üretilir. Tarayıcı, adaptör değişikliğinde sözleşmesini korur.

### LLM-03 — Rezervasyon ve hata akışı

| Adım | Sonuç |
|---|---|
| Etkinleştirme ve ön doğrulama | Yetki, model, gerekli pasaj, bağlam, süre, güncel tarife, bütçe/para birimi ve dönem onaylı olmalı. Kapı sağlanmazsa dış çağrı olmadan `BLOCKED`. |
| Kısa DB-03 işlemi | Aynı analizde `PENDING` kontrolü ile bütçe kontrolü ve rezervasyonu atomik yapılır. Tahmini giriş ve azami çıkışa göre üst maliyet ayrılır. Para tutarı tam sayı mikro birimdir. Belirsiz önceki tüketimler kullanılabilir bütçeyi azaltır. |
| Dış çağrı | Rezervasyon commit’inden sonra yalnız etkin adaptörle çalışılır. Ağ bekleyişi açık SQLite işlemi içinde yapılmaz. |
| Sonuç | Kota, kesinti veya zaman aşımı `UNAVAILABLE`. Çıktı doğrulama hatası `REJECTED`. Başarılı payload ve atıflar aynı işlemde kaydedilince `SUCCEEDED`. Beklemede olan aynı analiz isteği API-206’da 409 verir. |
| Sonuç kaybolursa | İstemci API-207’den en son durumu okur. Arka uç otomatik yeniden gönderim ya da başka sağlayıcıya geçiş başlatmaz. Kurtarma ve tüketim uzlaştırması DES-011’dedir. |

Kaydedilen son açıklama denemesi API-207’de görülebilir. API-208 temel raporu açıklama durumuyla birlikte sunar. Model olsun olmasın, teknik ve politika sonuçları ve önceki karar kanıtı erişilebilir kalır. Yazma veya doğrulama başarısız olursa ham model yanıtı yayımlanmaz.

## Çıktılar

LLM-01–LLM-03, tam eşleşmeli RAG, sağlayıcı portu, çağrı ve yayın kapıları.

## İlgili gereksinimler ve kararlar

FR-029–FR-033, AI-R-001–AI-R-014 ve [RTM](../03-requirements/requirements-traceability-matrix.md#ayrıntılı-tasarım--des-010des-013).

## Doğrulama kriterleri

Yanlış belge sürümü, eksik istisna, belirsiz maliyet ve sağlayıcı kesintisinde açıklama yolu güvenli sonuç vermeli. Temel rapor korunmalı. Canlı entegrasyon kanıtı ayrı testtir.

## Sınırlılıklar

INT-007–009 uygulama notu. API-206 tek etkin adaptöre gider. API-207 ve API-208 kayıtlı açıklamayı sağlayıcı kapalıyken de okuyabilir. Gemini profilinde 24.000 bağlam ve en fazla 4.096 çıktı sınırı yerel korumadır. Zorunlu pasajlar sığmazsa gönderim engellenir. [ADR-003](../adr/ADR-003-ai-and-rag-approach.md) koşulludur. [İnceleme kanıtları](../06-testing/README.md#aşama-08-grup-3) küçük canlı örneği kapsar. Kapsamlı kalite, sürekli erişim ve gerçek tüketim sınırları açıktır.

## Kaynakça

[RAG araştırması](../01-domain-research/rag-architecture-concept.md), [SQLite işlem tasarımı](database-design.md#db-03--işlem-ve-hata-sınırları), [bilgi tabanı](license-knowledge-base-design.md).

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Yazar / görev |
|---|---|---|---|
| 0.1 | 2026-12-15 | İlk tasarım incelemeye sunuldu. | DES-010 |
| 0.2 | 2026-12-17 | Tasarım korunarak uygulama kanıtı ve sınırlar eklendi. | INT-009 |
