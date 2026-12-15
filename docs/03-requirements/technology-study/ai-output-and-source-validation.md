# AI çıktı ve kaynak doğrulaması

| Alan | Değer |
|---|---|
| Doküman kimliği | TECH-027 |
| İlgili görev | SCP-008 |
| Sürüm | 0.1 |
| Durum | Öneri |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

| Alan | Açıklama |
|---|---|
| Teknoloji adı | AI çıktı ve kaynak doğrulaması |
| Türü | Doğrulama yöntemi · şema ve iddia/kanıt denetimi |
| Tanımı | Biçim, atıf kökeni ve kaynak desteğini ayrı inceler. |
| Çalışma mantığı | Şemayı doğrula, atıfları bağlam kümesine bağla, iddia desteğini kontrol et. Hata halinde deterministik açıklamayı koru. |
| Mimarisi | Çıktı şeması, sürümlü kaynak kaydı ve doğrulama/inceleme katmanı. |
| Girdileri | Güvenilmeyen AI çıktısı ve izinli pasaj kümesi. |
| Çıktıları | Yayımlanabilir açıklama ya da gerekçeli ret/inceleme durumu. |
| Projedeki görevi | Yanlış kaynak ve karar değişikliğini önlemeye yardım eder. |
| Seçim gerekçesi | Şema geçerliliği kaynak geçerliliğinden ayrılır. ADR-003. [ADR-003](../../adr/ADR-003-ai-and-rag-approach.md). |
| Alternatifleri | Yalnız şema denetimi veya yalnız insan kontrolü. |
| Avantajları | Ret ve kaynak hataları ayrı sayılabilir. |
| Dezavantajları | Anlamsal desteğin güvenilirliği bağımsız inceleme ve veri kümesi gerektirir. |
| Test yöntemi | Doğru şemalı ama ilgisiz kaynağı olan çıktı ve ağ kesintisi ver. Teknik/politika etiketi değişmemeli. Durum · Planlandı. |
| Kaynaklar | [RES-014 değerlendirme planı](../../01-domain-research/ai-evaluation-plan.md) (Ölçüm ve hata vakaları). Önceki kaynak sürümü ve erişim bilgisi bağlı belgede. |

## Sunum için doğrulama

- Kaynak doğruluğu ve kaynağa dayalılık nasıl ayrılır?
- Projedeki örnek girdiyi, beklenen çıktıyı ve bir hata davranışını kendi sözlerinle açıkla.
