# Pydantic

| Alan | Değer |
|---|---|
| Doküman kimliği | TECH-006 |
| İlgili görev | SCP-008 |
| Sürüm | 0.1 |
| Durum | Öneri |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

| Alan | Açıklama |
|---|---|
| Teknoloji adı | Pydantic |
| Türü | Doğrulama kütüphanesi · 2.x |
| Tanımı | Gelen yapılandırılmış veriyi model alanlarına ve kısıtlara göre denetler. |
| Çalışma mantığı | Alan tiplerini ve gerekli alanları denetle. Uyuşmayan nesne doğrulama hatası verir. |
| Mimarisi | Python model sınıfları, doğrulayıcılar ve JSON Schema. |
| Girdileri | API veya AI yanıtından gelen güvenilmeyen JSON. |
| Çıktıları | Doğrulanmış model veya alan düzeyinde hata. |
| Projedeki görevi | İstek, rapor ve AI açıklama sınırlarında yapısal doğrulama. |
| Seçim gerekçesi | FastAPI ve sağlayıcı şemalarıyla uyum. ADR-002 ve ADR-003. [ADR-002](../../adr/ADR-002-software-technology-stack.md). |
| Alternatifleri | Elle alan kontrolü veya ayrı JSON Schema doğrulayıcısı. |
| Avantajları | Kısıtlar ve hata yolu tek yerde ifade edilir. |
| Dezavantajları | Doğru tip ve alan adı kaynak doğruluğunu kanıtlamaz. |
| Test yöntemi | Eksik atıf alanı ve yanlış tip içeren açıklama ver. İkisi de reddedilmeli. Durum · Planlandı. |
| Kaynaklar | [SCP-004 kaynakçası](../software-technology-selection.md#kaynakça) (Sürüm ve resmî teknoloji kaynakları). Önceki kaynak sürümü ve erişim bilgisi bağlı belgede. |

## Sunum için doğrulama

- Şeması geçerli bir AI yanıtı neden yine de reddedilebilir?
- Projedeki örnek girdiyi, beklenen çıktıyı ve bir hata davranışını kendi sözlerinle açıkla.
