# Sistem tasarımı taban çizgisi

| Alan | Değer |
|---|---|
| Doküman kimliği | DES-013 |
| Başlık | Sistem tasarımı taban çizgisi |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

## Amaç

Aşama 05’in 13 tasarım görevini kullanıcı onayına sunmak ve geliştirme öncesi açık doğrulamaları görünür kılmak.

## Kapsam

Onaylı SRS/MVP, ADR-001–ADR-003, on üç modül ve DES-001–DES-013. Yerel tasarım taban çizgisi sürümü 0.1.

## Girdiler

[Roadmap Baseline v1.0](../00-project-management/PLAN-001-roadmap-baseline.md), [SRS](../03-requirements/software-requirements-specification.md), [RTM](../03-requirements/requirements-traceability-matrix.md) ve [onaylı kapsam](../03-requirements/scope-and-technology-baseline.md).

## Yöntem

Her tasarım görevini, ürettiği sözleşme ve ona bağımlı sonraki tasarımla birlikte denetle. Belge düzeyinde tutarlılık ile çalışma zamanı kanıtını ayrı değerlendir.

## Bulgular veya teknik açıklama

### BASE-01 — 13 tasarım görevinin gözden geçirme dizini

| Görev | Tasarım ve kontrol bağı |
|---|---|
| DES-001 | Statik çekirdek ve ayrı karar/açıklama sınırları. DES-004 ve DES-010 bu sınırları kayıt ve çağrı seviyesinde korur. [Sistem mimarisi](../04-architecture/system-architecture-design.md) |
| DES-002 | Dört katman, 13 modül ve sağlayıcı portu. DES-005 API giriş sınırını, DES-010/011 açıklama portu ve yayın kapısını kullanır. [Modüler mimari](../04-architecture/modular-layered-architecture.md) |
| DES-003 | Altı kavramsal UML görünümü. Ayrıntılı veri, API ve güvenlik sözleşmelerinde işlem sınırlarını ayrıntılı belgeler tanımlar. [UML ve süreçler](uml-and-process-diagrams.md) |
| DES-004 | 12 tablo, bileşik FK ve çekirdek/AI işlem ayrılığı. DES-005 DTO’ları, DES-008 madde kaydı ve DES-011 kurtarma aynı anahtarları kullanır. [Veri modeli](database-design.md), [veri sözlüğü](data-dictionary.md) |
| DES-005 | Sekiz endpoint, kapsam etiketleri ve açıklama denemesi. DES-010–012 bunları kullanır. [REST API](api-design.md) |
| DES-006 | npm v2/v3 konum indeksi, BFS ve sürüme özgü kanıt. DES-007 giriş kanıtı ve DES-013 graf/semver testleriyle bağlı. [Manifest algoritması](manifest-dependency-analysis-design.md) |
| DES-007 | SPDX 3.0.1, sürümlü liste ve AST. DES-009 aynı AND/OR/WITH yapısını değerlendirir. [SPDX tasarımı](spdx-normalization-and-parser-design.md) |
| DES-008 | 12 lisans ve sürüm/madde anahtarlı KnowledgeReader. DES-009 ile DES-010 aynı resmî kaynağı kullanır. [Bilgi tabanı](license-knowledge-base-design.md) |
| DES-009 | Yönlü teknik sonuç, ayrı kurum kararı ve OR seçimi gerekçesi. DES-011 bu kayıtları salt okunur alır. [Kural ve politika](rule-based-policy-engine-design.md) |
| DES-010 | Metadata RAG, sağlayıcı, bütçe ve eksik kanıt yolu. DB-03 ve API-206/207 korunur. [LLM/RAG tasarımı](llm-and-rag-architecture-design.md) |
| DES-011 | Şema, atıf/iddia denetimi, güven sınırı ve rezervasyon kurtarma. DES-013’te kaynak ve çökme vakalarıyla bağlıdır. [AI güvenlik tasarımı](ai-output-validation-and-security-design.md) |
| DES-012 | Türkçe wireframe ve sekiz endpoint ekran eşleşmesi. AC-032–AC-035’te ekran ve geçmiş izlenir. [Web prototipi](web-ui-prototype-design.md) |
| DES-013 | 68 gereksinim ve 39 AC için test planı, SUC hedefleri ve bu taban çizgisi. [Test stratejisi](../06-testing/test-strategy.md) |

### BASE-02 — Sözleşme ve ödünleşim denetimi

| Hat | Tutarlılık ve karar |
|---|---|
| SRS / ADR → Mimari | Katmanlı modüler monolit, statik npm, SQLite ve onaylı ön yüz yığını korunur. Tek yerel dağıtım işletim yükünü azaltır. SQLite ve kurtarma tasarımı tek uygulama ortamı varsayımına bağlıdır. |
| Algoritma → DD → API → UI | Beyan edilen sürüm `declaredSpec`, doğrulanmış kilitli sürüm `resolvedVersion`, kanıt sürümü `observedVersion`. Bilinmeyen değer null kalır. `INPUT_CONFLICT` raporu birleşik paket/karar listesi oluşturmaz. Aynı paket farklı kurulum konumunda ayrı düğümdür. |
| SPDX → teknik → politika | Sürüm, yön, kaynak, ifade ağacı ve kullanım bağlamı takip edilir. Dört teknik ve üç politika durumu farklı alanlardadır. Belirsiz koşullar yanlış `ALLOW` üretmez. OR seçimi gerekçesi ve ifa kanıtı ayrı kaydedilir. |
| KnowledgeReader → RAG → atıf | Aynı bilgi, lisans ve belge sürümünde tam madde eşlemesi her iki akış için geçerlidir. Tam eşleme kaynak kökenini denetlenebilir kılar. Eksik madde veya yetersiz bağlam akışı sınırlar. |
| AI → DB/API → rapor | DB-03 rezervasyon ve yayın işlemleri çekirdek commit’ten ayrıdır. API-206 bir deneme başlatır, API-207 durum okur, API-208 temel raporu sunar. Belirsiz tüketim bütçeyi azaltır. Geç aday terminal denemeyi yayıma çeviremez. |
| RTM → test | 68 gereksinim ve 39 AC korunur. NRM-001–026, CMP-001–013, bileşik FK, semver, yanlış ALLOW, kaynak ve kurtarma izleri test planındadır. Koşu kanıtları beklemede. |

Tasarım ve arayüz sözleşmeleri belge düzeyinde değerlendirildi. Kavramsal diyagramlar genel görünümü korur. DES-004–DES-012, tip ve işlem ayrıntısında esas alınır. Uygulama, canlı model erişimi, Mermaid görsel doğrulaması ve kullanıcı arayüzü deneyi bu teslimin kanıt alanları değildir.

### BASE-03 — Kullanıcı onayı ve geliştirme önkoşulları

| Açık konu | Karar/kanıt |
|---|---|
| Tasarım onayı | Aşama 05 belgeleri ve açık kararlar kullanıcı incelemesine sunuldu. Belge kabulü ve sonraki aşamaya geçiş yetkisi bekleniyor. |
| Hedef ortam | İşletim sistemi, donanım, Python, Node ve SQLite yama sürümleri, yerel derleme ve okuma/yazma hedefi kaydedilmeli. |
| Veri ve kural paketi | SPDX ayrıştırıcı seçimi ve sınırlı npm semver profili doğrulanmalı. İlk bilgi tabanı, kapsam, yönlü kurallar ve kurum politikası bağımsız kaynağa bağlanmalı. |
| Güvenlik ve depolama | Saklama ve erişim, anahtar işletimi, AI yürütücü süre/iptal sınırı ve rezervasyon uzlaştırma kaynağı belirlenmeli. |
| Sayısal sınırlar | Dosya ve istek boyutu, JSON derinliği, SPDX token/derinlik, kural dal sınırı, sayfa, ağ süresi, gecikme hedefi, bağlam/çıktı tokenı, bütçe ve dönem değerleri onaylanmalı. |
| Canlı sağlayıcı | ADR-003 şartı açık. Hesap erişimi, seçilen model, maliyet/tarife, veri aktarımı ve yetkili canlı kabul koşusu doğrulanmalı. |

Onay kararı taban çizgisi sürümü, karar tarihi ve kabul edilen açık maddelerle yönetim kaydına işlenecek. Aşama 05 bu teslimde **kullanıcı incelemesine hazır** durumundadır.

## Çıktılar

13 görev dizini, sözleşme kontrolü, test stratejisi ve onay bekleyen tasarım taban çizgisi.

## İlgili gereksinimler ve kararlar

ADR-001 ve ADR-002 onayları, koşullu ADR-003 ve [RTM](../03-requirements/requirements-traceability-matrix.md#ayrıntılı-tasarım--des-010des-013).

## Doğrulama kriterleri

13 tasarım görevi ve 68 gereksinim/39 AC bağlantısı izlenebilir olmalı. Önemli ödünleşimler ve geliştirme önkoşulları görünmeli. Kullanıcı onayı ayrı kaydedilmeli.

## Sınırlılıklar

Uygulama/koşu kanıtları beklemededir. Aşama 05’in kesin kapanışı kullanıcı incelemesine bağlıdır.

## Kaynakça

[Tasarım envanteri](README.md), [test stratejisi](../06-testing/test-strategy.md), [SCP-007](../03-requirements/project-success-criteria.md) ve [SCP-009](../03-requirements/scope-and-technology-baseline.md).

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Yazar / görev |
|---|---|---|---|
| 0.1 | 2026-12-15 | İlk tasarım incelemeye sunuldu. | DES-013 |
