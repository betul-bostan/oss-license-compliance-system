# Ollama ve Qwen3 4B

| Alan | Değer |
|---|---|
| Doküman kimliği | TECH-025 |
| İlgili görev | SCP-008 |
| Sürüm | 0.1 |
| Durum | Alternatif aday |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

| Alan | Açıklama |
|---|---|
| Teknoloji adı | Ollama ve Qwen3 4B |
| Türü | Yerel çalışma zamanı ve model · koşullu aday, qwen3:4b |
| Tanımı | Uygun cihaz üzerinde bir modelin yerel çıkarımını sunar. |
| Çalışma mantığı | Yerel istemci model etiketine şemalı istek gönderir. Üretilen açıklama aynı doğrulama yoluna girer. |
| Mimarisi | Ollama yerel servis, model ağırlıkları ve yerel istemci. |
| Girdileri | İzinli bağlam, yeterli cihaz kaynağı ve model paketi. |
| Çıktıları | Şemalı yerel yanıt veya kaynak/çıkarım hatası. |
| Projedeki görevi | Gizlilik veya çevrimdışı çalışma için koşullu alternatif. |
| Seçim gerekçesi | Dış veri aktarımını azaltma olanağı. ADR-003. [ADR-003](../../adr/ADR-003-ai-and-rag-approach.md). |
| Alternatifleri | GPT-6 Luna ve Gemini bulut modelleri. |
| Avantajları | Yerel modda sağlayıcı API token tarifesi uygulanmaz. |
| Dezavantajları | Model dosyası boyutu RAM ihtiyacı değildir. Donanım, Türkçe kalite ve gecikme ölçülmedi. |
| Test yöntemi | Önce hedef cihaz kaynağına bak. Onay sonrası aynı vakalarda yerel gecikme ve atıf doğruluğunu ölç. Durum · Planlandı. |
| Kaynaklar | [SCP-005 resmî model kaynakları](../ai-technology-selection.md#kaynakça) (Model kimlikleri ve koşullar). Önceki kaynak sürümü ve erişim bilgisi bağlı belgede. |

## Sunum için doğrulama

- Ollama ile Qwen3’ün görevleri nasıl farklıdır?
- Projedeki örnek girdiyi, beklenen çıktıyı ve bir hata davranışını kendi sözlerinle açıkla.
