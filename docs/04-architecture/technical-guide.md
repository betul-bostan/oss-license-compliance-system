# Teknik rehber · Dosyadan karara

FIN-002 · 0.1 · 19 Aralık 2026 · Sonuç raporu üzerinden kabul edildi

[Kurulum](../07-deployment/README.md) · [Kullanıcı kılavuzu](../08-user-guide/README.md) · [SRS](../03-requirements/software-requirements-specification.md) · [Tasarım taban çizgisi](../05-design/system-design-baseline.md) · [RTM](../03-requirements/requirements-traceability-matrix.md)

## Hangi soruyu yanıtlıyoruz?

Bir geliştirici, dağıtacağı uygulamadaki bir paketin hangi sürümünün hangi lisansla geldiğini, hedef lisansla birlikte kullanım koşullarını ve kurumun hangi noktada inceleme istediğini bilmek ister. Sürüm aralığı, lisans adı ve dağıtım biçimi tek başlarına bu soruları yanıtlamaz. Sistem her adımın dayanağını ve eksiklerini bir analiz kimliği altında saklar.

[MVP](../03-requirements/mvp-scope-definition.md) npm kök dosyalarıyla sınırlıdır. Çıktılar sürümlü teknik bulgu, temsili kurum politikası, isteğe bağlı açıklama, rapor ve yerel geçmiştir. Kaynak kod taraması, tüm paketlerin fiilen kurulduğunun ispatı, SBOM dışa aktarımı ve hukuki uygunluk sertifikası sunulmaz.

## Çalışan teknoloji bileşimi

| Katman | Doğrulanan sürüm | Görev |
|---|---|---|
| Tarayıcı ve derleme | React 19.2.9, TypeScript 5.9.3, Tailwind CSS 4.3.5, Vite 8.4.4 | Bileşen durumu, sözleşme tipleri, görünüm ve geliştirme vekili |
| İstemci araçları | Node.js 26.15.0 LTS, npm 11.21.3 | Kilitli paket kurulumu, node:test ve derleme |
| Sunucu | CPython 3.13.18, FastAPI 0.168.1, Pydantic 2.14.4, Uvicorn 0.57.0 | ASGI, REST, OpenAPI ve tür doğrulama |
| Veri ve ağ | SQLite 3.55.0, HTTPX 0.29.0, node-semver 0.9.1 (Python paketi) | Yerel kalıcılık, sınırlı HTTP istekleri, sürüm karşılaştırması |
| Test | Pytest 9.2.0, coverage.py 7.10.7 | Fikstürler, geçici veritabanları, sahte taşıma ve satır kapsamı |

[Backend kilitleri](../../backend/requirements-dev.txt) ve [istemci kilidi](../../frontend/package-lock.json) yama sürümlerini belirler. Model seçimi [ADR-003](../adr/ADR-003-ai-and-rag-approach.md) kapsamında koşulludur. Gemini ve OpenAI adaptörleri aynı anda çalışmaz. Deney istemleri web uygulamasının parçası değildir.

## Dört katman ve 13 modül

[DES-002](modular-layered-architecture.md) sorumluluk kimlikleri aşağıda çalışan koda bağlanmıştır. Modüller ayrı sunucu gerektirmez. Arayüz HTTP üzerinden konuşur. Uygulama akışları okuyucu ve sağlayıcı sözleşmelerini kullanır. Alan kuralları React, HTTP ve SQLite bağlantılarından bağımsızdır.

| Modül | Katman | Girdi, işlem ve çıktı |
|---|---|---|
| MOD-001 | Presentation | [React formu](../../frontend/src/AnalysisForm.tsx) dosya ve bağlamı toplar. Sonuç ekranları kimliğe göre okur. |
| MOD-002 | Presentation | [FastAPI sınırı](../../backend/app/presentation/analyses.py) başlık, boyut ve alanları denetler. Geçersiz isteği gerekçeli hataya çevirir. |
| MOD-003 | Application | [Analiz akışı](../../backend/app/application/analyze_npm.py) geçerli parçaları seçer ve envanter ile tanıları üretir. |
| MOD-004 | Domain | [npm grafı](../../backend/app/domain/npm_inventory.py) konumlardan düğüm, ilişki ve rol çıkarır. |
| MOD-005 | Domain | [SPDX](../../backend/app/domain/spdx_normalization.py) beyanı kanonik ifadeye veya gerekçeli belirsizliğe dönüştürür. |
| MOD-006 | Domain | [Teknik motor](../../backend/app/domain/compatibility.py) kaynak, hedef ve bağlamdan dayanak ve yükümlülük üretir. |
| MOD-007 | Domain | [Politika](../../backend/app/domain/institution_policy.py) teknik sonucu değiştirmeden ayrı kurum kararı verir. |
| MOD-008 | Infrastructure | [Bilgi deposu](../../backend/app/infrastructure/sqlite_knowledge.py) doğru sürümün doğrulanmış maddelerini sağlar. |
| MOD-009 | Infrastructure | [Registry](../../backend/app/infrastructure/npm_registry.py) uygun tam sürümü sorgular. Hata statik envanteri silmez. |
| MOD-010 | Application | [Açıklama](../../backend/app/application/create_explanation.py) bağlam, rezervasyon ve yayın denetimlerini yürütür. |
| MOD-011 | Infrastructure | [Sağlayıcı seçimi](../../backend/app/infrastructure/provider_configuration.py) ortak isteği etkin ve onaylı adaptöre bağlar. |
| MOD-012 | Application | Rapor ve geçmiş kullanım akışını [analiz uçları](../../backend/app/presentation/analyses.py) ve [okuma işlevleri](../../backend/app/infrastructure/analysis_read.py) birlikte gerçekleştirir. Ayrı rapor servisi yoktur. |
| MOD-013 | Infrastructure | [SQLite kayıt katmanı](../../backend/app/infrastructure/analysis_snapshot.py) analiz anındaki kanıt ve kararları tek işlemde yazar. |

## İstekten geçmişe

[React istemcisi](../../frontend/src/api.ts) iki dosyadan en az birini ve kullanım seçeneklerini FormData ile iletir. Vite geliştirme vekili isteği FastAPI'ye aktarır. Sunucu analizi kaydeder. Tarayıcı dönen kimlikle ayrıntı ekranını açar. Sekmeler ilgili kayıtları okur. Açıklama kullanıcı eylemiyle ayrı başlar.

[REST sözleşmesinde](../05-design/api-design.md) aşağıdaki A, `/api/v1/analyses` yoludur. Kimlik alanı kaydedilmiş analiz UUID'sidir.

| İşlem | Metot ve yol | Girdi ve başarılı sonuç |
|---|---|---|
| API-201 | POST A | multipart manifest veya lockfile, isteğe bağlı options JSON. 201 ve analiz özeti |
| API-202 | GET A | limit ve cursor ile geçmiş, items ve nextCursor |
| API-203 | GET A/{analysisId} | Kapsam, tanılar, bağlam ve sürümler |
| API-204 | GET A/{analysisId}/dependencies | Sayfalı paketler, lisans kanıtları ve teknik bulgular |
| API-205 | GET A/{analysisId}/policy | Sayfalı kurum kararları ve dayanaklar |
| API-206 | POST A/{analysisId}/explanations | Gövdesiz istek, 201 ve deneme durumu. 201 açıklamanın yayımlandığını garanti etmez. |
| API-207 | GET A/{analysisId}/explanations/latest | Son deneme veya NOT_REQUESTED. Model çağırmaz. |
| API-208 | GET A/{analysisId}/report | Kayıtlı analiz, paketler, kurum kararları ve açıklama durumu |

GET başarıları 200 döner. 404 bilinmeyen analiz, 409 bekleyen açıklama, 413 boyut ve 422 kullanılamayan girdi örnekleridir. [Açıklama uçları](../../backend/app/presentation/explanations.py) tek analizde eşzamanlı denemeyi engeller. /health ayrı teknik kontroldür. [Yerel Swagger](http://127.0.0.1:8000/docs) çalışır durumdaki sözleşmeyi gösterir.

## Bir paketin izini sürme

1. **Dosya seçimi.** UTF-8, JSON nesnesi, yinelenen anahtar ve yapı sınırları denetlenir. Yalnız manifestte MANIFEST_ONLY ve çözümlenen sürüm boş kalır. Yalnız kilitte LOCK_ONLY kullanılır. Uyumlu çift LOCKED olabilir. Çelişkide INPUT_CONFLICT ile birleşik envanter engellenir. Kurulum betikleri çalıştırılmaz.
2. **Konum ve sürüm.** [DES-006](../05-design/manifest-dependency-analysis-design.md) kapsamında v2/v3 packages kayıtları konuma göre indekslenir. Aynı adın farklı konumları korunur. En yakın geçerli arama konumu, peer için üst kapsam ve optional önceliği değerlendirilir. BFS ziyaret edilen düğümlerle döngüyü sınırlar. Hazır grafı gezmek O(V+E) zaman alır. Konum arama ve aralık karşılaştırması ayrıca maliyetlidir.
3. **Semver ve kanıt.** [Sürüm karşılaştırması](../../backend/app/domain/npm_semver.py) örneğin ^1.2.0 beyanıyla kilitli 1.3.0 uyumunu sınar. Aralıktan kurulu sürüm seçmez. Yalnız açıkça etkinleştirilirse doğrulanmış genel npm kaynağı ve kesin sürümle metadata istenir. Yanıt adı ve sürümü eşleşmelidir. Dosya ve Registry çelişkisi inceleme gerektirir.
4. **SPDX.** v3.29.0 listesi, doğrulanmış adlar ve eski kimlik eşlemeleri kullanılır. [Sınırlı özyinelemeli ayrıştırıcı](../../backend/app/domain/spdx_parser.py) parantez, sürüm eki ve istisna bağını korur. WITH, AND'den, AND ise OR'dan önce bağlanır. `MIT OR Apache-2.0 AND BSD-3-Clause` ifadesinin ikinci dalı iki koşulu birlikte taşır. Belirsiz GNU GPL beyanına sürüm uydurulmaz. Liste üyeliği kural desteğini garanti etmez.
5. **Yönlü değerlendirme.** [Kural kümesi](../../backend/app/domain/technical_rules.py) compatibility-1.0.1, bağımlılıktan hedefe doğru uygulanır. AND ortak yükümlülükleri, OR uygulanabilir yolları, WITH kanıtlı istisna kapsamını gerektirir. Seçim teknik öncelik ve eşitlikte özgün dal sırasıyla kaydedilir. Eksik kapsam veya yol sınırı UNKNOWN üretebilir.
6. **Politika.** Örnek projede MIT → GPL-3.0-only birleşik dağıtımı CONDITIONAL olabilir. Bildirimin korunduğuna dair doğrulanmış ifa yoksa POL-EX-001@0.1 REVIEW verir. Doğrulanmış yasak DENY, yeterli teknik dayanak, koşullar ve uygulanabilir izin ALLOW verebilir. Bu sonuçlar ters yön için kullanılamaz.

## SQLite ve geçmiş bütünlüğü

[Veri sözlüğü](../05-design/data-dictionary.md) ve [uygulanan şema](../../backend/app/infrastructure/analysis_schema.sql) birlikte okunur. Temiz örnekte 12 tablo gözlendi.

| Bağ | Saklanan bilgi |
|---|---|
| projects → analyses → reports | Birçok analiz, analiz başına tekil rapor, bağlam ve sürüm anlık görüntüsü |
| analyses → dependencies → dependency_edges | Konumlar ve aynı analize bağlı ilişkiler. Bileşik yabancı anahtarlar başka analizin düğümünü engeller. |
| dependencies → license_evidence, compatibility_results, policy_decisions | Beyan, gözlem sürümü, teknik ve kurum sonuçları |
| license_entries → license_sections | Her sürümde 12 lisans ve bir istisna. kb-1.0.0 ve kb-1.1.0 ayrı tutulur. |
| analyses → ai_attempts → ai_citations | Deneme, rezervasyon, durum ve yayımlanan iddiaların madde bağları |

[KnowledgeReader sözleşmesi](../../backend/app/domain/knowledge.py) sürüm, SPDX kimliği ve madde ile okur. [Bilgi tabanı tasarımı](../05-design/license-knowledge-base-design.md) kaynak geçmişi ve SHA-256 kontrollerini açıklar. Eksik veya bozuk madde başka sürümle doldurulmaz. Analiz yazımı hata alırsa geri alınır. AI rezervasyonu ve sonuç kaydı ayrı işlemlerdir. Dış çağrı boyunca yazma kilidi tutulmaz.

## Kaynak destekli açıklama

[Metadata tabanlı RAG](../../backend/app/application/rag_context.py) gerekli maddeleri, istisnaları ve çapraz bağları tekilleştirir. Vektör deposu veya embedding kullanılmaz. Bağlam sığmazsa zorunlu kanıt atılmaz, açıklama engellenir. Sağlayıcı yalnız sınırlı karar özeti ve izinli kaynak verisini alır. Ham dosya ve gizli anahtar isteme girmez.

[tr-1.1 istemi](../../backend/app/application/llm_port.py) modelden her kaynak için izinli Türkçe ifadelerden seçim ister. [Gemini adaptörü](../../backend/app/infrastructure/gemini_provider.py) yapılandırılmış JSON bekler. Pydantic alanları, iddia metni, bölümün erişilen kümede bulunması, metin ile kaynak eşleşmesi ve yayın öncesinde bütünlük kontrol edilir. Yerel özet çekirdeğin kararlarından türetilir. Şema geçerliliği bağımsız bilimsel doğrulama sağlamaz.

[İstemci](../../frontend/src/explanationApi.ts) yalnız doğru analizde SUCCEEDED durumunu, geçerli içerik ve izinli HTTPS bağlantılarıyla yayımlar. BLOCKED, UNAVAILABLE veya REJECTED durumunda temel rapor okunabilir. Belirsiz tüketim otomatik geri ödenmez. [Güvenlik sınırları](../05-design/ai-output-validation-and-security-design.md).

## Kanıt ve sınırlılıklar

[Strateji](../06-testing/test-strategy.md) birim, entegrasyon, tarayıcı, güvenlik ve kabul kanıtlarını ayırır. Temiz teslim kopyasında 348 backend, 29 frontend testi ve derleme geçti. [Aşama 09 ölçümünde](../06-testing/final-test-evaluation.md) çekirdek %95,14, geniş kapsam %95,28, REST 8/8, izlenebilirlik 68/68, kural 15/15 ve yanlış ALLOW 0/14. Önceki 82 paketli yerel analizde p50 115,139 ms ve p95 265,030 ms. Tarayıcı ve canlı model süreleri hariçtir.

39 kriterden 29'u karşılandı. Ücret örneği, kaynak talimatı, kalıcı günlük denetimi, sınır değerleri, AI kalite ve gecikme ölçümleri ile hedef ortam kabulü açık. [Tam liste](../06-testing/acceptance-status.csv). INT-006'daki tek canlı örnek dört atıf içerir. [RES-014 pilotunda](../06-testing/academic-pilot.md) yayımlanmış açıklama ve karşılaştırılabilir çift yoktur. İki bağımsız insan incelemesi yapılmadı. Hibrit üstünlüğü kanıtlanmadı. Test teslimi kabulü nihai sistem kabulü sağlamaz.
