# Node.js ve npm derleme araçları

| Alan | Değer |
|---|---|
| Doküman kimliği | TECH-008 |
| İlgili görev | SCP-008 |
| Sürüm | 0.1 |
| Durum | Öneri |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

| Alan | Açıklama |
|---|---|
| Teknoloji adı | Node.js ve npm derleme araçları |
| Türü | Çalışma zamanı ve paket yöneticisi · Node.js 26 LTS, npm yaması açık |
| Tanımı | İstemci derleme araçlarını çalıştırır ve proje bağımlılıklarını kilitler. |
| Çalışma mantığı | Onaylı proje paketleri kilit dosyasına göre çözülür, Vite Node.js üzerinde derleme yapar. |
| Mimarisi | Node.js çalışma zamanı, npm çözümleme ve Vite derleme hattı. |
| Girdileri | Projenin kendi manifesti, lockfile ve istemci kaynakları. |
| Çıktıları | Tekrarlanabilir kurulum girdisi ve web derleme artefaktı. |
| Projedeki görevi | React/TypeScript istemcisinin geliştirme ve derleme ortamı. |
| Seçim gerekçesi | Vite sürüm aralığı ile uyumlu LTS hattı. ADR-002. [ADR-002](../../adr/ADR-002-software-technology-stack.md). |
| Alternatifleri | Alternatif Node.js LTS hattı veya başka paket yöneticisi. |
| Avantajları | Araç sürümü ve bağımlılık çözümü kaydedilebilir. |
| Dezavantajları | Yüklenen kullanıcı manifesti bu derleme aracına girdi olarak çalıştırılmaz. |
| Test yöntemi | İleride temiz ortamda seçilen yamayla proje kilidinden istemciyi derle. Durum · Planlandı. |
| Kaynaklar | [SCP-004 kaynakçası](../software-technology-selection.md#kaynakça) (Sürüm ve resmî teknoloji kaynakları). Önceki kaynak sürümü ve erişim bilgisi bağlı belgede. |

## Sunum için doğrulama

- Geliştirme sırasında npm kullanmakla yüklenen manifesti çalıştırmak nasıl ayrılır?
- Projedeki örnek girdiyi, beklenen çıktıyı ve bir hata davranışını kendi sözlerinle açıkla.
