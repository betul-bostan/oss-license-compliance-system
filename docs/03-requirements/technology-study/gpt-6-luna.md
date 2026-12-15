# OpenAI API ve GPT-6 Luna

| Alan | Değer |
|---|---|
| Doküman kimliği | TECH-023 |
| İlgili görev | SCP-008 |
| Sürüm | 0.1 |
| Durum | Öneri |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

| Alan | Açıklama |
|---|---|
| Teknoloji adı | OpenAI API ve GPT-6 Luna |
| Türü | Bulut LLM · birincil öneri, gpt-6-luna |
| Tanımı | Kural sonucuna ve sağlanan kaynağa dayanarak Türkçe açıklama taslağı üretir. |
| Çalışma mantığı | İzinli teknik özet ve kaynak pasajları şemayla gönderilir. Gelen yanıt doğrulama kapısından geçer. |
| Mimarisi | Sunucu sağlayıcı adaptörü, model API’si ve çıktı doğrulaması. |
| Girdileri | Asgari onaylı özet, resmî pasaj ve açıklama şeması. |
| Çıktıları | Şemalı açıklama ve atıf kimliği veya hata. |
| Projedeki görevi | İlk önerilen AI açıklama modeli, karar alanı salt okunur. |
| Seçim gerekçesi | SCP-005’te düşük temsili maliyet ve yapılandırılmış çıktı. ADR-003. [ADR-003](../../adr/ADR-003-ai-and-rag-approach.md). |
| Alternatifleri | Gemini ve yerel Ollama/Qwen3. |
| Avantajları | İlk geliştirmede yerel model donanımı gerektirmez. |
| Dezavantajları | Hesap, bütçe, veri koşulları ve Türkçe kalite uygulamalı doğrulama bekler. |
| Test yöntemi | Onaylı vakalarla şema, desteklenen atıf ve yanlış kaynak davranışını ölç. Durum · Planlandı. |
| Kaynaklar | [SCP-005 resmî model kaynakları](../ai-technology-selection.md#kaynakça) (Model kimlikleri ve koşullar). Önceki kaynak sürümü ve erişim bilgisi bağlı belgede. |

## Sunum için doğrulama

- Modelin rolü neden açıklamayla sınırlı?
- Projedeki örnek girdiyi, beklenen çıktıyı ve bir hata davranışını kendi sözlerinle açıkla.
