# Uvicorn ve ASGI

| Alan | Değer |
|---|---|
| Doküman kimliği | TECH-007 |
| İlgili görev | SCP-008 |
| Sürüm | 0.1 |
| Durum | Öneri |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

| Alan | Açıklama |
|---|---|
| Teknoloji adı | Uvicorn ve ASGI |
| Türü | Sunucu ve arayüz · minimal Uvicorn, yama sürümü açık |
| Tanımı | HTTP bağlantısı ile Python ASGI uygulaması arasında veri aktarır. |
| Çalışma mantığı | İsteği ASGI mesajlarına dönüştürür. Uygulamanın yanıt mesajlarını HTTP olarak gönderir. |
| Mimarisi | HTTP sunucusu, ASGI arayüzü ve FastAPI uygulaması. |
| Girdileri | HTTP isteği ve uygulama çağrılabilir nesnesi. |
| Çıktıları | Durum, başlık ve yanıt gövdesi. |
| Projedeki görevi | Tek FastAPI arka ucunu çalıştırır. |
| Seçim gerekçesi | Minimal ASGI çalıştırma ihtiyacını karşılar. ADR-002. [ADR-002](../../adr/ADR-002-software-technology-stack.md). |
| Alternatifleri | Başka ASGI sunucusu veya ayrı katmanlarla dağıtım. |
| Avantajları | Çerçeve ve ağ çalışma zamanı açıkça ayrılır. |
| Dezavantajları | Dağıtım ayarları ve kaynak tüketimi henüz ölçülmedi. |
| Test yöntemi | Hazırlanan ortamda sağlık veya örnek API isteğinin FastAPI’ye ulaşıp beklenen durumla döndüğünü gözle. Durum · Planlandı. |
| Kaynaklar | [SCP-004 kaynakçası](../software-technology-selection.md#kaynakça) (Sürüm ve resmî teknoloji kaynakları). Önceki kaynak sürümü ve erişim bilgisi bağlı belgede. |

## Sunum için doğrulama

- ASGI nedir, Uvicorn hangi tarafta çalışır?
- Projedeki örnek girdiyi, beklenen çıktıyı ve bir hata davranışını kendi sözlerinle açıkla.
