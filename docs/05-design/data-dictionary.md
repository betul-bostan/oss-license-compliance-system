# Veri sözlüğü

| Alan | Değer |
|---|---|
| Doküman kimliği | DES-004-DICT |
| Başlık | Veri sözlüğü |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

## Amaç

SQLite alanlarının anlamını, null davranışını ve REST ile algoritma arasındaki ortak veri tiplerini belirlemek.

## Kapsam

DES-004 kapsamındaki 12 fiziksel tablo, anahtar ve alan şemaları. Alanlar uygulama sözleşmesidir.

## Girdiler

[SQLite veri tabanı tasarımı](database-design.md), [SRS](../03-requirements/software-requirements-specification.md) ve [ADR-002](../adr/ADR-002-software-technology-stack.md).

## Yöntem

Veri türleri varsayılan olarak zorunludur. Bir alanın türü yanında `?` varsa SQL NULL alabilir. Anahtarlara, etiketlere ve yapılandırılmış alanlara denetim kuralları atanır.

## Bulgular veya teknik açıklama

### DD-01 — Ortak türler

`ID` = `TEXT`, sunucu üretimli UUID. `TIME` = `TEXT`, UTC ve sabit milisaniye hassasiyetinde RFC 3339. `JSON` = `TEXT`, sözleşmedeki JSON nesnesi veya listesi. `BOOL` = `INTEGER`, 0 veya 1. `INT` = `INTEGER`, aksi belirtilmedikçe sıfır veya pozitif. `TEXT` zorunlu olduğunda boş kimlik veya boş etiket kabul edilmez. Açıkça yok alanlar `null`, bilinen boş listeler `[]` olarak döner. Belgede A=birincil anahtar, B=benzersiz, FK=yabancı anahtar olarak kullanılır. Aşağıdaki tüm birincil anahtarlar NOT NULL’dır.

### DD-02 — Proje ve envanter

| Tablo | Alanlar ve tipleri | Anahtar, null ve anlam |
|---|---|---|
| `projects` | `id ID`, `display_name TEXT` | A `id`. MVP’de kurulumun varsayılan projesi. Çoklu proje API’si yok. |
| `analyses` | `id ID`, `project_id ID`, `created_at TIME`, `root_name TEXT?`, `input_mode TEXT`, `completeness TEXT`, `lockfile_version INT?`, `file_statuses JSON`, `usage_context JSON`, `diagnostics JSON`, `spdx_list_version TEXT`, `knowledge_version TEXT`, `rule_set_version TEXT`, `policy_version TEXT`, `core_duration_ms INT` | A `id`. FK `project_id → projects.id`. Mod: `LOCKED`, `LOCK_ONLY`, `MANIFEST_ONLY`, `INPUT_CONFLICT`. Kapsam: `AVAILABLE`, `PARTIAL`, `CONFLICT`. `AVAILABLE` desteklenen dosya kapsamına ilişkindir. Manifest-only ve lock-only `PARTIAL`, uyuşmazlık `CONFLICT` olarak kaydedilir. `lockfile_version` yalnız kullanılan kilit için 2 veya 3. `root_name` yalnız izinli, bilinen kök adı. |
| `dependencies` | `id ID`, `analysis_id ID`, `node_key TEXT`, `name TEXT`, `location TEXT?`, `resolved_version TEXT?`, `source_kind TEXT`, `role TEXT`, `flags JSON`, `metadata_status TEXT` | A `id`. FK `analysis_id → analyses.id`. B `(analysis_id, id)` ve `(analysis_id, node_key)`. Anahtar `lock:<location>` veya `manifest:<name>`. `name` gözlenen kurulum/bildirim adı. `location` doğrulanabilir göreli paket konumudur. `resolved_version` uygun kilit kanıtından alınır. Sürüm çözülmediyse SQL NULL. Kaynak: `PUBLIC_NPM`, `PRIVATE_REGISTRY`, `GIT`, `LOCAL_PATH`, `WORKSPACE`, `OTHER_UNSUPPORTED`, `UNKNOWN`. Rol: `DIRECT`, `TRANSITIVE`, `UNKNOWN`. İşaretler, gözlenen `DEV`, `OPTIONAL`, `PEER` değerlerinin yinelenmeyen listesidir. Metadata: `NOT_REQUESTED`, `INELIGIBLE`, `FOUND`, `NOT_FOUND`, `NO_LICENSE`, `UNAVAILABLE`, `RESPONSE_MISMATCH`. |
| `dependency_edges` | `id ID`, `analysis_id ID`, `parent_dependency_id ID?`, `target_dependency_id ID?`, `requested_name TEXT`, `declared_spec TEXT?`, `kind TEXT`, `status TEXT`, `reason_code TEXT?` | A `id`. FK `analysis_id → analyses.id`. Bileşik FK’ler `(analysis_id, parent_dependency_id)` ve `(analysis_id, target_dependency_id) → dependencies(analysis_id, id)`. Ebeveyn NULL ise kök bildirimidir. Tür: `RUNTIME`, `DEV`, `OPTIONAL`, `PEER`. Durum: `CONFIRMED`, `DECLARED_ONLY`, `UNRESOLVED`. Hedef ilk iki durumda zorunlu. `DECLARED_ONLY` hedefi çözümlenmiş örneği temsil etmeyen manifest düğümüdür. `UNRESOLVED` durumunda hedef NULL ve neden zorunlu. İzinli ham belirteç `declared_spec` alanında tutulur. Hassas belirteçler NULL ve redaksiyon gerekçesiyle gösterilir. |

`file_statuses` öğeleri `file` (`MANIFEST` veya `LOCKFILE`), `status` (`VALID`, `INVALID`, `UNSUPPORTED`, `NOT_PROVIDED`) ve nullable `reasonCode` alanlarına sahiptir. Kullanılabilir girdi kalmazsa bu kayıtlar yalnız hata yanıtında döner. `diagnostics` öğesi `code`, `message` ve varsa `file`, `dependencyId`, `edgeId` alanlarını taşır. `usage_context`, API seçeneklerindeki hedef SPDX ifadesi, birleşim türü, dağıtım olguları listesi ve değişiklik bilgisini saklar. Yön bağımlılıktan hedefe doğrudur. Eksik olgular bilinmeyen olarak kalır.

### DD-03 — Kanıt, bilgi tabanı ve karar

| Tablo | Alanlar ve tipleri | Anahtar, null ve anlam |
|---|---|---|
| `license_evidence` | `id ID`, `dependency_id ID`, `source_kind TEXT`, `source_ref TEXT`, `observed_version TEXT?`, `observed_at TIME`, `raw_declaration TEXT?`, `normalized_expression TEXT?`, `expression_tree JSON?`, `status TEXT`, `reason_code TEXT?` | A `id`. FK `dependency_id → dependencies.id`. Kaynak `MANIFEST`, `LOCKFILE` veya `REGISTRY`. Kaynak referansı güvenli dosya konumu/alan adı veya sunucunun kurduğu genel kayıt adresi. Registry kaydında `observed_version` zorunlu ve doğrulanmış paket sürümüyle aynı. Durum `NORMALIZED`, `MISSING`, `AMBIGUOUS`, `INVALID`, `UNSUPPORTED` veya `REDACTED`. Birden fazla çelişkili beyan ayrı satırlarda korunur, çatışma analizin tanısında yer alır. Normalleştirme sürümü analizden okunur. |
| `license_entries` | `id ID`, `knowledge_version TEXT`, `spdx_id TEXT`, `document_version TEXT`, `entry_kind TEXT`, `classification TEXT?` | A `id`. B `(knowledge_version, spdx_id, document_version)`. Tür `LICENSE` veya `EXCEPTION`. Sınıf bilinmiyorsa NULL. Sınıf fiyat bilgisinden türetilmez. |
| `license_sections` | `id ID`, `license_entry_id ID`, `section_key TEXT`, `official_url TEXT`, `verified_at TIME`, `integrity_sha256 TEXT`, `passage TEXT`, `permissions JSON`, `conditions JSON`, `obligations JSON`, `cross_refs JSON` | A `id`. FK `license_entry_id → license_entries.id`. B `(license_entry_id, section_key)`. SHA-256 metni 64 onaltılık karakterdir. `cross_refs` aynı bilgi sürümündeki doğrulanmış istisna/madde kimliklerini içerir. İzin, koşul ve yükümlülükler ayrı listelerdir. |
| `compatibility_results` | `id ID`, `dependency_id ID`, `status TEXT`, `rule_set_version TEXT`, `rules JSON`, `rationale TEXT`, `evidence_ids JSON`, `source_section_ids JSON`, `obligations JSON` | A `id`. FK ve B `dependency_id → dependencies.id`. Durum `COMPATIBLE`, `CONDITIONAL`, `INCOMPATIBLE` veya `UNKNOWN`. Kural listesi kimlik ve yönü taşır. Dayanak yoksa liste boş, gerekçesi zorunludur. Yükümlülük öğesi eylem, madde kimliği, ifa durumu ve varsa ifa kanıtı referansı taşır. Kanıt eksikliği ifayı doğrulanmadı bırakır. |
| `policy_decisions` | `id ID`, `compatibility_result_id ID`, `status TEXT`, `policy_version TEXT`, `rule_ids JSON`, `rationale TEXT`, `basis JSON` | A `id`. FK ve B `compatibility_result_id → compatibility_results.id`. Durum `ALLOW`, `DENY` veya `REVIEW`. Dayanak, politika kuralı ve ilgili kanıta geri bağlanır. Politikaya özel sürüm teknik kural sürümünden ayrıdır. |

### DD-04 — Açıklama ve rapor

| Tablo | Alanlar ve tipleri | Anahtar, null ve anlam |
|---|---|---|
| `ai_attempts` | `id ID`, `analysis_id ID`, `requested_at TIME`, `finished_at TIME?`, `status TEXT`, `reason_code TEXT?`, `provider TEXT?`, `model_id TEXT?`, `model_revision TEXT?`, `schema_version TEXT`, `currency TEXT?`, `tariff_ref TEXT?`, `reserved_cost_micros INT?`, `actual_cost_micros INT?`, `input_tokens INT?`, `output_tokens INT?`, `latency_ms INT?`, `safe_payload JSON?` | A `id`. FK `analysis_id → analyses.id`. Durum `PENDING`, `SUCCEEDED`, `BLOCKED`, `UNAVAILABLE` veya `REJECTED`. Aynı analiz için en çok bir `PENDING` kaydı kısmi benzersiz indeksle korunur. Son durumda `finished_at` zorunlu. Başarıda sağlayıcı, model kimliği ve doğrulanmış `safe_payload` zorunlu. Çağrı engellendiyse sağlayıcı ve model bilinmiyor olabilir. Sağlayıcı sürüm vermediyse `model_revision` NULL. Parasal tutarlar ISO para biriminin milyonda biridir. Bilinmiyorsa NULL, ücretsiz olduğu doğrulandıysa 0. `safe_payload` yalnız yayımlanabilir açıklama ve iddiaları taşır. |
| `ai_citations` | `attempt_id ID`, `claim_index INT`, `section_id ID` | A `(attempt_id, claim_index, section_id)`. FK `attempt_id → ai_attempts.id` ve `section_id → license_sections.id`. İndeks payload içindeki sıfır tabanlı iddiayı gösterir. Aynı iddianın birden fazla dayanağı olabilir. Yalnız doğrulanmış ve başarılı denemeler atıf yazabilir. Kurallar analiz anındaki bilgi setini ve gerçekten gönderilen pasajları denetler. |
| `reports` | `id ID`, `analysis_id ID`, `schema_version TEXT`, `created_at TIME` | A `id`. FK ve B `analysis_id → analyses.id`. Çekirdek raporun tek kaydı. Okuma, anlık görüntünün içeriğini ve ayrı en son AI durumunu döndürür. |

Saklama katmanı `snake_case`, dış JSON `camelCase` kullanır. Örneğin `resolved_version → resolvedVersion`, `declared_spec → declaredSpec`, `observed_version → observedVersion`, `requested_at → requestedAt`. Birincil anahtarlar DTO bağlamına göre `analysisId`, `dependencyId`, `attemptId`, `reportId` veya `sectionId` olarak görünür. Kalıcı kanıt, ileri sürülebilecek bir beyanın kökenini gösterir. Kurulu sürüm, lisans uyumluluğu veya ifa için gereken diğer kanıtlar ayrı değerlendirilir.

## Çıktılar

12 tablo için tip, anahtar, null ve sözleşme eşleştirmesi.

## İlgili gereksinimler ve kararlar

DB-01–DB-03, MOD-003–MOD-013 ve [RTM ayrıntılı tasarım izleri](../03-requirements/requirements-traceability-matrix.md#ayrıntılı-tasarım--des-004des-006).

## Doğrulama kriterleri

Her alanın tür ve null koşulu anlaşılır olmalı. API ve algoritma terimleri sözlükle tutarlı olmalı. Farklı konumlar, benzersiz anahtarlar ve sürümlü dayanaklar ayrı kalmalı.

## Sınırlılıklar

Parasal üst sınırlar, saklama süresi ve ortamda SQLite kısıt doğrulamaları beklemede.

## Kaynakça

[Veri modeli](database-design.md), [API tasarımı](api-design.md), [algoritma tasarımı](manifest-dependency-analysis-design.md).

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Yazar / görev |
|---|---|---|---|
| 0.1 | 2026-12-15 | İlk tasarım incelemeye sunuldu. | DES-004 |
