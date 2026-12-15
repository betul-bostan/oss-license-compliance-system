# Teknoloji öğrenme kartları

| Alan | Değer |
|---|---|
| Doküman kimliği | SCP-008 |
| Başlık | Teknoloji öğrenme kartları |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

## Amaç

CR-001 kapsamındaki sunum hazırlığı için önerilen teknolojileri ve yöntemleri örnek girdi, çıktı ve doğrulama üzerinden çalışmak.

## Kapsam

ADR-001–ADR-003 ve SCP-006 adayları için 28 kısa kart. Aynı iş akışındaki çalışma zamanı/standart veya araç çiftleri birlikte ele alındı. MVP için öneri ve alternatif aday durumları kartlarda görünür.

## Girdiler

Teknoloji öğrenme şablonu, SCP-003–SCP-006, resmî kaynakları içeren mevcut seçim belgeleri ve alan araştırması.

## Yöntem

Şablonun 14 alanı korundu. Her kart için somut bir sunum sorusu ve gelecekteki test yöntemi eklendi. İlk teknoloji envanteri ile kart kimlikleri eşlendi.

## Bulgular veya teknik açıklama

| Kimlik | Öğrenme kartı | Durum | İlişkili karar |
|---|---|---|---|
| TECH-001 | [npm manifestleri ve lockfile](npm-manifests.md) | Öneri | ADR-001 |
| TECH-002 | [npm Registry metadata](npm-registry-metadata.md) | Öneri | ADR-001 |
| TECH-003 | [Statik bağımlılık analizi](static-dependency-analysis.md) | Öneri | ADR-001 |
| TECH-004 | [Python](python.md) | Öneri | ADR-002 |
| TECH-005 | [FastAPI](fastapi.md) | Öneri | ADR-002 |
| TECH-006 | [Pydantic](pydantic.md) | Öneri | ADR-002 |
| TECH-007 | [Uvicorn ve ASGI](uvicorn-asgi.md) | Öneri | ADR-002 |
| TECH-008 | [Node.js ve npm derleme araçları](nodejs-npm-toolchain.md) | Öneri | ADR-002 |
| TECH-009 | [React ve React DOM](react.md) | Öneri | ADR-002 |
| TECH-010 | [TypeScript](typescript.md) | Öneri | ADR-002 |
| TECH-011 | [Vite](vite.md) | Öneri | ADR-002 |
| TECH-012 | [Tailwind CSS](tailwind-css.md) | Öneri | ADR-002 |
| TECH-013 | [SQLite ve sqlite3](sqlite.md) | Öneri | ADR-002 |
| TECH-014 | [REST ve HTTP/JSON](rest.md) | Öneri | ADR-002 |
| TECH-015 | [OpenAPI](openapi.md) | Öneri | ADR-002 |
| TECH-016 | [Pytest](pytest.md) | Öneri | ADR-002 |
| TECH-017 | [Katmanlı modüler monolit](layered-modular-monolith.md) | Öneri | ADR-002 |
| TECH-018 | [SPDX License List ve normalizasyon](spdx-normalization.md) | Öneri | SCP-006 |
| TECH-019 | [SPDX ifade ayrıştırma](spdx-expression-parsing.md) | Öneri | SCP-006 |
| TECH-020 | [Lisans bilgi tabanı](license-knowledge-base.md) | Öneri | SCP-006 |
| TECH-021 | [Lisans uyumluluk kuralları](compatibility-rules.md) | Öneri | SCP-006 |
| TECH-022 | [Kurum politikası değerlendirmesi](organization-policy.md) | Öneri | SCP-006 |
| TECH-023 | [OpenAI API ve GPT-6 Luna](gpt-6-luna.md) | Öneri | ADR-003 |
| TECH-024 | [Gemini API ve Gemini 3.5 Flash-Lite](gemini-flash-lite.md) | Alternatif aday | ADR-003 |
| TECH-025 | [Ollama ve Qwen3 4B](ollama-qwen3.md) | Alternatif aday | ADR-003 |
| TECH-026 | [Metadata tabanlı RAG](metadata-rag.md) | Öneri | ADR-003 |
| TECH-027 | [AI çıktı ve kaynak doğrulaması](ai-output-and-source-validation.md) | Öneri | ADR-003 |
| TECH-028 | [Analiz raporu ve geçmişi](analysis-report-and-history.md) | Öneri | SCP-006 |

## Çıktılar

28 kart. Uygulama ve sunum öncesinde onaylanan teknoloji envanteriyle kullanılan sürümler karşılaştırılacaktır.

## İlgili gereksinimler ve kararlar

CR-001 ve RSK-013. Kartlar ADR-001, ADR-002, ADR-003 ve SCP-006’ya bağlanır. Sunum beklentisi [SCP-007 başarı kriterlerinde](../project-success-criteria.md) izlenir.

## Doğrulama kriterleri

Benzersiz TECH kimliği, 14 alan, sunum sorusu, kaynak ve test durumu bulunmalı. Alternatif adayın durumu uygulama tercihi gibi görünmemeli.

## Sınırlılıklar

Kartlar önerilen mimari ve yöntemleri öğrenmek içindir. Gerçek kurulum, test ve sunum provası yürütülmedi.

## Kaynakça

| Kayıt | Kaynak | Kapsam |
|---|---|---|
| TPL-TECH-001 | [Teknoloji öğrenme şablonu](../../templates/technology-study-template.md) | 14 alan ve sunum doğrulaması |
| ADR | [Mimari karar kayıtları](../../adr/README.md) | ADR-001–ADR-003 |
| SCP-006 | [MVP kapsamı](../mvp-scope-definition.md) | Önerilen çekirdek kapsam |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Yazar / görev |
|---|---|---|---|
| 0.1 | 2026-12-15 | İlk belge incelemeye sunuldu. | SCP-008 |
