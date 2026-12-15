# Lisans uyumluluk kuralları

| Alan | Değer |
|---|---|
| Doküman kimliği | TECH-021 |
| İlgili görev | SCP-008 |
| Sürüm | 0.1 |
| Durum | Öneri |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

| Alan | Açıklama |
|---|---|
| Teknoloji adı | Lisans uyumluluk kuralları |
| Türü | Deterministik yöntem · yönlü ve bağlama bağlı karar |
| Tanımı | Doğrulanmış lisans ve senaryoya uyan kuralı değerlendirir. |
| Çalışma mantığı | Lisans ilişkisini hedef yönü ve kullanım olgusuyla kontrol et. Eksik bağlamı UNKNOWN göster. |
| Mimarisi | Şart, yön, istisna, karar ve madde dayanağı olan kural kayıtları. |
| Girdileri | Lisans ifadeleri, bileşen ilişkisi ve kullanım/dağıtım bağlamı. |
| Çıktıları | COMPATIBLE, CONDITIONAL, INCOMPATIBLE veya UNKNOWN ve kanıt. |
| Projedeki görevi | AI’dan bağımsız teknik karar üretir. |
| Seçim gerekçesi | Kararın yeniden üretimi ve gerekçesi izlenebilir. SCP-006. [SCP-006](../mvp-scope-definition.md). |
| Alternatifleri | Yalnız AI yorumlama veya sabit lisans çiftleri tablosu. |
| Avantajları | Aynı doğrulanmış olgular aynı kuralla aynı sonucu verir. |
| Dezavantajları | Tanımsız birleşim ve bağlam ikinci inceleme gerektirir. |
| Test yöntemi | Aynı lisans çiftini farklı yön ve dağıtım bağlamıyla test et. Sonucun varsayımla değiştiğini gözle. Durum · Planlandı. |
| Kaynaklar | [RES-004 kural motoru](../../01-domain-research/compatibility-rules-concept.md) (Bağlam ve teknik sonuç). Önceki kaynak sürümü ve erişim bilgisi bağlı belgede. |

## Sunum için doğrulama

- Uyumluluğun yönü neden önemlidir?
- Projedeki örnek girdiyi, beklenen çıktıyı ve bir hata davranışını kendi sözlerinle açıkla.
