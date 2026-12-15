# Metadata tabanlı RAG

| Alan | Değer |
|---|---|
| Doküman kimliği | TECH-026 |
| İlgili görev | SCP-008 |
| Sürüm | 0.1 |
| Durum | Öneri |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

| Alan | Açıklama |
|---|---|
| Teknoloji adı | Metadata tabanlı RAG |
| Türü | Belge erişim yöntemi · SPDX kimliği, sürüm ve madde |
| Tanımı | Model çağrısı öncesi doğrulanmış kaynak pasajlarını getirir. |
| Çalışma mantığı | Kuralın madde üçlüsüyle SQLite kayıtlarını tam eşleştir. Eksik veya yanlış sürümde çekimser kal. |
| Mimarisi | Kural dayanağı → belge deposu → izinli bağlam → üretim. |
| Girdileri | SPDX kimliği, lisans sürümü, madde ve çapraz referans. |
| Çıktıları | Sürümlü kaynak pasajları veya açıklanmış erişim boşluğu. |
| Projedeki görevi | Açıklamayı resmî ve ilgili lisans maddelerine bağlar. |
| Seçim gerekçesi | Küçük belge kümesi ve hazır kural anahtarları için yalın erişim. ADR-003. [ADR-003](../../adr/ADR-003-ai-and-rag-approach.md). |
| Alternatifleri | Embedding, FAISS veya ChromaDB, ölçülmüş ihtiyaç halinde sonraki öncelik. |
| Avantajları | Erişim izi birincil kaynak maddesine geri gider. |
| Dezavantajları | Serbest sorguda benzer ifadeleri kendiliğinden bulmaz. |
| Test yöntemi | Yanlış sürümlü iki pasaj ve bir doğru pasaj ver. Yalnız tam anahtar eşleşmesi sunulmalı. Durum · Planlandı. |
| Kaynaklar | [RES-012 RAG mimarisi](../../01-domain-research/rag-architecture-concept.md) (Sürümlü pasaj ve kaynak). Önceki kaynak sürümü ve erişim bilgisi bağlı belgede. |

## Sunum için doğrulama

- Bu yaklaşım neden vektör benzerliği gerektirmiyor?
- Projedeki örnek girdiyi, beklenen çıktıyı ve bir hata davranışını kendi sözlerinle açıkla.
