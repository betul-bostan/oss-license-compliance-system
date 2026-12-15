# SPDX ifade ayrıştırma

| Alan | Değer |
|---|---|
| Doküman kimliği | TECH-019 |
| İlgili görev | SCP-008 |
| Sürüm | 0.1 |
| Durum | Öneri |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

| Alan | Açıklama |
|---|---|
| Teknoloji adı | SPDX ifade ayrıştırma |
| Türü | Algoritma · belirteçler, öncelik ve sözdizimi ağacı |
| Tanımı | Bileşik lisans ifadesinin mantıksal yapısını çıkarır. |
| Çalışma mantığı | Belirteçleri sınıflandır, öncelik ve parantezleri uygula, WITH istisnasını ilgili terime bağla. Geçersiz yapıyı reddet. |
| Mimarisi | Belirteç dizisi, ayrıştırıcı ve sözdizimi ağacı. |
| Girdileri | Ham veya normalleştirilmiş ifade ve SPDX tanımlayıcıları. |
| Çıktıları | AND/OR/WITH ilişkileri veya ayrıştırma hatası. |
| Projedeki görevi | Kural motorunun lisans bileşimlerini doğru değerlendirmesini sağlar. |
| Seçim gerekçesi | Parantez ve istisnaları metin bölmeye göre korur. SCP-006 ve RES-005. [SCP-006](../mvp-scope-definition.md). |
| Alternatifleri | Uyumlu kütüphane veya sınırlı özel ayrıştırıcı, seçim açık. |
| Avantajları | Bileşik ifade ayrı dallar halinde sınanabilir. |
| Dezavantajları | Sözdizimi geçerliliği uyumluluk kararı oluşturmaz. |
| Test yöntemi | Parantezli ifade, WITH ve eksik operand için beklenen ağaç veya hata karşılaştırılır. Durum · Planlandı. |
| Kaynaklar | [RES-005 ifade analizi](../../01-domain-research/spdx-expression-analysis.md) (SPDX ifade sözdizimi). Önceki kaynak sürümü ve erişim bilgisi bağlı belgede. |

## Sunum için doğrulama

- AND, OR ve WITH neden düz metin ayırma ile çözülemez?
- Projedeki örnek girdiyi, beklenen çıktıyı ve bir hata davranışını kendi sözlerinle açıkla.
