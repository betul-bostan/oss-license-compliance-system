# Tailwind CSS

| Alan | Değer |
|---|---|
| Doküman kimliği | TECH-012 |
| İlgili görev | SCP-008 |
| Sürüm | 0.1 |
| Durum | Öneri |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

| Alan | Açıklama |
|---|---|
| Teknoloji adı | Tailwind CSS |
| Türü | Yardımcı CSS çerçevesi · 4.x ve aynı sürüm Vite eklentisi |
| Tanımı | Arayüzde kullanılan yardımcı sınıflardan stil üretir. |
| Çalışma mantığı | Kaynaklardaki sınıflar taranır, Vite eklentisi bunlara karşılık gelen CSS’yi derler. |
| Mimarisi | Tema değişkenleri, yardımcı sınıflar ve CSS derlemesi. |
| Girdileri | Bileşen kaynakları, CSS ve tema ayarları. |
| Çıktıları | Tarayıcıya gönderilen CSS. |
| Projedeki görevi | Türkçe rapor, tablo ve durum farklarının tutarlı görünümü. |
| Seçim gerekçesi | İlk arayüz için bileşen kütüphanesi gerektirmeyen stil yöntemi. ADR-002. [ADR-002](../../adr/ADR-002-software-technology-stack.md). |
| Alternatifleri | Düz CSS veya CSS modülleri. |
| Avantajları | Ortak aralık, renk ve tipografi kuralları tekrar kullanılabilir. |
| Dezavantajları | Modern tarayıcı desteği ve renk dışı durum işaretleri ayrıca sınanır. |
| Test yöntemi | Bir ekranı hedef tarayıcı ve dar görünümde test et. Durum etiketi renk olmadan anlaşılmalı. Durum · Planlandı. |
| Kaynaklar | [SCP-004 kaynakçası](../software-technology-selection.md#kaynakça) (Sürüm ve resmî teknoloji kaynakları). Önceki kaynak sürümü ve erişim bilgisi bağlı belgede. |

## Sunum için doğrulama

- Tarayıcıda Tailwind’in ayrı çalışma zamanı var mı?
- Projedeki örnek girdiyi, beklenen çıktıyı ve bir hata davranışını kendi sözlerinle açıkla.
