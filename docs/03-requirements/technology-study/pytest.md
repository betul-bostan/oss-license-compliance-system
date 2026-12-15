# Pytest

| Alan | Değer |
|---|---|
| Doküman kimliği | TECH-016 |
| İlgili görev | SCP-008 |
| Sürüm | 0.1 |
| Durum | Öneri |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

| Alan | Açıklama |
|---|---|
| Teknoloji adı | Pytest |
| Türü | Python test çatısı · 9.x |
| Tanımı | Test vakalarını toplar, beklenen özellikleri ölçer ve sonuç raporlar. |
| Çalışma mantığı | Parametreli kurala örnek girdi ver. Beklenen teknik ve politika etiketlerini sonuçla karşılaştır. |
| Mimarisi | Test keşfi, fixture, parametreleme ve rapor. |
| Girdileri | Sabit test vakaları, uygulama katmanı ve geçici kayıt deposu. |
| Çıktıları | Geçti/kaldı/atlandı sonuçları ve hata ayrıntıları. |
| Projedeki görevi | Ayrıştırma, kural, API ve kesinti senaryolarını otomatik denetler. |
| Seçim gerekçesi | Sürüm ve test workflow’u Python taban çizgisiyle uyumlu. ADR-002. [ADR-002](../../adr/ADR-002-software-technology-stack.md). |
| Alternatifleri | Python unittest, daha az dış bağımlılık ancak farklı yazım ve parametreleme tarzı. |
| Avantajları | Aynı kural için çoklu veri vakası tekrar kullanılabilir. |
| Dezavantajları | Pytest tek başına satır kapsamını ölçmüş sayılmaz. Araç seçimi açık. |
| Test yöntemi | Bir geçerli ve bir hatalı kural vakası çalıştırıldığında sonuçların vaka kimliğine bağlanabildiğini doğrula. Durum · Planlandı. |
| Kaynaklar | [SCP-004 kaynakçası](../software-technology-selection.md#kaynakça) (Sürüm ve resmî teknoloji kaynakları). Önceki kaynak sürümü ve erişim bilgisi bağlı belgede. |

## Sunum için doğrulama

- Geçen test oranı ile satır kapsamı nasıl ayrılır?
- Projedeki örnek girdiyi, beklenen çıktıyı ve bir hata davranışını kendi sözlerinle açıkla.
