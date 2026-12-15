# npm Registry metadata

| Alan | Değer |
|---|---|
| Doküman kimliği | TECH-002 |
| İlgili görev | SCP-008 |
| Sürüm | 0.1 |
| Durum | Öneri |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

| Alan | Açıklama |
|---|---|
| Teknoloji adı | npm Registry metadata |
| Türü | Genel paket kayıt servisi · sürüme özel metadata |
| Tanımı | Yayımlanmış paket sürümlerine ait bildirilen alanları sunar. |
| Çalışma mantığı | Tam paket adı ve bilinen sürümden ilgili sürüm nesnesini seç. Eksik veya çelişkili lisans kaydını işaretle. |
| Mimarisi | Statik girdi → izinli kayıt servisi → sürüm nesnesi → kanıt kaydı. |
| Girdileri | Kaynağı genel npm olarak doğrulanmış paket adı ve tam sürüm. |
| Çıktıları | Sürüm metadata’sı ve bildirilen lisans veya erişim/eksik veri durumu. |
| Projedeki görevi | Paket lisans beyanını kayıt servisi kökeniyle zenginleştirir. |
| Seçim gerekçesi | Hazır paket metadata’sı ile kaynak kodu tarama gerektirmeyen ilk kanıt. ADR-001. [ADR-001](../../adr/ADR-001-manifest-ecosystem.md). |
| Alternatifleri | Yalnız yerel manifest ya da ileride sürüme ait lisans metninin incelenmesi. |
| Avantajları | Aynı paketin farklı sürümleri ayrı değerlendirilebilir. |
| Dezavantajları | Kayıt servisi beyanı hukuki uyumluluğu ve dağıtım metnini doğrulamaz. |
| Test yöntemi | Sabit örnekte latest lisansı hedef sürümden farklı olsun. Hedef sürümün beyanı seçilmeli. Durum · Planlandı. |
| Kaynaklar | [SCP-003 kaynakçası](../manifest-ecosystem-selection.md#kaynakça) (npm CLI v11 ve kayıt servisi). Önceki kaynak sürümü ve erişim bilgisi bağlı belgede. |

## Sunum için doğrulama

- Neden latest alanı doğrudan kullanılmaz?
- Projedeki örnek girdiyi, beklenen çıktıyı ve bir hata davranışını kendi sözlerinle açıkla.
