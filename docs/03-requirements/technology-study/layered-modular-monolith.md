# Katmanlı modüler monolit

| Alan | Değer |
|---|---|
| Doküman kimliği | TECH-017 |
| İlgili görev | SCP-008 |
| Sürüm | 0.1 |
| Durum | Öneri |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

| Alan | Açıklama |
|---|---|
| Teknoloji adı | Katmanlı modüler monolit |
| Türü | Mimari yaklaşım · tek arka uç dağıtımı |
| Tanımı | İş sorumluluklarını modüllere ayırır ve tek arka uçta çalıştırır. |
| Çalışma mantığı | HTTP isteği uygulama servisine geçer. Alan katmanı karar üretir, altyapı bunu saklar ve AI açıklaması ayrı alınır. |
| Mimarisi | Sunum, uygulama, alan ve altyapı katmanları. |
| Girdileri | İstek, doğrulanmış alan olguları ve izinli servis çağrıları. |
| Çıktıları | Teknik sonuç, saklanan veri ve ayrı AI açıklaması. |
| Projedeki görevi | Kural karar sınırını ve dağıtım sadeliğini korur. |
| Seçim gerekçesi | İlk teslimde tek servis, bağımsız test edilebilir sorumluluklar. ADR-002. [ADR-002](../../adr/ADR-002-software-technology-stack.md). |
| Alternatifleri | Mikroservis veya tek katmanlı uygulama. |
| Avantajları | Servisler arası ağ gerektirmeden alan mantığı izole edilir. |
| Dezavantajları | Modül sınırları kod bağımlılıklarıyla korunmalıdır. |
| Test yöntemi | Sağlayıcı kapalıyken alan kuralını ve raporu ağ olmadan test et. Durum · Planlandı. |
| Kaynaklar | [SCP-004 kaynakçası](../software-technology-selection.md#kaynakça) (Sürüm ve resmî teknoloji kaynakları). Önceki kaynak sürümü ve erişim bilgisi bağlı belgede. |

## Sunum için doğrulama

- Modüler olmak ayrı süreçler gerektirir mi?
- Projedeki örnek girdiyi, beklenen çıktıyı ve bir hata davranışını kendi sözlerinle açıkla.
