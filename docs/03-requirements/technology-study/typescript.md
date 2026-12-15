# TypeScript

| Alan | Değer |
|---|---|
| Doküman kimliği | TECH-010 |
| İlgili görev | SCP-008 |
| Sürüm | 0.1 |
| Durum | Öneri |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

| Alan | Açıklama |
|---|---|
| Teknoloji adı | TypeScript |
| Türü | Tipli JavaScript dili ve derleyici · 5.9.x |
| Tanımı | İstemci veri yapılarını ve sözleşmeleri derleme zamanında denetler. |
| Çalışma mantığı | API cevap modelini bileşenin beklediği alanlarla karşılaştır. Tip uyuşmazlığı derleme öncesi görünür. |
| Mimarisi | Tip sistemi ve JavaScript dönüşümü. Tarayıcıda JavaScript çalışır. |
| Girdileri | TypeScript/TSX kaynakları ve API tipleri. |
| Çıktıları | JavaScript ve ayrı tip denetimi sonucu. |
| Projedeki görevi | Rapor ve geçmiş verisinin arayüzde tutarlı tüketimini destekler. |
| Seçim gerekçesi | Açık istemci veri modelleri bakım riskini azaltır. ADR-002. [ADR-002](../../adr/ADR-002-software-technology-stack.md). |
| Alternatifleri | Düz JavaScript veya JSDoc tipleri. |
| Avantajları | Yanlış alan adı gibi hatalar erken görülebilir. |
| Dezavantajları | Çalışma zamanı JSON’u ayrıca doğrulanır. |
| Test yöntemi | Kurgusal bileşende hatalı alan beklentisi oluştur. Tip denetimi hata vermeli. Durum · Planlandı. |
| Kaynaklar | [SCP-004 kaynakçası](../software-technology-selection.md#kaynakça) (Sürüm ve resmî teknoloji kaynakları). Önceki kaynak sürümü ve erişim bilgisi bağlı belgede. |

## Sunum için doğrulama

- TypeScript API cevabını çalışma zamanında doğrular mı?
- Projedeki örnek girdiyi, beklenen çıktıyı ve bir hata davranışını kendi sözlerinle açıkla.
