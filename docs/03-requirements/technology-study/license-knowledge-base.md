# Lisans bilgi tabanı

| Alan | Değer |
|---|---|
| Doküman kimliği | TECH-020 |
| İlgili görev | SCP-008 |
| Sürüm | 0.1 |
| Durum | Öneri |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

| Alan | Açıklama |
|---|---|
| Teknoloji adı | Lisans bilgi tabanı |
| Türü | Sürümlü veri modeli · ilk lisans kümesi açık |
| Tanımı | Lisans kimliklerini ve doğrulanmış madde içeriğini yapılandırır. |
| Çalışma mantığı | Resmî lisans maddesini sürümüyle ilişkilendir, izin/şart/yükümlülüğü ayrı alanlara kaydet. |
| Mimarisi | Lisans, sürüm, madde, kaynak ve ifade eşlemeleri. |
| Girdileri | Resmî metin, inceleme statüsü ve kapsam kararı. |
| Çıktıları | Kural ve RAG için izlenebilir lisans verisi. |
| Projedeki görevi | Kuralları, kaynak kanıtını ve açıklama bağlamını besler. |
| Seçim gerekçesi | Küçük sürümlü koleksiyon denetlenebilir. SCP-006. [SCP-006](../mvp-scope-definition.md). |
| Alternatifleri | Sadece serbest metin veya büyük haricî bilgi deposu. |
| Avantajları | Aynı lisansın farklı sürümleri ayrılabilir. |
| Dezavantajları | Lisans ve kural seçkisi kapsam dışındaki lisanslara genellenemez. |
| Test yöntemi | Aynı kimlik ailesinin iki sürümünü sorgula. Doğru pasaj ve yükümlülük sürümü dönmeli. Durum · Planlandı. |
| Kaynaklar | [RES-003 bilgi tabanı](../../01-domain-research/license-knowledge-base-concept.md) (Lisans ve madde kayıtları). Önceki kaynak sürümü ve erişim bilgisi bağlı belgede. |

## Sunum için doğrulama

- Bir lisans maddesi ile çıkarılan yükümlülüğü nasıl ayırırsın?
- Projedeki örnek girdiyi, beklenen çıktıyı ve bir hata davranışını kendi sözlerinle açıkla.
