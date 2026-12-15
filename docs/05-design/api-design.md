# REST API tasarımı

| Alan | Değer |
|---|---|
| Doküman kimliği | DES-005 |
| Başlık | REST API tasarımı |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

## Amaç

Türkçe web istemcisinin analiz oluşturma, bağımlılık inceleme, politika, AI açıklaması, rapor ve geçmiş akışları için sürümlü arayüz tanımlamak.

## Kapsam

Sekiz REST uç noktası, istek/yanıt tipleri, hata ve doğrulama sözleşmeleri. OpenAPI 3.1 belgesi için tasarım girdisi.

## Girdiler

[SRS](../03-requirements/software-requirements-specification.md), [modül sözleşmeleri](../04-architecture/modular-layered-architecture.md), [veri sözlüğü](data-dictionary.md) ve [kullanım senaryoları](../03-requirements/use-cases.md).

## Yöntem

Analiz kaynağını ana kimlik olarak kullan. Anlık görüntü okumalarını ayrı anlaşılır temsillere ayır. Sağlayıcı çağrısı ve hataları açıklama alt kaynağında tut.

## Bulgular veya teknik açıklama

### API-01 — Ortak sözleşme

Taban adres `/api/v1`. Aşağıdaki yollar buna eklenir. Yanıtlar `application/json`, yükleme `multipart/form-data` kullanır. API’de SQLite anahtarları UUID dizgesi, tarih ve zamanlar RFC 3339 UTC dizgesidir. Geçerli UUID ile bulunamayan ya da çağıranın kapsamına girmeyen kaynak 404 döner. MVP varsayılan çalışma projesini kullanır. Bu tasarım yeni hesap veya rol yönetimi eklemez. Birden fazla kullanıcıya açılmadan önce kaynak erişimi ve kurulum sınırı doğrulanmalıdır.

Hata zarfı `{error: {code: string, message: string, fields: FieldIssue[], files: FileStatus[]}}`. `FieldIssue` bir `field`, `code` ve güvenli Türkçe `message` taşır. `FileStatus` bir `file`, `status` ve nullable `reasonCode` taşır. Dosya dışı hatalarda `files` boş, alan hatası yoksa `fields` boş döner. Yığın izi, gizli değer, ham dosya, sağlayıcı ham yanıtı ve iç adres dönmez.

### API-02 — Uç noktalar

Yol değişkeni `{analysisId}` UUID’dir. GET isteklerinde gövde kullanılmaz. Okuma uçlarında 404 kapsam dışı veya bulunamayan analiz anlamına gelir. Ortak 500 beklenmeyen uygulama veya depolama hatasıdır.

| Kimlik | Metot ve yol | İstek | Başarılı yanıt ve beklenen hata |
|---|---|---|---|
| API-201 | `POST /analyses` | `CreateAnalysis` multipart | 201 `AnalysisSummary`, `Location: /api/v1/analyses/{analysisId}`. 400 bozuk multipart, 413 sınır aşımı, 415 içerik türü, 422 geçerli girdi yok veya seçenek hatası. |
| API-202 | `GET /analyses` | İsteğe bağlı `cursor` ve `limit` | 200 `Page<HistoryItem>`, boş geçmişte boş liste. 422 geçersiz sayfalama. |
| API-203 | `GET /analyses/{analysisId}` | Yol kimliği | 200 `AnalysisSummary`. 404 kayıt yok, 422 kimlik biçimi hatası. |
| API-204 | `GET /analyses/{analysisId}/dependencies` | Yol kimliği, isteğe bağlı `cursor` ve `limit` | 200 `Page<Dependency>`. 404 kayıt yok, 422 kimlik veya sayfalama hatası. |
| API-205 | `GET /analyses/{analysisId}/policy` | Yol kimliği, isteğe bağlı `cursor` ve `limit` | 200 `Page<PolicyDecision>`. 404 kayıt yok, 422 kimlik veya sayfalama hatası. |
| API-206 | `POST /analyses/{analysisId}/explanations` | Gövde yok. Analiz kaydından sunucu tarafında asgari özet üretilir. | Sonuç yazıldıysa 201 `ExplanationResult`. Bağlam, erişim, bütçe, sağlayıcı hatası ve içerik reddi ayrı durum kodları olarak gövdededir. 409 aynı analizde devam eden deneme, 404 kayıt yok, 422 kimlik biçimi, 500 yerel işlem hatası. |
| API-207 | `GET /analyses/{analysisId}/explanations/latest` | Yol kimliği | 200 `ExplanationResult` veya `NOT_REQUESTED` görünümü. 404 analiz yok, 422 kimlik biçimi hatası. |
| API-208 | `GET /analyses/{analysisId}/report` | Yol kimliği | 200 `Report`. 404 analiz yok, 422 kimlik biçimi hatası. |

API-206 için kullanıcı yanıtı alamazsa önce API-207 ile deneme durumunu okur. Yeni bilinçli eylem yeni denemedir, aynı analizde eşzamanlı deneme 409 ve `AI_ATTEMPT_PENDING` döner. Bütçe rezervasyonu çağrıdan önce kaydedilir. AI denemesi ya da çıktısı yazılamazsa temel analiz kimliği korunur ve rapor ayrı GET isteğiyle okunabilir. Sağlayıcıya otomatik yeniden istek veya başka sağlayıcıya otomatik geçiş yoktur.

### API-03 — İstek ve yanıt şemaları

| Tip | Alanlar |
|---|---|
| `CreateAnalysis` | `manifest` ve `lockfile`: dosya parçası, ikisi de ayrı ayrı isteğe bağlı, en az biri gerekli. `options`: isteğe bağlı JSON metin parçası. `registryEnrichment` boolean, varsayılan false. `usageContext` varsa nesne. Alanları `targetLicenseExpression` nullable SPDX ifade dizgesi, `integration` nullable `COMBINED`/ `INDEPENDENT`, `distribution` nullable ve tekrarsız `INTERNAL`, `DISTRIBUTED`, `NETWORK_ACCESS` değerleri listesi, `modified` nullable boolean. `INTERNAL` tek başına kullanılır. Yön bağımlılık lisansından hedef lisansa doğrudur. Eksik olgu bilinmiyor olarak taşınır. |
| `AnalysisSummary` | `analysisId`, `createdAt`, `rootName: string?`, `inputMode`, `completeness`, `lockfileVersion: 2\|3\|null`, `fileStatuses: FileStatus[]`, `usageContext: object`, `diagnostics: Diagnostic[]`, `versions: {spdxList, knowledgeBase, ruleSet, policy}`, `reportId`, `aiStatus`. |
| `Diagnostic` | `code`, `message`. Varsa `file`, `dependencyId`, `edgeId` ilgili nesneye bağlanır. Kodlar algoritmadaki kapsam/hata nedenlerini taşır. |
| `Dependency` | `dependencyId`, `name`, `location: string?`, `resolvedVersion: string?`, `sourceKind`, `role`, `flags: string[]`, `metadataStatus`, `incoming: Relation[]`, `evidence: LicenseEvidence[]`, `licenseReferences: LicenseReference[]`, `technicalResult: TechnicalResult`. |
| `Relation` | `edgeId`, `parentDependencyId: UUID?`, `targetDependencyId: UUID?`, `requestedName`, `declaredSpec: string?`, `kind`, `status`, `reasonCode: string?`. Sonucu bulunmayan kenarlar `Report.unresolvedRelations` içinde de okunur. |
| `LicenseEvidence` | `evidenceId`, `sourceKind`, `sourceRef`, `observedVersion: string?`, `observedAt`, `rawDeclaration: string?`, `normalizedExpression: string?`, `expressionTree: object?`, `status`, `reasonCode: string?`. |
| `LicenseReference` | `sectionId`, `spdxId`, `documentVersion`, `sectionKey`, `officialUrl`, `classification: string?`, `permissions: string[]`, `conditions: string[]`, `obligations: string[]`. Kaynak madde kimliği teknik sonuçtaki `sourceSectionIds` ile bağlanabilir. |
| `TechnicalResult` | `status`, `ruleSetVersion`, `rules: {ruleId, direction}[]`, `rationale`, `evidenceIds: UUID[]`, `sourceSectionIds: UUID[]`, `obligations: {action, sectionId, fulfillmentStatus, fulfillmentEvidenceRef}[]`. `fulfillmentEvidenceRef` bilinmiyorsa null. |
| `PolicyDecision` | `dependencyId`, `status`, `policyVersion`, `ruleIds: string[]`, `rationale`, `basis: {evidenceIds, sourceSectionIds}`. Teknik durum bağımlılık temsiline aittir. |
| `HistoryItem` | `analysisId`, `createdAt`, `rootName: string?`, `inputMode`, `completeness`. |
| `Page<T>` | `items: T[]`, `nextCursor: string?`. Geçmiş `createdAt DESC, analysisId DESC`, bağımlılık ve politika `dependencyId ASC` sıralıdır. İmleç opaktır ve sorgu kapsamına bağlıdır. |
| `ExplanationResult` | `analysisId`, `attemptId: UUID?`, `status`, `reasonCode: string?`, `requestedAt: string?`, `finishedAt: string?`, `provider: string?`, `modelId: string?`, `modelRevision: string?`, `schemaVersion: string?`, `explanation: object?`. `explanation` başarıda `{text, claims: [{text, citations: [{sectionId, spdxId, documentVersion, sectionKey, officialUrl}]}]}`. Diğer durumlarda null. `NOT_REQUESTED` yalnız okuma görünümüdür. |
| `Report` | `reportId`, `createdAt`, `schemaVersion`, `analysis: AnalysisSummary`, `dependencies: Dependency[]`, `policyDecisions: PolicyDecision[]`, `unresolvedRelations: Relation[]`, `explanation: ExplanationResult`. İzinli yükleme sınırından gelen tek analize aittir. |

JSON’daki nullable gösterim `?` ile belirtilmiştir. Etiket kümeleri ve AI durumları [veri sözlüğündeki](data-dictionary.md) karşılıkları kullanır. Her karar kaynak ve sürümünü kendi altında taşır. Bilgi tabanı maddeleri sürümlü kaynak referanslarıyla açıklama ve rapora bağlanır.

### Örnekler

Yüklemede yalnız `manifest` parçası ve aşağıdaki `options` metni gönderilsin.

```json
{"registryEnrichment":false,"usageContext":{"targetLicenseExpression":"MIT","integration":null,"distribution":["INTERNAL"],"modified":null}}
```

Oluşturulan manifest-only analizinin 201 yanıtı.

```json
{
  "analysisId":"f4d2c270-1a20-4748-8538-484cf8e6f665",
  "createdAt":"2026-12-15T10:00:00.000Z",
  "rootName":"example-app",
  "inputMode":"MANIFEST_ONLY",
  "completeness":"PARTIAL",
  "lockfileVersion":null,
  "fileStatuses":[
    {"file":"MANIFEST","status":"VALID","reasonCode":null},
    {"file":"LOCKFILE","status":"NOT_PROVIDED","reasonCode":null}
  ],
  "usageContext":{"targetLicenseExpression":"MIT","integration":null,"distribution":["INTERNAL"],"modified":null},
  "diagnostics":[{"code":"MANIFEST_SCOPE_ONLY","message":"Kurulu sürümler ve dolaylı kapsam doğrulanamadı."}],
  "versions":{"spdxList":"example-spdx","knowledgeBase":"example-kb","ruleSet":"example-rules","policy":"example-policy"},
  "reportId":"c265d258-3716-4cb6-9843-348c73e07f74",
  "aiStatus":"NOT_REQUESTED"
}
```

Geçerli girdi kalmadığında 422 yanıtı.

```json
{"error":{"code":"NO_USABLE_INPUT","message":"Analiz için geçerli bir npm dosyası gerekli.","fields":[],"files":[{"file":"MANIFEST","status":"INVALID","reasonCode":"INVALID_JSON"},{"file":"LOCKFILE","status":"NOT_PROVIDED","reasonCode":null}]}}
```

Bir kesinti denemesi kaydedildiğinde API-206 için 201 yanıtı.

```json
{
  "analysisId":"f4d2c270-1a20-4748-8538-484cf8e6f665",
  "attemptId":"85420776-34e4-4cb8-9bb5-6856f962d642",
  "status":"UNAVAILABLE","reasonCode":"PROVIDER_TIMEOUT",
  "requestedAt":"2026-12-15T10:01:00.000Z","finishedAt":"2026-12-15T10:01:01.000Z",
  "provider":"example-provider","modelId":"example-model","modelRevision":null,
  "schemaVersion":"0.1","explanation":null
}
```

### API-04 — Doğrulama ve hata sınırları

- Dosya parçası adları, her parçanın tekilliği, seçenek alanları, boyut ve ayrıştırma sınırları API girişinde denetlenir. Dosya adı veya MIME beyanı içerik doğrulaması yerine geçmez. Desteklenmeyen veya bozuk kilit dosyası ve geçerli manifest birlikte geldiğinde 201 kısmi analiz üretilir. İki geçerli girdi çeliştiğinde 201 `INPUT_CONFLICT` ile yalnız kapsam ve hata raporu üretilir, paket ve politika listeleri boştur.
- Eksik sürüm, desteklenmeyen paket kaynağı ve registry kesintisi kapsam tanısıdır. Bunlar geçerli analiz için HTTP hatası oluşturmaz. Teknik karar veya kurumsal `DENY` de HTTP erişim hatası olarak kodlanmaz.
- AI yanıtları `BLOCKED` (koşul, bütçe, kaynak veya bağlam engeli), `UNAVAILABLE` (sağlayıcı erişimi, kota veya zaman aşımı), `REJECTED` (geçersiz şema veya desteksiz iddia/atıf) veya `SUCCEEDED` olarak ayrılır. İstemci model, sağlayıcı, prompt veya dış adres gönderemez.
- Dosya/istek boyutu, JSON derinliği, sayfa varsayılanı ve üst sınırı, süre, token, bütçe ve tüketim dönemi açık kararlardır. Sınırlar doğrulanmadan canlı sağlayıcı akışı açılmaz. Ortam veya servis sorunu nedeniyle şema/atıf kontrolü yapılamazsa açıklama yayımlanmaz.

## Çıktılar

Sekiz endpoint, ortak veri tipleri ve örnek JSON. URL ve biçim kuralları OpenAPI tanımına girdi sağlar.

## İlgili gereksinimler ve kararlar

MOD-001–MOD-003, MOD-010–MOD-013 ve [RTM](../03-requirements/requirements-traceability-matrix.md#ayrıntılı-tasarım--des-004des-006).

## Doğrulama kriterleri

Hata kodları ve nullable sürüm davranışı algoritmayla uyumlu olmalı. AI servis hatasından sonra aynı kimlikle temel rapor erişilebilir kalmalı. Geçersiz açıklama `explanation` içinde dönmemeli.

## Sınırlılıklar

Endpoint çağrısı ve çalışan OpenAPI doğrulaması yapılmadı. Saklama erişimi ve sayısal sınırlar açık. Örnek sürümler ve sağlayıcı bilgileri temsilidir.

## Kaynakça

[Veri modeli](database-design.md), [manifest algoritması](manifest-dependency-analysis-design.md), [kabul kriterleri](../03-requirements/acceptance-criteria.md).

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Yazar / görev |
|---|---|---|---|
| 0.1 | 2026-12-15 | İlk tasarım incelemeye sunuldu. | DES-005 |
