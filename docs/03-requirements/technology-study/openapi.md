# OpenAPI

| Alan | Değer |
|---|---|
| Doküman kimliği | TECH-015 |
| İlgili görev | SCP-008 |
| Sürüm | 0.1 |
| Durum | Öneri |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

| Alan | Açıklama |
|---|---|
| Teknoloji adı | OpenAPI |
| Türü | API sözleşme standardı · 3.1.0 |
| Tanımı | Uçları, istek/yanıt şemalarını ve durum kodlarını makinece okunur tanımlar. |
| Çalışma mantığı | FastAPI’nin ürettiği sözleşmede gerekli alanları ve hata yanıtlarını incele. |
| Mimarisi | Path ve operation tanımları ile yeniden kullanılabilir şema bileşenleri. |
| Girdileri | API uçları ve Pydantic şema modelleri. |
| Çıktıları | API sözleşme belgesi ve doküman görünümü. |
| Projedeki görevi | React istemcisi ile arka uç sözleşmesinin doğrulanması. |
| Seçim gerekçesi | FastAPI’nin ürettiği 3.1.0 biçimi mevcut seçimle uyumlu. ADR-002. [ADR-002](../../adr/ADR-002-software-technology-stack.md). |
| Alternatifleri | Elle yazılmış API dokümanı veya farklı sözleşme biçimi. |
| Avantajları | Sözleşme sürümü ve alanlar denetlenebilir. |
| Dezavantajları | Şema, iş mantığı veya kaynak desteği kanıtı değildir. |
| Test yöntemi | Sözleşme içindeki örnek analiz yanıtını gerçek test çıktısıyla eşleştir. Durum · Planlandı. |
| Kaynaklar | [SCP-004 kaynakçası](../software-technology-selection.md#kaynakça) (Sürüm ve resmî teknoloji kaynakları). Önceki kaynak sürümü ve erişim bilgisi bağlı belgede. |

## Sunum için doğrulama

- OpenAPI ve REST projede hangi farklı işleri yapar?
- Projedeki örnek girdiyi, beklenen çıktıyı ve bir hata davranışını kendi sözlerinle açıkla.
