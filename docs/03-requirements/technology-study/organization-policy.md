# Kurum politikası değerlendirmesi

| Alan | Değer |
|---|---|
| Doküman kimliği | TECH-022 |
| İlgili görev | SCP-008 |
| Sürüm | 0.1 |
| Durum | Öneri |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

| Alan | Açıklama |
|---|---|
| Teknoloji adı | Kurum politikası değerlendirmesi |
| Türü | Deterministik yöntem · sürümlü politika |
| Tanımı | Kurumun kabul, ret ve inceleme kararlarını teknik bulgudan türetir. |
| Çalışma mantığı | Teknik sonucu ve olguları sürümlü politika önceliğiyle değerlendir. Eksik kanıtta REVIEW üret. |
| Mimarisi | Teknik karar girdisi, politika kuralları ve ayrı sonuç kaydı. |
| Girdileri | Kural motoru çıktısı, kullanım bilgisi ve örnek politika. |
| Çıktıları | ALLOW, DENY veya REVIEW ile politika sürümü ve gerekçe. |
| Projedeki görevi | Kurum kararını teknik uyumluluk durumundan ayrı sunar. |
| Seçim gerekçesi | Politika değişikliğinin teknik kanıtı değiştirmesini önler. SCP-006. [SCP-006](../mvp-scope-definition.md). |
| Alternatifleri | Tek ortak sonuç veya gelişmiş rol tabanlı politika düzenleyici. |
| Avantajları | Aynı teknik bulguda farklı kurum kararları izlenebilir. |
| Dezavantajları | MVP sınırlı politika kümesini kapsar. |
| Test yöntemi | Teknik sonuç sabitken iki politika sürümünde farklı kararı ve eksikte REVIEW sonucunu denetle. Durum · Planlandı. |
| Kaynaklar | [RES-006 yönetişim akışı](../../01-domain-research/governance-workflow-concept.md) (Politika ve karar izi). Önceki kaynak sürümü ve erişim bilgisi bağlı belgede. |

## Sunum için doğrulama

- COMPATIBLE ile ALLOW neden ayrı alanlardır?
- Projedeki örnek girdiyi, beklenen çıktıyı ve bir hata davranışını kendi sözlerinle açıkla.
