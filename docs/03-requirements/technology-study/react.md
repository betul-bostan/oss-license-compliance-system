# React ve React DOM

| Alan | Değer |
|---|---|
| Doküman kimliği | TECH-009 |
| İlgili görev | SCP-008 |
| Sürüm | 0.1 |
| Durum | Öneri |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

| Alan | Açıklama |
|---|---|
| Teknoloji adı | React ve React DOM |
| Türü | Arayüz kütüphanesi · 19.2.x, eşleşen yama sürümü |
| Tanımı | Kullanıcı arayüzünü yeniden kullanılabilir bileşen ve durum üzerinden oluşturur. |
| Çalışma mantığı | API’den rapor gelince bileşen durumu güncellenir ve React DOM ilgili görünümü işler. |
| Mimarisi | Bileşen ağacı, durum ve tarayıcı DOM bağlama katmanı. |
| Girdileri | API verisi ve kullanıcı etkileşimi. |
| Çıktıları | Türkçe paket tablosu, kanıt görünümü ve analiz geçmişi. |
| Projedeki görevi | Dosya girişinden rapor incelemeye kadar kullanıcı akışını sunar. |
| Seçim gerekçesi | Tekrarlanan veri tabloları ve hata durumları bileşenlere ayrılabilir. ADR-002. [ADR-002](../../adr/ADR-002-software-technology-stack.md). |
| Alternatifleri | Düz HTML/JS ya da Vue. |
| Avantajları | Paket, kanıt ve geçmiş görünümleri ortak bileşenleri paylaşabilir. |
| Dezavantajları | İstemci hatayı ve kısmi analizi açıkça göstermelidir. |
| Test yöntemi | Başarılı, kısmi ve hata durumlarını sabit yanıtlarla görsel ve işlevsel olarak denetle. Durum · Planlandı. |
| Kaynaklar | [SCP-004 kaynakçası](../software-technology-selection.md#kaynakça) (Sürüm ve resmî teknoloji kaynakları). Önceki kaynak sürümü ve erişim bilgisi bağlı belgede. |

## Sunum için doğrulama

- Durum değişince hangi görünüm yeniden oluşturulur?
- Projedeki örnek girdiyi, beklenen çıktıyı ve bir hata davranışını kendi sözlerinle açıkla.
