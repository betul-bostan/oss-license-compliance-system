# Test ve değerlendirme stratejisi

| Alan | Değer |
|---|---|
| Doküman kimliği | DES-013-TEST |
| Başlık | Test ve değerlendirme stratejisi |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

## Amaç

Aşama 05 tasarımını 68 gereksinim, 39 kabul kriteri ve mevcut risklerden türetilen yürütülebilir doğrulama planına bağlamak.

## Kapsam

Birim, entegrasyon, uçtan uca, kabul, güvenlik, performans ve AI değerlendirme. Planlanan vakalar ve sonraki yürütüm kanıtı ayrı tutulur.

## Girdiler

[SRS](../03-requirements/software-requirements-specification.md), [RTM](../03-requirements/requirements-traceability-matrix.md), [risk kaydı](../03-requirements/risk-register.md), [SCP-007](../03-requirements/project-success-criteria.md), NRM-001–NRM-026, CMP-001–CMP-013 ve DES-001–DES-012.

## Yöntem

Her test ailesi bir grup AC’ye izlenir. Ayrıntılı vaka kimliği, veri ve beklenen sonuç yürütüm öncesinde dondurulur. Beklenen sonuç, uygulamanın ürettiği etiketten bağımsız olarak kaynak ve temsili politika üzerinden belirlenir.

## Bulgular veya teknik açıklama

### TEST-01 — Seviyeler ve kabul kapsamı

| Plan kimliği | Seviye ve kapsanan AC | Odak ve gözlenebilir kanıt |
|---|---|---|
| TP-01 | Birim, entegrasyon, güvenlik. AC-001–AC-009 | v2/v3 aynı envanter, bozuk girdi, uyumsuz kök, yalnız kilit/manifest, güvenilmeyen dosya, boyut sınırı ve izinli graf ilişkileri. npm semver ön sürüm ve aralık varyantları. |
| TP-02 | Entegrasyon, güvenlik. AC-010–AC-012 | Sürüme özgü sahte registry, farklı `latest` kaydı, kimlik/sürüm uyuşmazlığı, 404 ve süre aşımı. Çelişen lisans ve statik envanter korunur. |
| TP-03 | Birim ve veri entegrasyonu. AC-013–AC-015 | NRM-001–NRM-026 izlerini koru. Sabit profil/listede AST, eski eşleme, açık belirsizlik, özel referans, kaynak sürümü ve ücret olgusundan bağımsız sınıf. |
| TP-04 | Birim, entegrasyon ve kabul. AC-016–AC-019 | CMP-001–CMP-013 ve kayıtlı dayanakları üzerinden yön, AND/OR/WITH, sürüm ve bağlam, yükümlülük/ifa, sürümlü politika ve yanlış `ALLOW`. |
| TP-05 | Entegrasyon, güvenlik, AI, uçtan uca. AC-020–AC-024 | Tam madde ve çapraz referans, bozuk bütünlük, iki sahte adaptör, erişim/bütçe kapıları, onaylı bağlam sınırı. AC-021 için ayrıca yetkili canlı sağlayıcı kanıtı. |
| TP-06 | Birim, entegrasyon, güvenlik ve AI. AC-025–AC-031 | Şema, ilgisiz geçerli atıf, desteksiz iddia, karar izolasyonu, sentetik veri sızıntısı işaretleri, bütçe rezervasyonu ve kurtarma, kesinti, bağımsız kalite ölçümü. |
| TP-07 | Entegrasyon, uçtan uca ve kabul. AC-032–AC-035 | Türkçe arayüz, ayrı sonuçlar, kısmi rapor, boş/dolu geçmiş, bulunmayan kayıt, tarihî politika sürümü. |
| TP-08 | Performans, kapsam ve ortam kabulü. AC-036–AC-039 | Çekirdek ve AI zamanları ayrı, zorunlu kabul sonucu ve kaynak satırı kapsamı, temiz ortamda arka uç, ön yüz ve SQLite denemesi. |

Kapsam 39 AC’ye ve RTM üzerinden 39 FR, 15 NFR, 14 AI-R’ye ulaşır. Birim testlerinde statik analiz, SPDX ve kural fonksiyonları, şema ve referans doğrulayıcı bağımsız sınanır. Entegrasyonda geçici SQLite, yerel FastAPI uygulaması ve sahte registry/AI portu kullanılır. Uçtan uca senaryoda web yüklemeden raporun geçmişten açılmasına kadar izlenir. Tekil kabul sonucu, o AC için dondurulmuş bütün zorunlu gözlemlere dayanır.

### TEST-02 — Kritik sınama vakaları

| Vaka kimliği | İlgili plan ve AC | Deney ve beklenen gözlem |
|---|---|---|
| TV-001 | TP-01/07/08, AC-002/009/035/039 | SQLite her bağlantıda FK açık. Farklı analizdeki pakete bileşik kenar FK yazımı reddedilir. Kök ve çözülemeyen hedefin null davranışı, konum tekilliği, geri alma ve tarihî okuma korunur. |
| TV-002 | TP-01/02, AC-002/006/009/010 | Kesin sürüm, aralık, ön sürüm, etiket ve en yakın konum çelişkilerini ayrı dene. En yakın geçersiz aday yerine daha uzaktan tahmin yapılmaz. Manifest-only tam sürüm görünümü registry isteği açmaz. |
| TV-003 | TP-03, AC-013/014 | Parantezli ve parantezsiz AST karşılaştır, WITH kapsamı, `+`, eski/özel kimlik, yanlış girdi ve çelişkili kökeni denetle. |
| TV-004 | TP-04, AC-016/017/018/019 | AND yükümlülük birleşimi ve çatışması, OR kararlı dal gerekçesi, WITH uygulanabilirliği. Teknik ve politika sürümleri ayrı, gerekli bağlam eksik ve geçerli yasak yoksa `REVIEW`. |
| TV-005 | TP-04, AC-019 | Kör referans kümesinde `DENY` ve `REVIEW` beklenen tüm denemeleri say. Yanlış `ALLOW` hedefi sıfır. |
| TV-006 | TP-05/06, AC-020/025/026/031 | Geçerli atıf kimliği ama ilgisiz madde, doğru madde ama yanlış sürüm, bozuk özet, olmayan istisna ve desteklenmeyen iddia farklı reddedilir. Yayımlanan özetin iddiaları doğrulanmış kayda bağlı olmalı. |
| TV-007 | TP-05/06/07, AC-021/022/023/027/028/030 | Sahte sağlayıcıda kesinti, güvenli neden, karar yazma izolasyonu ve sentetik sızıntı işaretlerini denetle. Yetkili canlı koşuda geçerli Türkçe açıklamayı ve ayrı temel raporu kanıtla. |
| TV-008 | TP-06, AC-029/030 | Rezervasyon öncesi yerel hata, çağrı öncesi doğrulanmış kesinti, çağrı sonrasında bilinmeyen tüketim, gerçek maliyet, geç yanıt ve tekrar uzlaştırma. Çift tahsil/iade yok, kısmi rapor erişilebilir, otomatik çağrı yok. |
| TV-009 | TP-07/08, AC-032–AC-036 | Boş, yükleniyor, kısmi, belirsiz, hata ve kesinti durumlarını klavye ile dolaş. Rapor erişimi ve zaman ölçümleri kaydedilir. |

TP-01/02/03 RSK-001/011/012, TP-04 RSK-002/007, TP-05/06 RSK-004/005/006/009/010, TP-07 RSK-002 ve TP-08 RSK-008/012 ile ilişkilidir. Kapsam ve öğrenme riskleri RSK-003/013, taban çizgisi ve teknoloji öğrenme kayıtları üzerinden izlenir. Güvenlik doğrulaması zararsız sentetik girdilerle veri ve yetki sınırına odaklanır.

### TEST-03 — Başarı eşikleri ve ölçüm protokolü

| Kriter | Korunan hedef | Ölçüm |
|---|---|---|
| SUC-001 | Zorunlu kabul vakalarında %100 | Son geçerli koşuda geçen zorunlu vaka / dondurulan zorunlu vaka toplamı. Atlanan, engellenen, koşulmayan veya başarısız vaka geçmez. |
| SUC-002 | Zorunlu kural vakalarında %100 | Beklenen teknik etiket, kurum etiketi ve kanıtı birlikte doğru veren / dondurulan zorunlu kural vakası toplamı. |
| SUC-003 | 0 yanlış güvenli karar | Referansı `DENY` veya `REVIEW` olan denemelerde görünen `ALLOW` sayısı. Payda tüm planlı ilgili denemeler. Çekimserlik için görünür inceleme durumu gerekir. |
| SUC-004 | Yayımlanan AI çıktılarında %100 şema doğrulaması | Bağımsız, sürümlü doğrulamadan geçen / yayımlanan AI çıktısı. Geçersiz yanıtın yayımlanmadığı ayrıca denetlenir. |
| SUC-005 | En az %95 atıf doğruluğu | İlgili iddiayı doğru lisans/sürüm/maddeyle destekleyen atıf / yayımlanan tüm iddia–atıf çiftleri. |
| SUC-006 | En az %90 kaynağa dayalılık | Kaynaklarla gerçekten desteklenen denetlenebilir iddia / yayımlanan bütün denetlenebilir lisans iddiaları. |
| SUC-007 | En az %80 çekirdek satır kapsamı | Zorunlu çekirdek testlerinde yürütülen satır / önceden dondurulmuş çekirdekteki çalıştırılabilir satır. Üretilen dosya ve dış bağımlılık dahil edilmez. |

Boş payda ölçülemedi olarak kaydedilir. AI kabul ve red sayıları ile uygun vakalarda açıklama yayımlama kapsaması birlikte raporlanır. RES-014 karşılaştırmasında aynı doğrulanmış ayırma setinde kural tabanlı, yalnız LLM ve hibrit kollar karşılaştırılır. LLM kollarının ham deney çıktısı çekirdek karara yazılmaz. Beklenen etiketler, referans iddialar ve test girişleri üretim istemi ve RAG deposundan ayrı tutulur. Uyuşmazlığı bağımsız gözden geçirme çözer. Tekrar sayısı, model ayarları ve veri/kaynak sürümü kaydedilir. Metrikler ve paydalar değişmeden kullanıcı raporuna taşınır.

Performans için sabit manifest-only, v2/v3 ve uygun açıklama örnekleri kullanılır. Çekirdek ve AI gecikmeleri ayrı ölçülür. Örnek sayısı, kurulum ve tekrar koşulu, p50/p95, hata ve zaman aşımı sayısı kaydedilir. Eşik ve donanım henüz onaylanmamıştır.

### TEST-04 — Yürütüm önkoşulları ve kanıt kaydı

- Geliştirme ve kabul için onaylı taban çizgisi, hedef işletim sistemi/donanım, Python/Node/SQLite sürümleri ve yama kilitleri kaydedilir. Pytest onaylı arka uç test aracıdır. UI yürütüm ve kapsam araçlarının sürümleri çalıştırmadan önce belirlenir.
- Boyut, derinlik, npm semver profili, SPDX token/derinlik, karar yolu bütçesi, ağ süresi, bağlam/token, sayfa sınırı, bütçe ve tüketim dönemi ilgili geliştirme adımından önce doğrulanır. Sahte adaptörle çalışma, canlı sağlayıcı kabulünün yerine geçmez.
- Canlı çalışmadan önce erişim, seçilen model/yetenek, sağlayıcı tarife ve para birimi, çağrı bütçesi, veri aktarımı ve saklama koşulları doğrulanır. Kaynak listesi, kural ve politika sürümüyle test girdileri sabitlenir.
- Her koşu kaydı vaka kimliği, AC/FR/NFR/AI-R izi, commit, ortam, veri ve kural/politika sürümü, model varsa model/ayar, sonuç, payda ve kanıt konumu taşır. Durumlar bekliyor, geçti, kaldı, engellendi veya atlandı olarak tutulur. Bu tasarım tesliminde tüm yürütüm sonuçları beklemededir.

## Çıktılar

Sekiz test ailesi, dokuz kritik vaka taslağı ve SUC-001–SUC-007 ölçüm planı.

## İlgili gereksinimler ve kararlar

[RTM](../03-requirements/requirements-traceability-matrix.md), [NRM-001–026](../01-domain-research/license-normalization-concept.md#gelecekteki-test-adayları), [CMP-001–013](../01-domain-research/compatibility-rules-concept.md#örnek-kural-kayıtları).

## Doğrulama kriterleri

39 AC plan ailelerinden izlenebilir olmalı. GEÇTİ sonucu ancak koşu, ortam ve kanıt kaydıyla atanabilmeli.

## Sınırlılıklar

Kod, fixture yürütümü ve canlı çağrı yapılmadı. Süre ve bütçe dahil açık eşik değerleri ile gerçek performans sonuçları beklenir.

## Kaynakça

[RES-014 değerlendirme planı](../01-domain-research/ai-evaluation-plan.md), [başarı kriterleri](../03-requirements/project-success-criteria.md), [kabul kriterleri](../03-requirements/acceptance-criteria.md).

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Yazar / görev |
|---|---|---|---|
| 0.1 | 2026-12-15 | İlk tasarım incelemeye sunuldu. | DES-013-TEST |
