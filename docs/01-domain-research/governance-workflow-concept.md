# Kavramsal OSS Yönetişim Akışı

| Alan | Değer |
|---|---|
| Doküman kimliği | RES-WFL-006 |
| Başlık | Kavramsal OSS Yönetişim Akışı |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-13 |
| Güncellenme tarihi | 2026-12-13 |

## Amaç ve kapsam

Bağımlılık önerisinden gerekçeli rapor ve denetime uzanan örnek yönetişim akışını, politika kararlarını ve denetim izini taslak olarak tanımlamak.

## Girdiler ve yöntem

[OpenChain madde eşleştirmesi](openchain-requirements-mapping.md), [RES-004 kural taslağı](compatibility-rules-concept.md), [RES-005 normalizasyon modeli](license-normalization-concept.md). SRC-047 §§3.1.1, 3.1.5, 3.2.2 ve 3.3–3.4 incelendi. Akış ve kayıt alanları proje önerisidir.

## Bulgular ve teknik açıklama

```mermaid
flowchart TD
    A["Bağımlılık ekleme talebi"] --> B["Sürüm, kullanım ve dağıtım bağlamı"]
    B --> C["Lisans tespiti ve teknik analiz"]
    C --> D["Sürümlü kurum politikası değerlendirmesi"]
    D -->|"REVIEW"| E["Yetkili manuel inceleme"]
    E -->|"Yeni kanıt veya bağlam"| C
    E -->|"Gerekçeli inceleme sonucu"| F["Karar kaydı"]
    D -->|"ALLOW veya DENY"| F
    F --> G["Rapor ve yükümlülük durumu"]
    G --> H["Sürümle ilişkilendirme ve denetim"]
```

Talep sahibinin bildirdiği kullanım, bileşen sürümü ve dağıtım niyeti analizle ilişkilendirilir. Teknik analiz lisans bulgularını, uyumluluk durumunu ve uygulanabilir yükümlülükleri kaydeder. Manuel inceleyen kişi eksik kanıtı ister, kaynak çelişkisini çözer veya ilgili kurum rolüne iletir. Aynı kanıtla karar bekliyorsa durum REVIEW olarak kalır. Yeni kanıt, yeni analiz veya inceleme olayıyla izlenir. ALLOW kararı varsa dağıtım öncesinde varsa uygulanabilir materyallerin teslim ve arşiv kayıtları doğrulanır. DENY kararı için gerekçe ve sonraki vaka adımı raporda görünür.

### Örnek kurum politikası

Kimlik `POL-EX-001`, sürüm `0.1`. Kapsam, üçüncü taraf bağımlılık kabul talebidir. Kurallar sırasıyla, doğrulanabilir kanıtlarla değerlendirilir. Bu örnek kurum politikasına aittir. Standardın zorunlu tuttuğu bir lisans listesi yoktur.

| Öncelik | Kural kimliği | Koşul | Politika sonucu | Örnek gerekçe ve işlem |
|---|---|---|---|---|
| 1 | GOV-RULE-001 | Doğrulanmış teknik uyumsuzluk var veya kurumun belirli dağıtım senaryosu için açık yasağı kesin uygulanıyor. | DENY | Kapatılan dağıtım yolu ve dayanak madde kaydedilir. Alternatif lisans veya bileşen ayrı talep olarak incelenir. |
| 2 | GOV-RULE-002 | Kanıt eksik veya çelişkili, kullanım bilinmiyor, koşul açık ya da istisna yetkili inceleme gerektiriyor. | REVIEW | Eksik dosya, sürüm veya kullanım bilgisi listelenir. İlgili rol atanır. |
| 3 | GOV-RULE-003 | Kanıt ve amaç doğrulandı, uygulanabilir kurum koşulları karşılandı, teknik değerlendirme açık bir yol gösteriyor ve gerekli kontrol kanıtları mevcut. | ALLOW | Onay yalnız kayıtlı sürüm ve senaryoyu kapsar. Gereken çıktılar sürüm tesliminde ayrıca teyit edilir. |
| 4 | GOV-RULE-004 | Başka kural uygulanamıyor veya yetki belirlenemiyor. | REVIEW | Kullanım varsayılan olarak onaylanmaz. |

Örneğin dağıtılacak sürümde lisans bildirimi ile kaynak dosyası çelişiyorsa karar REVIEW’dur. İncelemede kanıt doğrulansa bile bildirim veya karşılık gelen kaynak teslimi gerektiği durumda, hazırlanan materyal ve alıcıya sunulduğu kanıt ayrıca izlenir. Bileşenin fiilî lisans uyumluluğu, kurum kararı ve ISO program uygunluğu ayrı değerlendirilir.

### Kavramsal denetim izi veri sözlüğü

| Alan | Amaç | Kavramsal tip | Örnek ve kaynak |
|---|---|---|---|
| `policy_version` | Karar anındaki politika içeriğine dönmek | Politika kimliği ve değişmez sürüm referansı | `POL-EX-001@0.1`, kurumca kaydedilen politika |
| `rule_id` | Kararı oluşturan kuralı göstermek | Kural kimliği veya kimlik listesi | `GOV-RULE-002`, politika kaydı |
| `analysis_id` | İşleme ve analiz kapsamına bağlamak | Benzersiz analiz referansı | `ANL-EX-001`, bileşen sürümü ve kullanım içeren rapor başlığı |
| `license_evidence` | Ham bildirim ile doğrulanmış ifadeyi izlemek | Kapsamlı kanıt referansları listesi | Paket sürümü, dosya, ham SPDX bildirimi, normalize ifade ve kullanılan liste sürümü |
| `decision_reason` | Sonucun kanıt ve senaryo bağını korumak | Metin ve dayanak bağlantıları | “Sürüm bildirimi çelişkili, dosya kanıtı isteniyor.” |
| `review_status` | Manuel incelemenin ilerleyişini izlemek | Durum ve sorumlu rol | Bekliyor, incelemede veya sonuçlandı. Lisans politikası sonucundan ayrı tutulur. |
| `event_time` | Analiz, karar, değişiklik ve arşiv sırasını belirlemek | Zaman dilimli tarih-saat | `2026-12-13T10:00:00+03:00`, temsili kayıt |
| `policy_result` | Kurum kararını raporlamak | ALLOW, DENY veya REVIEW | `REVIEW`, politika kuralının çıktısı |
| `obligation_evidence` | Tespitle yerine getirmeyi ayırmak | Hüküm, doğrulama durumu ve teslim referansı | Atıf gerekli, henüz doğrulanmadı, dağıtım arşivi referansı bekleniyor |

Denetim kaydı örneğinde yeni karar önceki kaydı silmek yerine analiz ve politika sürümlerine bağlanan yeni olay olur. Erişim rolü, kanıt paylaşımı ve saklama süreleri kurum süreçlerinde belirlenir. Kamuya açık raporlar için gereken bilgilerle kurum içi doğrulama kayıtları farklı kapsamda olabilir. Uygulama tek başına ISO uygunluğu veya sertifikasyon sağlamaz.

## Çıktılar ve ilgili gereksinimler ve kararlar

Örnek akış, politika tablosu ve audit trail alanları Aday-01, Aday-04–Aday-06, Aday-08, Aday-09 ve Aday-11’e bağlanır.

## Doğrulama kriterleri

Akışta üç politika sonucu yer alır. REVIEW yolu insan incelemesini ve yeni kanıtın yeniden analizini gösterir. Politika ve analiz kimlikleri, kanıt, gerekçe, inceleme durumu ve zaman kaydı tanımlanır.

## Sınırlılıklar

Akış yürütülebilir politika, erişim kontrolü veya onay mimarisi olarak kesinleştirilmemiştir. Kurumsal yetki, saklama süreleri ve entegrasyonlar ileri aşamada incelenir.

## Kaynakça

[RES-006 kaynak ve erişim kayıtları](openchain-and-governance.md#kaynakça).

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Görev |
|---|---|---|---|
| 0.1 | 2026-12-13 | Araştırma çıktısı incelemeye sunuldu. | RES-006 |
