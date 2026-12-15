# Kapsam ve teknoloji taban çizgisi

| Alan | Değer |
|---|---|
| Doküman kimliği | SCP-009 |
| Başlık | Kapsam ve teknoloji taban çizgisi |
| Sürüm | 0.2 |
| Durum | Onaylandı |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

## Amaç

Aşama 03’te onaylanan kapsam ve teknoloji taban çizgisini Aşama 04 için kayıt altında tutmak.

## Kapsam

ADR-001–ADR-003, MVP sınırları, riskler, başarı hedefleri, öğrenme kartları ve açık doğrulamalar. Kullanıcı, 15 Aralık 2026’da SCP-009 kapsamını, ADR-001 ve ADR-002’yi onayladı. ADR-003, API erişimi, maliyet ve model doğrulamasına bağlı olarak koşullu onaylandı.

## Girdiler

SCP-001–SCP-008, CR-001 ve Aşama 03’ün yol haritası kriterleri. Kullanıcı SCP-004–SCP-006 sonuç raporunu inceleyerek Grup 3’e geçişi uygun buldu. İnceleme paylaşılan rapora dayanır.

## Yöntem

Kapsam, teknoloji, risk, hedef ve öğrenme kanıtları ortak kayıtlarla eşlendi. Önceki karar önerileri korundu. Onay ve uygulamalı doğrulama durumları ayrı izlendi.

## Bulgular veya teknik açıklama

### Kullanıcı tarafından onaylanan kapsam

| Sınıf | Sınır |
|---|---|
| MVP | npm `package.json` ve kök `package-lock.json` v2/v3 statik analizi, bilinen paket sürümüne ait genel registry metadata’sı, SPDX normalizasyonu ve ayrıştırma, sınırlı lisans bilgi tabanı, kural tabanlı uyumluluk, ayrı kurum politikası, kaynak destekli Türkçe AI açıklaması ve doğrulama, Türkçe arayüz, rapor ve analiz geçmişi. |
| Sonraki öncelikler | SPDX/CycloneDX SBOM, etkileşimli bağımlılık grafı, CI/CD/PR entegrasyonu, gelişmiş politika yönetimi ve ölçülmüş erişim açığı varsa embedding tabanlı erişim. |
| Kapsam dışı | Diğer ekosistemler, v1 ve özel registry/Git/path/workspace çözümlemesi, yüklenen girdiden komut veya paket çalıştırma, depo/binary ve zafiyet taraması, kesin hukuki görüş ve sertifikasyon. |

Manifest-only durumda doğrudan beyan ve aralık görünür. Kurulu sürüm ile dolaylı kapsam doğrulanmış sayılmaz. Teknik uyumluluk, kurum kararı ve AI açıklaması ayrı çıktılardır. Kesinti veya kanıt yokluğunda mevcut deterministik sonuç korunur. [Ayrıntılı MVP kapsamı](mvp-scope-definition.md).

### Teknoloji kararları ve durumları

| Kayıt | Öneri | Durum |
|---|---|---|
| [ADR-001](../adr/ADR-001-manifest-ecosystem.md) | npm. Statik manifest ve v2/v3 lockfile, tam sürüm metadata’sı, gerekçeli kısmi çıktı. | Onaylandı |
| [ADR-002](../adr/ADR-002-software-technology-stack.md) | Python 3.13, FastAPI/Pydantic 2 ve minimal Uvicorn. React 19.2/React DOM, TypeScript 5.9, Node.js 26 LTS, Vite 8 ve Tailwind CSS 4. SQLite 3, REST, OpenAPI 3.1.0 ve Pytest 9. Katmanlı modüler monolit. | Onaylandı |
| [ADR-003](../adr/ADR-003-ai-and-rag-approach.md) | Birincil `gpt-6-luna`, alternatif `gemini-3.5-flash-lite`, koşullu yerel Ollama `qwen3:4b`. SQLite üzerinde SPDX kimliği, lisans sürümü ve maddeyle metadata tabanlı RAG. Yapısal ve kaynak doğrulaması. | Koşullu onaylandı |

### İzlenebilirlik ve kabul kanıtı

| Aday grubu | Kapsam dayanağı | Risk ve hedef |
|---|---|---|
| Aday-01, Aday-09 | Girdi, tam sürüm, ham ifade ve veri sürümü. ADR-001 ve SCP-006. | RSK-001, RSK-004, RSK-012 · SUC-001, SUC-002 |
| Aday-02, Aday-03, Aday-07 | İzin/şart/yükümlülük ve lisans sınıfı. Ücret, açık kaynak niteliğini tek başına belirlemez. SCP-006. | RSK-001, RSK-002 · SUC-001, SUC-002 |
| Aday-05, Aday-06, Aday-10 | Kullanım/dağıtım, tetikleyici ve bağlı istisna. SCP-006. | RSK-001, RSK-007 · SUC-002, SUC-003 |
| Aday-04, Aday-08, Aday-11 | Eksikte inceleme, teknik/politika ayrımı, doğrulanabilir açıklama ve dayanak. ADR-002, ADR-003 ve SCP-006. | RSK-005–RSK-007, RSK-010, RSK-011 · SUC-003–SUC-006 |

13 riskin önlemleri ve önerilen sorumluları [risk kaydında](risk-register.md) yer alır. Geliştirme planı ve kapsam disiplini RSK-003/RSK-008, bütçe RSK-009, teknoloji öğrenimi ve sunum RSK-013 üzerinden izlenir. Önerilen başarı hedefleri, zorunlu kabul ve kural testleri %100, tanımlı kümede sıfır yanlış güvenli karar, kabul edilen AI çıktılarında %100 şema doğrulaması, ≥%95 kaynak doğruluğu, ≥%90 kaynağa dayalılık ve ≥%80 çekirdek satır kapsamıdır. Paydalar, ölçülememe kuralları ve sınırlar [başarı kriterlerinde](project-success-criteria.md) kayıtlıdır. [28 öğrenme kartı](technology-study/README.md) ele alınan araç ve yöntemleri karar kayıtlarına bağlar.

### Açık doğrulamalar ve onay

| Konu | Beklenen kanıt veya karar |
|---|---|
| Kullanıcı kapsam onayı | 15 Aralık 2026 tarihli doğrudan kullanıcı beyanı. ADR-003 koşullarının doğrulaması açık. |
| API erişimi ve sağlayıcı koşulları | Hesap/kimlik erişimi, kota, bölge, şema isteği ve gizlilik koşulları. Alternatif sağlayıcıya otomatik veri aktarımı önerilmez. |
| Bütçe, gecikme ve takvim | İzinli deneme, token hacmi, resmî fiyat ve gerçek zaman kısıtından hareketle doğrulanacak eşikler. Tarihli örnekler harcama kaydı değildir. |
| Ortam ve sürümler | Python 3.13 kurulumu/uyumluluğu, Node.js 26 LTS yaması, çalışma zamanı ve bağımlılık yamaları, temiz derleme ve test koşusu. |
| Veri, kural ve değerlendirme kapsamı | İlk lisans ve bağlam kümesi, onaylı örnek politika, geçmiş saklama, kapsam ölçüm aracı ve bağımsız referans vaka seti. Türkçe ve atıf kalitesi uygulamalı ölçülecek. |

### Aşama 03 tamamlanma kriterleri

| Yol haritası ölçütü | Dayanak | Durum |
|---|---|---|
| Dahil ve hariç kapsam izlenebilir | SCP-006, taban çizgisi kapsam tablosu ve 11 aday ilişkisi. | Belge düzeyinde karşılandı |
| Kısıtlar izlenebilir | SCP-002, ADR-001–ADR-003 ve açık doğrulamalar. | Belge düzeyinde karşılandı |
| Risk yanıtları izlenebilir | SCP-007 riskler, sahiplik önerileri, önlemler ve başarı hedefleri. | Belge düzeyinde karşılandı |
| Nihai karar kaydı | Kullanıcı kapsamı ve ADR-001/002’yi onayladı. ADR-003 koşulları kayıtlı. | Kaydedildi |

Aşama 03 kapatıldı. API erişimi, maliyet ve model kanıtı ADR-003’ün koşuludur. Ortam, yama ve diğer uygulamalı doğrulamalar açık kalır. [Kapanış kaydı](../00-project-management/progress-log.md#aşama-03-kapanışı-ve-aşama-04-başlangıcı).

## Çıktılar

Onaylı kapsam, karar durumları, risk ve başarı bağlantıları, öğrenme kartları ve açık doğrulama listesi.

## İlgili gereksinimler ve kararlar

Aday-01–Aday-11, CR-001, ADR-001–ADR-003, SCP-007 ve SCP-008. Adaylardan türetilen ilk gereksinimler [REQ-002](requirements-derivation.md) ve [REQ-003](functional-requirements.md) belgelerinde incelemeye sunuldu.

## Doğrulama kriterleri

Öneriler ADR ile tutarlı olmalı. Adaylar, riskler ve başarı kriterleri gerçek belgeye bağlanmalı. Aşama 03 belge kriteri ile kullanıcı onayı ayrı kaydedilmeli.

## Sınırlılıklar

Bu taban çizgisi uygulama veya test kanıtı içermez. Sürüm uyumluluğu ve çalışma zamanı kanıtı henüz elde edilmedi. ADR-003’ün erişim, maliyet ve model doğrulaması açıktır.

## Kaynakça

| Kayıt | Kaynak | Kapsam |
|---|---|---|
| PLAN-001 | [Sabit plan referansı](../00-project-management/PLAN-001-roadmap-baseline.md) | Roadmap Baseline v1.0 |
| PM-RMP-001 | [Yol haritası Aşama 03](../00-project-management/roadmap.md#03--proje-kapsamı-ve-yapılabilirlik) | Tamamlanma kriterleri |
| SCP-006 | [MVP kapsamı](mvp-scope-definition.md) | Dahil, sonraki ve kapsam dışı |
| SCP-007 | [Risk kaydı](risk-register.md) | 13 risk |
| SCP-007 | [Başarı kriterleri](project-success-criteria.md) | 7 nicel hedef |
| SCP-008 | [Öğrenme kartları](technology-study/README.md) | 28 kart |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Yazar / görev |
|---|---|---|---|
| 0.1 | 2026-12-15 | İlk belge incelemeye sunuldu. | SCP-009 |
| 0.2 | 2026-12-15 | Kullanıcı onayı ve açık doğrulamalar kaydedildi. | SCP-009 |
