# REST ve HTTP/JSON

| Alan | Değer |
|---|---|
| Doküman kimliği | TECH-014 |
| İlgili görev | SCP-008 |
| Sürüm | 0.1 |
| Durum | Öneri |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

| Alan | Açıklama |
|---|---|
| Teknoloji adı | REST ve HTTP/JSON |
| Türü | API mimari stili |
| Tanımı | Kaynağı temsiller üzerinden, HTTP’nin standart yöntem ve durumlarıyla erişilebilir kılar. |
| Çalışma mantığı | İstemci analiz oluşturma isteği gönderir, sonra analiz kaynağını kimliğiyle okur. |
| Mimarisi | Tarayıcı, HTTP uçları ve uygulama hizmetleri. |
| Girdileri | Analiz isteği veya analiz kimliği. |
| Çıktıları | JSON kaynak temsili ve HTTP durum kodu. |
| Projedeki görevi | İstemciyi ayrıştırma ve saklama ayrıntılarından ayırır. |
| Seçim gerekçesi | Az sayıda işlem için yalın ve gözlenebilir sözleşme. ADR-002. [ADR-002](../../adr/ADR-002-software-technology-stack.md). |
| Alternatifleri | GraphQL veya RPC, ek sözleşme ve altyapı tercihleri doğurur. |
| Avantajları | Standart istemci ve test araçlarıyla erişilebilir. |
| Dezavantajları | REST tercihi veri alanlarının veya erişim yetkisinin doğruluğunu garanti etmez. |
| Test yöntemi | Başarı, olmayan kayıt ve bozuk istek durumlarının ayrı sözleşme cevaplarını kontrol et. Durum · Planlandı. |
| Kaynaklar | [SCP-004 kaynakçası](../software-technology-selection.md#kaynakça) (Sürüm ve resmî teknoloji kaynakları). Önceki kaynak sürümü ve erişim bilgisi bağlı belgede. |

## Sunum için doğrulama

- Kaynağı ve HTTP yöntemini bir analiz örneğiyle nasıl açıklarsın?
- Projedeki örnek girdiyi, beklenen çıktıyı ve bir hata davranışını kendi sözlerinle açıkla.
