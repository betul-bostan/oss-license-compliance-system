# Statik bağımlılık analizi

| Alan | Değer |
|---|---|
| Doküman kimliği | TECH-003 |
| İlgili görev | SCP-008 |
| Sürüm | 0.1 |
| Durum | Öneri |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

| Alan | Açıklama |
|---|---|
| Teknoloji adı | Statik bağımlılık analizi |
| Türü | Yöntem · konuma dayalı paket envanteri ve yönlü ilişki |
| Tanımı | Dosya içeriğinden paket ve ilişkileri doğrulanabilen ölçüde çıkarır. |
| Çalışma mantığı | Kökteki beyanları işaretle, lockfile konumlarını ayrı düğüm say, doğrulanabilen bağımlılık ilişkilerini bağla. |
| Mimarisi | Girdi doğrulama, paket envanteri ve ilişki katmanı. |
| Girdileri | Manifest, kilit dosyası ve desteklenen kaynak biçimleri. |
| Çıktıları | Paket konumu, sürümü, rolü, belirlenebilen kenarlar ve boşluklar. |
| Projedeki görevi | Yüklenen içerikten komut çalıştırmadan envanter üretir. |
| Seçim gerekçesi | Ayrıştırma ve kurulum yan etkilerini ayırır. ADR-001. [ADR-001](../../adr/ADR-001-manifest-ecosystem.md). |
| Alternatifleri | Paket yöneticisiyle canlı çözümleme veya kaynak taraması, MVP dışı. |
| Avantajları | Doğrudan ve geçişli sürümler kanıtlarıyla görülebilir. |
| Dezavantajları | Platform, workspace veya dış kaynak bilgisi eksikse graf kısmi kalabilir. |
| Test yöntemi | Bir paketin iki kilitli sürümü ve bir çözümlenemeyen kenar ver. Düğümler birleşmemeli. Durum · Planlandı. |
| Kaynaklar | [RES-007 bağımlılık analizi](../../01-domain-research/dependency-analysis-concept.md) (Bağımlılık envanteri ve ilişkiler). Önceki kaynak sürümü ve erişim bilgisi bağlı belgede. |

## Sunum için doğrulama

- İki aynı adlı paket neden tek düğüm sayılmayabilir?
- Projedeki örnek girdiyi, beklenen çıktıyı ve bir hata davranışını kendi sözlerinle açıkla.
