# SPDX License List ve normalizasyon

| Alan | Değer |
|---|---|
| Doküman kimliği | TECH-018 |
| İlgili görev | SCP-008 |
| Sürüm | 0.1 |
| Durum | Öneri |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

| Alan | Açıklama |
|---|---|
| Teknoloji adı | SPDX License List ve normalizasyon |
| Türü | Standart veri ve eşleme yöntemi · liste sürümü açık |
| Tanımı | Ham lisans beyanlarını standart SPDX kimlik ve ifadelerine bağlar. |
| Çalışma mantığı | Ham değeri sakla. Sürümlü sözlük ve istisna listesiyle eşleştir. Belirsiz metni inceleme için ayır. |
| Mimarisi | Ham kanıt, normalizasyon sözlüğü, ayrıştırılmış sonuç ve kaynak sürümü. |
| Girdileri | npm lisans beyanı, seçili resmi SPDX listesi ve istisnaları. |
| Çıktıları | Doğrulanmış aday ifade veya belirsiz/geçersiz durumu. |
| Projedeki görevi | Lisans kanıtını ortak kimliklerle rapora taşır. |
| Seçim gerekçesi | Sürüm ve istisna izlenebilirliği. SCP-006. [SCP-006](../mvp-scope-definition.md). |
| Alternatifleri | Manuel inceleme veya sonraki aşamada tam metin taraması. |
| Avantajları | Aynı lisansa ait açık beyanlar tutarlı biçimde raporlanır. |
| Dezavantajları | Standart kimlik varlığı beyanın doğru olduğunu tek başına göstermez. |
| Test yöntemi | Geçerli SPDX, eski kimlik ve yalnızca GPL yazan üç girdi için farklı durumlar bekle. Durum · Planlandı. |
| Kaynaklar | [RES-005 normalizasyon çalışması](../../01-domain-research/license-normalization-concept.md) (Sürümlü SPDX verisi). Önceki kaynak sürümü ve erişim bilgisi bağlı belgede. |

## Sunum için doğrulama

- Ham beyanı neden saklarız?
- Projedeki örnek girdiyi, beklenen çıktıyı ve bir hata davranışını kendi sözlerinle açıkla.
