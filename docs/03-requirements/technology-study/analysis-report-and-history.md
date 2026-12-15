# Analiz raporu ve geçmişi

| Alan | Değer |
|---|---|
| Doküman kimliği | TECH-028 |
| İlgili görev | SCP-008 |
| Sürüm | 0.1 |
| Durum | Öneri |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

| Alan | Açıklama |
|---|---|
| Teknoloji adı | Analiz raporu ve geçmişi |
| Türü | Yöntem · sürümlü analiz ve karar izi |
| Tanımı | Bir analiz sonucunu kaynak, kural sürümü ve zamanla izlenebilir hale getirir. |
| Çalışma mantığı | Analiz kimliğiyle teknik çıktı, politika durumu, kanıt ve AI ret/başarı kaydı saklanır. |
| Mimarisi | Uygulama servisi, SQLite geçmişi ve Türkçe rapor görünümü. |
| Girdileri | Kapsam, paket kayıtları, sürümlü kanıtlar ve hata durumları. |
| Çıktıları | Okunabilir rapor, geçmiş listesi ve seçilen analiz ayrıntısı. |
| Projedeki görevi | Geliştiriciye eksik kanıtı ve önceki analizi gösterir. |
| Seçim gerekçesi | Proje kararı yeniden incelenebilir. SCP-006 ve ADR-002. [SCP-006](../mvp-scope-definition.md). |
| Alternatifleri | Salt anlık çıktı veya gelişmiş kurumsal audit trail. |
| Avantajları | Politika ve kaynak sürümüyle geçmiş karar tekrar okunabilir. |
| Dezavantajları | MVP, kurum çapında değişmez olay günlüğü ve sertifikasyon sunmaz. |
| Test yöntemi | Kısmi rapor kaydını yeniden aç. Aynı kanıt kökenleri ve durumları görünmeli. Durum · Planlandı. |
| Kaynaklar | [RES-006 yönetişim akışı](../../01-domain-research/governance-workflow-concept.md) (Politika ve karar izi). Önceki kaynak sürümü ve erişim bilgisi bağlı belgede. |

## Sunum için doğrulama

- Geçmiş raporu neden güncel politika ile sessizce yeniden yazmamalıyız?
- Projedeki örnek girdiyi, beklenen çıktıyı ve bir hata davranışını kendi sözlerinle açıkla.
