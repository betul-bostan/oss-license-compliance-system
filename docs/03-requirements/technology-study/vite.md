# Vite

| Alan | Değer |
|---|---|
| Doküman kimliği | TECH-011 |
| İlgili görev | SCP-008 |
| Sürüm | 0.1 |
| Durum | Öneri |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

| Alan | Açıklama |
|---|---|
| Teknoloji adı | Vite |
| Türü | İstemci geliştirme ve derleme aracı · 8.x |
| Tanımı | İstemci kaynaklarını geliştirme sunucusunda işler ve dağıtım için paketler. |
| Çalışma mantığı | React ve Tailwind eklentileri kaynağı işler. Dağıtım derlemesi paketlenmiş statik dosya üretir. |
| Mimarisi | Node.js, eklenti zinciri, geliştirme sunucusu ve çıktı dizini. |
| Girdileri | TSX, CSS, statik varlık ve yapılandırma. |
| Çıktıları | Geliştirme görünümü veya statik dağıtım dosyaları. |
| Projedeki görevi | React istemcisini tek web dağıtımı için hazırlar. |
| Seçim gerekçesi | Uyumlu React ve Tailwind eklentileri hazırdır. ADR-002. [ADR-002](../../adr/ADR-002-software-technology-stack.md). |
| Alternatifleri | Başka paketleyici veya derlemesiz düz arayüz. |
| Avantajları | Geliştirme ve dağıtım akışları ayrıdır. |
| Dezavantajları | Vite derlemesi tek başına bağımsız tip doğrulama sağlamaz. |
| Test yöntemi | İleride temiz ortamda derleme, tip kontrolü ve derlenmiş sayfanın API bağlantısını doğrula. Durum · Planlandı. |
| Kaynaklar | [SCP-004 kaynakçası](../software-technology-selection.md#kaynakça) (Sürüm ve resmî teknoloji kaynakları). Önceki kaynak sürümü ve erişim bilgisi bağlı belgede. |

## Sunum için doğrulama

- Vite geliştirme sunucusu ile üretim derlemesi nasıl ayrılır?
- Projedeki örnek girdiyi, beklenen çıktıyı ve bir hata davranışını kendi sözlerinle açıkla.
