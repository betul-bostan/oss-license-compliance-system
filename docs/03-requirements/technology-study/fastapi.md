# FastAPI

| Alan | Değer |
|---|---|
| Doküman kimliği | TECH-005 |
| İlgili görev | SCP-008 |
| Sürüm | 0.1 |
| Durum | Öneri |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

| Alan | Açıklama |
|---|---|
| Teknoloji adı | FastAPI |
| Türü | Web çerçevesi · 0.x, en az 0.128.0 önerisi |
| Tanımı | HTTP isteklerini tanımlı uçlara ve doğrulanan veri şemalarına bağlar. |
| Çalışma mantığı | İstek doğrulandıktan sonra analiz servisi çağrılır ve sonuç HTTP yanıtına çevrilir. |
| Mimarisi | ASGI yönlendirme, Pydantic modelleri ve OpenAPI üretimi. |
| Girdileri | HTTP/JSON ve analiz kimliği. |
| Çıktıları | Şemalı analiz cevabı, durum kodu ve API sözleşmesi. |
| Projedeki görevi | Türkçe web istemcisi ve analiz çekirdeği arasındaki HTTP katmanı. |
| Seçim gerekçesi | Tipli kontrat ve şema üretimi aynı akıştadır. ADR-002. [ADR-002](../../adr/ADR-002-software-technology-stack.md). |
| Alternatifleri | Flask veya Django, farklı doğrulama ve çerçeve maliyeti doğurur. |
| Avantajları | Uç şeması ve örnek istekler izlenebilir. |
| Dezavantajları | İstek doğrulaması alan kuralının doğruluğunu kanıtlamaz. |
| Test yöntemi | Geçerli ve hatalı şemalı istek ver. Hatalı istek analiz servisine ulaşmamalı. Durum · Planlandı. |
| Kaynaklar | [SCP-004 kaynakçası](../software-technology-selection.md#kaynakça) (Sürüm ve resmî teknoloji kaynakları). Önceki kaynak sürümü ve erişim bilgisi bağlı belgede. |

## Sunum için doğrulama

- FastAPI hangi hata denetimini alan katmanına bırakır?
- Projedeki örnek girdiyi, beklenen çıktıyı ve bir hata davranışını kendi sözlerinle açıkla.
