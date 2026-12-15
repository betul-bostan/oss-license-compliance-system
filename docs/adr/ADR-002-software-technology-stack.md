# ADR-002 — Yazılım yığını ve mimari

| Alan | Değer |
|---|---|
| Doküman kimliği | ADR-002 |
| Başlık | ADR-002 — Yazılım yığını ve mimari |
| Sürüm | 0.2 |
| Durum | Onaylandı |
| Oluşturulma tarihi | 2026-12-14 |
| Güncellenme tarihi | 2026-12-15 |

## Amaç

Akademik MVP’nin uygulanması için ortak teknoloji ve mimari taban çizgisini kaydetmek.

## Kapsam

Uygulama çalışma zamanı, kullanıcı arayüzü, API, veri saklama ve test. Dayanak SCP-009 kullanıcı onayıdır.

## Girdiler

SCP-002, ADR-001 ve SCP-004’teki sürüm, lisans, ortam ve alternatif karşılaştırması.

## Yöntem

Öğrenme, geliştirme, test ve işletim yükü, tek ekosistemli analiz ve AI açıklama gereksinimiyle birlikte değerlendirildi.

## Bulgular veya teknik açıklama

### Bağlam ve seçenekler

İki arayüz katmanı arasında açık sözleşme ve lisans kararının AI’dan ayrılması gerekiyor. FastAPI yerine Flask/Django veya Express, React yerine düz web ya da Vue, SQLite yerine PostgreSQL ve modüler monolit yerine mikroservisler SCP-004’te karşılaştırıldı.

### Onaylanan karar

Python 3.13, FastAPI, Pydantic 2, React 19.2, TypeScript 5.9, Vite 8, Tailwind CSS 4, SQLite 3, REST, OpenAPI 3.1.0 ve Pytest 9. Node.js 26 LTS derleme hattıdır. Modüler monolitte sunum, uygulama, alan ve altyapı katmanları ayrı sorumluluk taşır. ASGI çalıştırma için minimal Uvicorn kullanılır.

### Sonuçlar

Tek API ve veri saklama süreci ilk teslimde işletim maliyetini sınırlar. Kural ve AI entegrasyonunun ayrı doğrulanabilmesi önemlidir. Python ortamı kurulmalı ve güvenli yama sürümleri kilitlenmelidir. SQLite, tek düğüm ve sınırlı yazma yükü varsayımına bağlıdır. Çoklu yazar veya ayrı dağıtım ihtiyacında karar yeniden değerlendirilir.

Kullanıcı bu kararı 15 Aralık 2026’da onayladı. Ortam uyumu, kurulum, yama sürümleri, derleme ve çalışma zamanı doğrulaması açıktır. [SCP-009 kapsam onayı](../03-requirements/scope-and-technology-baseline.md).

## Çıktılar

SCP-004 ile izlenebilir, onaylanan yığın ve mimari kararı.

## İlgili gereksinimler ve kararlar

ADR-001 ve CR-001. Aday-08 ve Aday-11. Model ve belge erişimi ADR-003’te izlenir.

## Doğrulama kriterleri

Taban çizgisi SCP-004 ile eşleşmeli. Uygulama aşamasında sürüm çözümü, API sözleşmesi ve test koşusu doğrulanmalı.

## Sınırlılıklar

Kurulum ve uygulamalı uyumluluk testi yapılmadı. Dağıtım kapasitesi ölçülmedi.

## Kaynakça

| Kimlik | Kaynak | Sürüm veya kapsam | Kontrol tarihi |
|---|---|---|---|
| SCP-004 | [Yazılım teknolojisi seçimi ve resmî kaynaklar](../03-requirements/software-technology-selection.md#kaynakça) | 0.1 | 2026-12-14 |
| SCP-002 | [Yapılabilirlik](../03-requirements/feasibility-study.md) | Geliştirme ve altyapı kısıtları | 2026-12-14 |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Yazar / görev |
|---|---|---|---|
| 0.1 | 2026-12-14 | İlk belge incelemeye hazırlandı. | SCP-004 |
| 0.2 | 2026-12-15 | Kullanıcı onayı ve açık doğrulamalar kaydedildi. | SCP-009 |
