# npm manifestleri ve lockfile

| Alan | Değer |
|---|---|
| Doküman kimliği | TECH-001 |
| İlgili görev | SCP-008 |
| Sürüm | 0.1 |
| Durum | Öneri |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

| Alan | Açıklama |
|---|---|
| Teknoloji adı | npm manifestleri ve lockfile |
| Türü | Paket tanımı · package.json ve package-lock.json v2/v3 |
| Tanımı | JSON dosyaları uygulamanın istediği paketleri ve kilitli çözümlemenin anlık kaydını taşır. |
| Çalışma mantığı | Manifestteki ham sürüm belirtimini kaydet. v2/v3 kilidinde packages kayıtlarını konuma göre oku. Uyuşmazlıkta sonuçları birleştirmeden eksikliği göster. |
| Mimarisi | Kök manifest, konum anahtarlı kilit envanteri ve sürüm doğrulama. |
| Girdileri | Yüklenmiş kök manifest ve varsa aynı revizyona ait kilit dosyası. |
| Çıktıları | Doğrudan beyanlar, kilitli paket kayıtları ve varsa kapsam/uyuşmazlık uyarısı. |
| Projedeki görevi | Statik npm analiz girişini tanımlar. |
| Seçim gerekçesi | Ortak JSON biçimi ve v2/v3 packages yapısı. ADR-001. [ADR-001](../../adr/ADR-001-manifest-ecosystem.md). |
| Alternatifleri | Python pylock.toml veya Dart pubspec.lock, farklı şema ve kaynak türleri gerektirir. |
| Avantajları | Kilitli sürümü sürüm aralığından ayırmaya yarar. |
| Dezavantajları | Yalnız manifest ile kurulu sürüm ve dolaylı envanter belirlenemez. |
| Test yöntemi | Aynı bağımlılığı aralıklı manifestte ve kesin sürümlü v2/v3 kilitlerinde dene. Rapor sürüm kökenlerini ayrı göstermeli. Durum · Planlandı. |
| Kaynaklar | [SCP-003 kaynakçası](../manifest-ecosystem-selection.md#kaynakça) (npm CLI v11 ve kayıt servisi). Önceki kaynak sürümü ve erişim bilgisi bağlı belgede. |

## Sunum için doğrulama

- Sürüm aralığı ile kilitli sürüm arasındaki fark nedir?
- Projedeki örnek girdiyi, beklenen çıktıyı ve bir hata davranışını kendi sözlerinle açıkla.
