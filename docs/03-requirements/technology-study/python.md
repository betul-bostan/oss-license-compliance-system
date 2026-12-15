# Python

| Alan | Değer |
|---|---|
| Doküman kimliği | TECH-004 |
| İlgili görev | SCP-008 |
| Sürüm | 0.1 |
| Durum | Öneri |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

| Alan | Açıklama |
|---|---|
| Teknoloji adı | Python |
| Türü | Dil ve çalışma zamanı · CPython 3.13.x önerisi |
| Tanımı | Arka uç alan mantığı ve veri işleme için çalışma ortamı. |
| Çalışma mantığı | Bir JSON girdi üstünde ayrıştırma işlevi çalışır. Sınır hatası uygulama çıktısına dönüştürülür. |
| Mimarisi | Çalışma zamanı, standart kütüphane ve Python modülleri. |
| Girdileri | Manifest verisi, kural ve kaynak kayıtları. |
| Çıktıları | Paket envanteri ve yapılandırılmış bulgular. |
| Projedeki görevi | Analiz, sağlayıcı adaptörü, veri ve test koduna ortak dil sağlar. |
| Seçim gerekçesi | SCP-004’te doğrulama ve test entegrasyonuna uygun. ADR-002. [ADR-002](../../adr/ADR-002-software-technology-stack.md). |
| Alternatifleri | Node.js/TypeScript ile tek dil, ayrı backend çerçevesi değerlendirmesi gerektirir. |
| Avantajları | Standart json ve sqlite3 ile ek bağımlılık ihtiyacını azaltır. |
| Dezavantajları | Seçili 3.13 ortamı yerelde henüz doğrulanmadı. |
| Test yöntemi | Temiz ortamda Python sürümünü doğrula ve bir sabit JSON girdisinden beklenen paket nesnesi üret. Durum · Planlandı. |
| Kaynaklar | [SCP-004 kaynakçası](../software-technology-selection.md#kaynakça) (Sürüm ve resmî teknoloji kaynakları). Önceki kaynak sürümü ve erişim bilgisi bağlı belgede. |

## Sunum için doğrulama

- Python ile CPython aynı kavram mı?
- Projedeki örnek girdiyi, beklenen çıktıyı ve bir hata davranışını kendi sözlerinle açıkla.
