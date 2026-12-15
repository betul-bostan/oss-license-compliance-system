# Gemini API ve Gemini 3.5 Flash-Lite

| Alan | Değer |
|---|---|
| Doküman kimliği | TECH-024 |
| İlgili görev | SCP-008 |
| Sürüm | 0.1 |
| Durum | Alternatif aday |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

| Alan | Açıklama |
|---|---|
| Teknoloji adı | Gemini API ve Gemini 3.5 Flash-Lite |
| Türü | Bulut LLM · alternatif aday, gemini-3.5-flash-lite |
| Tanımı | Seçili şema ile Türkçe açıklama üretebilecek alternatif bulut modelidir. |
| Çalışma mantığı | Ayrı erişim ve aktarım onayı verilirse aynı bağlam ve vaka setiyle değerlendirilir. |
| Mimarisi | Sağlayıcı adaptörü, yapılandırılmış çıktı ve yerel doğrulama. |
| Girdileri | İzinli kaynak pasajları ve teknik özet. |
| Çıktıları | AI açıklama taslağı, atıflar veya hata. |
| Projedeki görevi | Alternatif sağlayıcı adayı. Otomatik kesinti geçişi önerilmedi. |
| Seçim gerekçesi | Ayrı API erişim seçeneği ve belgelenmiş JSON şema desteği. ADR-003. [ADR-003](../../adr/ADR-003-ai-and-rag-approach.md). |
| Alternatifleri | Birincil GPT-6 Luna veya koşullu yerel Qwen3. |
| Avantajları | Aynı protokolle değerlendirilebilen alternatif erişim sağlar. |
| Dezavantajları | Bölge, kota, ücretli/ücretsiz veri koşulları ve Türkçe kalite ayrıca doğrulanır. |
| Test yöntemi | Ayrı onaylı koşuda aynı referans setiyle atıf, kalite ve ücretlendirilen tokenları karşılaştır. Durum · Planlandı. |
| Kaynaklar | [SCP-005 resmî model kaynakları](../ai-technology-selection.md#kaynakça) (Model kimlikleri ve koşullar). Önceki kaynak sürümü ve erişim bilgisi bağlı belgede. |

## Sunum için doğrulama

- Kesintide Gemini’ye otomatik geçmek neden önerilmedi?
- Projedeki örnek girdiyi, beklenen çıktıyı ve bir hata davranışını kendi sözlerinle açıkla.
