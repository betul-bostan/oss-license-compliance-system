# SQLite ve sqlite3

| Alan | Değer |
|---|---|
| Doküman kimliği | TECH-013 |
| İlgili görev | SCP-008 |
| Sürüm | 0.1 |
| Durum | Öneri |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

| Alan | Açıklama |
|---|---|
| Teknoloji adı | SQLite ve sqlite3 |
| Türü | Gömülü veritabanı ve Python bağlayıcısı · SQLite 3 |
| Tanımı | Yerel dosyada ilişkisel ve işlemsel veri saklar. |
| Çalışma mantığı | Analiz ve kanıt ilişkileri işlemde yazılır. Hata durumunda işlem geri alınır. |
| Mimarisi | Tek düğümde SQLite dosyası, SQL tabloları ve Python sqlite3. |
| Girdileri | Paket, analiz, kural ve kaynak kayıtları. |
| Çıktıları | Sorgulanabilen geçmiş ve sürümlü belge kayıtları. |
| Projedeki görevi | Analiz geçmişi ve metadata tabanlı kaynak erişimi. |
| Seçim gerekçesi | Ayrı veri sunucusu gerektirmez. ADR-002 ve ADR-003. [ADR-002](../../adr/ADR-002-software-technology-stack.md). |
| Alternatifleri | Yoğun eşzamanlı yazımda PostgreSQL, basit saklama için düz dosya. |
| Avantajları | Geçmiş ve kaynak ilişkisi için işlemsel bütünlük sağlar. |
| Dezavantajları | Eşzamanlı yazma ve dağıtım kapasitesi ölçülmedi. |
| Test yöntemi | Yapay yazma hatasında yarım analiz kaydının kalmadığını, geçerli kaydın tekrar okunabildiğini göster. Durum · Planlandı. |
| Kaynaklar | [SCP-004 kaynakçası](../software-technology-selection.md#kaynakça) (Sürüm ve resmî teknoloji kaynakları). Önceki kaynak sürümü ve erişim bilgisi bağlı belgede. |

## Sunum için doğrulama

- SQLite ayrı bir sunucu süreci çalıştırır mı?
- Projedeki örnek girdiyi, beklenen çıktıyı ve bir hata davranışını kendi sözlerinle açıkla.
