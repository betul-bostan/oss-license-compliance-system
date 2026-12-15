# ADR-001 — Başlangıç manifest ekosistemi

| Alan | Değer |
|---|---|
| Doküman kimliği | ADR-001 |
| Başlık | ADR-001 — Başlangıç manifest ekosistemi |
| Sürüm | 0.2 |
| Durum | Onaylandı |
| Oluşturulma tarihi | 2026-12-14 |
| Güncellenme tarihi | 2026-12-15 |

## Amaç

MVP’nin ilk manifest ekosistemi kararını ve hangi varsayımlar altında geçerli olduğunu belgelemek.

## Kapsam

SCP-003’e bağlı girdi, paket metadata erişimi ve lockfile uyumluluk kararı. Kararın durumu **Onaylandı**. Dayanak SCP-009 kullanıcı onayıdır.

## Girdiler

[SCP-001](../03-requirements/problem-definition-and-target-users.md), [SCP-002](../03-requirements/feasibility-study.md), [SCP-003](../03-requirements/manifest-ecosystem-selection.md) ve RES-007.

## Yöntem

Üç ekosistem aynı ölçütlerle karşılaştırıldı. Statik girdiyle kanıt izlenebilirliği ve öngörülen ilk geliştirme yüküne öncelik verildi.

## Bulgular veya teknik açıklama

### Bağlam

Birincil kullanıcı bir bağımlılık için lisans bulgusunun hangi sürüm ve kaynağa dayandığını görmek ister. İlk teslimde birden fazla ekosisteme ait çözücü, paket deposu ve test matrisi kapsam riskini artırır.

### Değerlendirilen seçenekler

| Seçenek | Uygunluk gerekçesi ve bedeli |
|---|---|
| npm, `package.json` ve v2/v3 `package-lock.json` | Tek JSON biçim ailesi, ortak `packages` nesnesi ve tam sürüme göre registry metadata erişimi. Eski kilit biçimi ve farklı kaynaklar için açık kısmi sonuç gerekir. |
| Python, `pyproject.toml` ve `pylock.toml` | Standart kilit biçimi güçlü bir adaydır. Ortam marker’ları, artefakt çeşitliliği ve araçlara özgü girdiler ilk teslimi büyütebilir. |
| Flutter/Dart pub, `pubspec.yaml` ve `pubspec.lock` | Manifest ve kilit dosyası belirgindir. SDK/Git/path kaynakları ve Flutter yerel platform bağımlılıkları kapsam ayrımı gerektirir. |

### Onaylanan karar ve sonuçlar

MVP npm ile başlar ve `package.json` ile kök `package-lock.json` v2/v3 dosyalarını destekler. Yüklenen dosyalar statik veri olarak okunur. Genel npm kayıt servisi metadata’sı yalnız bilinen kaynak ve tam sürümde destekleyici beyan olarak kullanılabilir. Manifest-only durumda yalnız beyan edilen doğrudan bağımlılıklar ve bilinmeyen çözümleme kapsamı bildirilir. V1, diğer kilit biçimleri ve özel kaynaklar için açıklanabilir kısmi çıktı veya kapsam dışı sonucu verilir.

Bu karar çözümleme ve test yükünü sınırlar. Eski projelerden gelen dosyaların ve alternatif kaynakların tam analizi ertelenir. Desteklenen girişler ve eksik kanıt davranışı SCP-009 taban çizgisinde izlenir.

Kullanıcı bu kararı 15 Aralık 2026’da onayladı. npm veri ayrıştırma ve metadata davranışı uygulamalı test bekler. [SCP-009 kapsam onayı](../03-requirements/scope-and-technology-baseline.md).

## Çıktılar

SCP-003 ile izlenebilir, onaylanan ekosistem ve statik girdi kararı.

## İlgili gereksinimler ve kararlar

SCP-003, Aday-01, Aday-04, Aday-09 ve RSK-003. Manifest desteği teknoloji yığını veya AI sağlayıcısı seçimi oluşturmaz.

## Doğrulama kriterleri

SCP-003 ile lockfile sürümleri, statik analiz, metadata kimliği ve eksik veri davranışı birebir tutarlı olmalı. Karar durumu son kapsam onayıyla birlikte izlenmeli.

## Sınırlılıklar

Aday süreleri ölçülmedi. Statik ayrıştırma ve metadata erişimi çalıştırılarak doğrulanmadı.

## Kaynakça

| Kimlik | Kaynak | Sürüm veya kapsam | Kontrol tarihi |
|---|---|---|---|
| SCP-003 | [Ekosistem karşılaştırması ve resmî kaynaklar](../03-requirements/manifest-ecosystem-selection.md#kaynakça) | 0.1 | 2026-12-14 |
| RES-007 | [Bağımlılık analizi kavramı](../01-domain-research/dependency-analysis-concept.md) | Sürüm ve kaynak doğruluğu | 2026-12-14 |
| PLAN-001 | [Sabit plan referansı](../00-project-management/PLAN-001-roadmap-baseline.md) | 1.0 | 2026-12-14 |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Yazar / görev |
|---|---|---|---|
| 0.1 | 2026-12-14 | İlk karar önerisi incelemeye açıldı. | SCP-003 |
| 0.2 | 2026-12-15 | Kullanıcı onayı ve açık doğrulamalar kaydedildi. | SCP-009 |
