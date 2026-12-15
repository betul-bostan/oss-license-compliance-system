# Sistem mimarisi tasarımı

| Alan | Değer |
|---|---|
| Doküman kimliği | DES-001 |
| Başlık | Sistem mimarisi tasarımı |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

## Amaç

Statik npm analizi, karar üretimi, kanıta dayalı AI açıklaması ve analiz geçmişinin sistem sınırlarını tanımlamak.

## Kapsam

MVP için sistem bağlamı, bileşenler, veri akışı, güven sınırları ve hata davranışları. Uç nokta sözleşmeleri, fiziksel veri şeması ve dağıtım topolojisinin işletim ayrıntıları ilgili sonraki tasarım görevlerine bırakılır.

## Girdiler

[SRS](../03-requirements/software-requirements-specification.md), [RTM](../03-requirements/requirements-traceability-matrix.md), [MVP kapsamı](../03-requirements/mvp-scope-definition.md) ve onaylı kapsam taban çizgisi kullanıldı.

## Yöntem

Kullanıcı akışlarını önce statik analiz ve kayıt, sonra isteğe bağlı açıklama olarak modelle. Her dış sınırın hata ve veri aktarım davranışını tanımla. Bileşen sınırlarını gereksinimlerden türet.

## Bulgular veya teknik açıklama

### Sistem bağlamı ve teknoloji tabanı

Yazılım geliştiricisi Türkçe web arayüzünden npm dosyalarını ve desteklenen kullanım bağlamını gönderir, sonuçları ve geçmişi inceler. React/React DOM, TypeScript, Vite ve Tailwind CSS sunum katmanını oluşturur. Node.js ön yüz derleme aracıdır. Python, FastAPI, Pydantic ve Uvicorn tek arka uç uygulamasını çalıştırır. Arayüz REST/JSON üzerinden konuşur, sözleşme OpenAPI ile ifade edilir. Python sqlite3 üzerinden SQLite kullanılır. Pytest arka uç doğrulamasında kullanılmak üzere onaylıdır. Sürüm tabanı ADR-002’de, eksik ortam ve yama doğrulamaları SCP-009’da kayıtlıdır. Tek arka uç dağıtımı, çekirdek kayıt işlemini yerel tutar ve işletim yükünü sınırlar. Yerel SQLite seçimi tek düğüm ve sınırlı yazma yükü varsayımına dayanır. Bağımsız ölçekleme veya çoklu yazar ihtiyacında karar yeniden değerlendirilir.

| Bileşen | Girdi | Çıktı / bağımlılık |
|---|---|---|
| Türkçe web ve API sınırı | Dosyalar, kullanım bağlamı, analiz seçimi | Dosya durumları, ayrıştırılmış sonuç görünümleri ve rapor. API iş akışını çağırır. |
| Analiz çekirdeği | Doğrulanan girdi, izinli npm metadata, lisans veri ve kural sürümleri | Envanter, kanıt, lisans ifadeleri, teknik karar ve yükümlülükler, ayrı kurum kararı |
| Açıklama akışı | Salt okunur teknik özet, doğrulanmış lisans maddeleri, etkin sağlayıcı ayarı | Doğrulanmış Türkçe açıklama veya gerekçeli AI durumu |
| Yerel veri ve geçmiş | Sürümlü kaynaklar, analiz anlık görüntüsü, açıklama durumu | Analiz kimliğine bağlı rapor, geçmiş ve karar dayanağı |
| Harici npm registry | Yalnız uygun genel paket kimliği ve doğrulanmış tam sürüm | Sürüm metadata’sı veya kapsama boşluğu |
| Etkin AI sağlayıcısı | Yetkili ve bütçesi doğrulanmış çağrıda asgari özet ve resmî pasajlar | Doğrulanması gereken yapılandırılmış aday yanıt veya servis hatası |

### Veri akışı ve kararların sahipliği

1. API dosya sınırlarını ve bağlam girdisini denetler. Statik çözümleyici geçerli girdi kapsamını belirler, envanteri ve bilinen ilişkileri çıkarır. Kök kilit dosyasında v2/v3 desteklenir. Karşılaştırılabilir beyanlar uyuşmazsa tek çözülmüş envanter kurulmaz.
2. İstenirse yalnız doğrulanmış genel npm paketi ve tam sürüm harici metadata ile zenginleştirilir. Ham beyan, kaynak, sürüm ve gözlem bilgisi korunur. Çelişki ayrı inceleme gerekçesi olarak kaydedilir.
3. SPDX aşaması kimlik ve ifadeyi sürümlü veriyle normalleştirir. Teknik motor doğrulanmış kanıt ve kullanım yönü üzerinden `COMPATIBLE`, `CONDITIONAL`, `INCOMPATIBLE` veya `UNKNOWN` üretir. Yükümlülük ile ifa kanıtı ayrı tutulur. Kurum motoru kendi sürümlü kurallarıyla `ALLOW`, `DENY` veya `REVIEW` üretir. Doğrulanmış uygulanabilir yasak korunur, gerekli kanıt eksikken güvenli varsayım yapılmaz.
4. Analiz kimliği, zaman, kapsam, kanıt ve karar sürümleriyle çekirdek anlık görüntü kaydedilir. İstek üzerine, SPDX kimliği, lisans sürümü ve madde kimliğiyle doğrulanmış pasajlar bulunur. AI açıklaması ayrı kayıttır. Şema ve getirilen kaynağa dayanak denetiminden geçen içerik yayımlanır. Geçmiş, analiz anındaki kararları açar.

### Güven sınırları

| Sınır | Denetim |
|---|---|
| Tarayıcı → API | Girdiler güvenilmeyen veridir. Boyut, biçim ve yapı sınırları uygulanır. Yüklenen dosyadan komut, bağımlılık veya adres çalıştırılmaz. |
| Arka uç → npm registry | Çıkış yalnız yapılandırılmış genel npm hedefine, uygun kapsam ve sürüm doğrulanınca açılır. Dosyadaki URL veya yönlendirme yeni bir yetki kaynağı oluşturmaz. |
| Kaynak kayıtları → açıklama | Kaynak adresi, sürüm, madde ve bütünlük denetlenir. Pasajlar veri olarak ele alınır. Sağlayıcıya araç veya karar yazma yetkisi verilmez. |
| Arka uç → AI sağlayıcı | Erişim yetkisi, model ve bütçe doğrulanır. Özel paket adı, iç adres, ham dosya ve gizli değerler dış isteğe, loga veya geçmişe taşınmaz. Başka sağlayıcıya otomatik geçiş yapılmaz. |
| Uygulama → yerel depolama | Yazma yalnız arka uç sınırından yapılır. Geçmişin teknik ve politika alanlarına açıklama akışı yazamaz. Saklama süresi ve erişim ayrıntıları açık doğrulamadır. |

### Hata davranışı

| Durum | Davranış |
|---|---|
| Geçersiz dosya, kullanılabilir girdi yok | Dosya bazında Türkçe gerekçe göster, analiz başlatma. |
| Yalnız manifest veya geçerli manifest yanında hatalı kilit | Manifest-only kapsam, ham sürüm belirteçleri, doğrulanmamış kurulu sürüm ve geçişli kapsam, varsa kilit hatası. |
| Yalnız uygun kök kilit | Sınırlı envanter, manifest uyumu doğrulanmadı. |
| Registry hatası veya eksik metadata | Statik envanteri koru ve boşluğun nedenini kaydet. |
| Lisans kanıtı, kural veya gerekli bağlam eksik | Teknik `UNKNOWN`. Politika kendi dayanağına göre belirlenir. |
| Kaynak eksikliği, bütçe/erişim engeli, AI kesintisi veya geçersiz çıktı | AI durumunu ayrı göster, temel raporu erişilebilir tut. Geçersiz yanıtı yayımlama. |
| Geçmişe kayıt yapılamıyor | Kayıt başarısı bildirme, kısmi anlık görüntü bırakma ve kullanıcıya kayıt hatasını göster. |

## Çıktılar

Sistem bağlamı ve hata sözleşmeleri, modül sınırlarının ve [bileşen ile dağıtım diyagramlarının](../05-design/uml-and-process-diagrams.md) girdisidir.

## İlgili gereksinimler ve kararlar

npm ve teknoloji tabanı onaylıdır. GPT-6 Luna birincil, Gemini 3.5 Flash-Lite alternatif adaydır. Yerel Ollama seçeneği donanım ve performans doğrulamasına bağlıdır. [ADR-001](../adr/ADR-001-manifest-ecosystem.md), [ADR-002](../adr/ADR-002-software-technology-stack.md), [koşullu ADR-003](../adr/ADR-003-ai-and-rag-approach.md) ve [RTM tasarım eşleştirmesi](../03-requirements/requirements-traceability-matrix.md#gereksinim-ve-ac--mimari-tasarım).

## Doğrulama kriterleri

Yalnız iki izinli dış servis türü belirlenebilir. Çekirdek kararlar, açıklama ve geçmiş ayrı sorumluluklara izlenebilir. Belirtilen eksik girdi ve dış servis hatalarının her biri tanımlı sonuç davranışına sahiptir.

## Sınırlılıklar

Teknik sonuçlar karar desteği sunar. Sağlayıcı erişimi, bütçesi ve model doğrulaması ile hedef ortam, sürüm yamaları ve dosya, süre, token sınırları açık kalır. Canlı entegrasyon teslimde zorunludur. Tasarım çalışma zamanı doğrulaması içermez.

## Kaynakça

[Kapsam taban çizgisi](../03-requirements/scope-and-technology-baseline.md), [ADR kayıtları](../adr/README.md), [kabul kriterleri](../03-requirements/acceptance-criteria.md).

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Yazar / görev |
|---|---|---|---|
| 0.1 | 2026-12-15 | İlk tasarım incelemeye sunuldu. | DES-001 |
