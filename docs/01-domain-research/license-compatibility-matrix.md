# Yönlü Lisans Uyumluluğu Matrisi

| Alan | Değer |
|---|---|
| Doküman kimliği | RES-MTX-004 |
| Başlık | Yönlü Lisans Uyumluluğu Matrisi |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-13 |
| Güncellenme tarihi | 2026-12-13 |

## Amaç ve kapsam

Kaynak bileşenden hedef lisans veya kullanım senaryosuna giden yönlü vakaları karşılaştırmak. Kapalı kaynak uygulama ve SaaS burada hedef bağlamlardır.

## Girdiler ve yöntem

[Araştırma ve kaynakça](license-compatibility.md#kaynakça), [RES-003 özellik matrisi](license-comparison-matrix.md) ve [kural taslağı](compatibility-rules-concept.md). Kararlar satırdaki varsayımlarla sınırlıdır.

## Bulgular ve teknik açıklama

COMPATIBLE, doğrulanmış senaryoda lisanslar arasında engel bulunmadığını belirtir. CONDITIONAL, uygulanabilir bir yol ve yerine getirilecek özel şartlar bulunduğunu gösterir. INCOMPATIBLE, tanımlanan hedef yolun mevcut haklarla kapalı olduğunu, UNKNOWN ise karar için gerekli kanıtın eksik olduğunu belirtir.

| Kural | Kaynak | Hedef | Bağlam ve ön koşul | Karar | Gerekçe ve dayanak |
|---|---|---|---|---|---|
| CMP-001 | MIT | GPL-3.0-only | MIT kodunun GPLv3 kapsamındaki birleşik çalışmaya alınması ve çalışmanın dağıtımı. İlgili kodun MIT bildirimi ve birleşik çalışma kapsamı doğrulanmış. | **CONDITIONAL** | MIT telif ve izin bildirimini koru. Birleşik çalışmanın uygun GPLv3 dağıtım yolu, kaynak biçiminde §5 ve ikili biçimde §6 ile değerlendirilir. SRC-026 izin paragrafı, SRC-037 §§4–7. |
| CMP-002 | MIT | Apache-2.0 | MIT kodunun Apache lisanslı türeve alınması ve dağıtımı. Apache-2.0’ın uygulanacağı yeni katkılar üzerinde dağıtıcı yetkili ve gelen MIT metni belirli. | **CONDITIONAL** | MIT alt lisanslamaya imkân verir. MIT bildirimi kalır. Apache kapsamındaki katkı veya türev için ilgili §4 şartları uygulanır. Üçüncü taraf adına kapsam dışı patent izni varsayılmaz. SRC-026 izin paragrafı, SRC-027 §§2–4. |
| CMP-003 | Apache-2.0 | GPL-3.0-only | Apache kodunun GPLv3 kapsamındaki birleşik çalışmaya alınması ve dağıtımı. Apache metni ve GPLv3 kapsamı doğrulanmış. | **CONDITIONAL** | ASF bu yönde bir dağıtım yolu tanımlar. Apache §4’ün ilgili bildirimleri ve koşullu NOTICE atıfları korunur. GPLv3 kapsamındaki çalışma için ilgili kaynak ve dağıtım koşulları uygulanır. SRC-038, SRC-027 §§3–4, SRC-037 §§5–7, 11. |
| CMP-004 | Apache-2.0 | GPL-2.0-only | Tek bir GPLv2-only kapsamındaki birleşik çalışmanın dağıtımı. GPLv2-only kesin ve tüm birleşik kapsam için yalnız bu yol talep ediliyor. | **INCOMPATIBLE** | ASF açıklaması patent sona ermesi ve tazmin şartları gibi GPLv2’de bulunmayan kısıtları belirtir. GPLv2 ek kısıtları yasaklar ve eşzamanlı uyum sağlanamıyorsa dağıtım yolu açmaz. SRC-038, SRC-027 §§3, 9, SRC-036 §§2(b), 6–7. |
| CMP-005 | GPL-2.0-only | GPL-3.0-only | GPLv2-only kapsamındaki üçüncü taraf kodunu içeren tek çalışmanın yalnız GPLv3 ile dağıtımı. Ham bildirim yalnız v2 ve dağıtıcıda yeniden lisans yetkisi yok. | **INCOMPATIBLE** | GPLv2 §9 sürüm seçeneği yalnız v2 bildirimini genişletmez. GPLv2 §2(b) kapsamındaki dağıtım şartı korunur. SRC-036 §§2(b), 9–10, SRC-037 §§5(c), 14. |
| CMP-006 | GPL-2.0-or-later | GPL-3.0-only | Or-later bildirimli kod için v3 seçilerek birleşik çalışmanın dağıtımı. Hak sahibinin bildirimi or-later seçeneğini tanıyor ve dahil edilen tüm ilgili parçaların v3 yolu doğrulanmış. | **CONDITIONAL** | GPLv2 §9 sonraki FSF sürümünü seçmeye izin verir. Bu dağıtımın seçimi kaydedilir, bileşenin özgün or-later ifadesi korunur. SRC-036 §9, SRC-037 §§5–6, 14. |
| CMP-007 | GPL-3.0-only | Yalnız MIT | GPLv3 kapsamındaki kodu içeren çalışmanın üçüncü tarafa yalnız MIT şartlarıyla dağıtımı. Dağıtıcı üçüncü taraf GPL haklarına dayanıyor ve çalışmanın GPL kapsamı belirli. | **INCOMPATIBLE** | GPLv3 §5(c) kapsanan çalışmanın bütününe GPLv3 uygulanmasını ister. Yalnız MIT bu şartı karşılamaz. SRC-037 §§4–6, 10, SRC-026 izin paragrafı. |
| CMP-008 | LGPL-2.1-only veya LGPL-3.0-only | Kapalı kaynak uygulama | Kütüphane ile birleşik uygulamanın statik veya dinamik bağlantıyla dağıtımı. Kütüphane sürümü, değişiklikleri, paket içeriği ve dağıtım biçimi belirli. | **CONDITIONAL** | Kütüphane bildirimleri ve ilgili lisanslar korunur. LGPL 2.1 §6 veya LGPL 3.0 §4’ün değiştirme/hata ayıklama ve yeniden bağlama seçenekleri incelenir. v3’te gerekli olduğunda kurulum bilgisi de değerlendirilir. SRC-032 §§4–6, SRC-021 §§3–4, SRC-037 §6. |
| CMP-009 | MPL-2.0 | Kapalı kaynak uygulama | MPL kapsamındaki dosyaların bağımsız kapalı dosyalarla bir Larger Work içinde kaynak veya ikili dağıtımı. Dosya sınırları açık ve kapalı olarak teslim edilecek ayrı dosyalara MPL kodu kopyalanmamış. | **CONDITIONAL** | Kapsanan kaynak MPL altında kalır. İkili dağıtım alıcılarına kapsanan kaynağı edinme yolu gösterilir. Ayrı dosyalar için kendi şartları korunabilir. SRC-033 §§1.4, 1.8, 1.10, 3.1–3.4, SRC-034. |
| CMP-010 | MPL-2.0 | GPL-3.0-only | GPLv3 bileşeni ve MPL kapsamındaki dosyaları içeren Larger Work için ikincil lisans yoluyla dağıtım. Birleşim gerçekten §3.3 kapsamına giriyor. §1.5 uyumsuzluğu bulunmadığına ilişkin yeterli kanıt var. | **CONDITIONAL** | §3.3, koşullar sağlandığında MPL kapsamındaki yazılımı GPLv3 altında ek olarak dağıtma yolu açar. Bu yol MPL haklarını kaldırmaz ve tek başına MPL kodu için genel GPL yeniden lisanslama izni vermez. SRC-033 §§1.5, 1.8, 1.12, 3.3, 10.4 ve Ek B, SRC-039. |
| CMP-011 | AGPL-3.0-only | Aynı AGPL kapsamında SaaS | Değiştirilmiş ve uzaktan etkileşimi destekleyen programla kullanıcıların ağ üzerinden etkileşimi. Program değişikliği ve fiilî uzak etkileşim doğrulanmış. | **CONDITIONAL** | §13 uyarınca uzaktan etkileşen tüm kullanıcılara, o sürümün karşılık gelen kaynağını ağ sunucusundan ücretsiz edinme imkânı belirgin biçimde sunulur. SRC-020 §§0–2, 4–6, 13. |
| CMP-012 | MIT | GPL-3.0-only | Diğerinin kodu kapsamına girmeyen iki bağımsız kaynak paketi aynı ortamda ayrı kopyalar olarak dağıtılıyor. Paket sınırı, ayrı bildirimler, kaynak kopyaları ve dağıtım senaryosu doğrulanmış. Hedef GPLv3 yalnız GPL paketine uygulanıyor. | **COMPATIBLE** | Aynı ortamda toplanmaları GPL’yi MIT paketine genişletmez. Her bağımsız paketin bildirim ve diğer dağıtım yükümlülükleri ayrıca izlenir. SRC-026 izin paragrafı, SRC-037 §§4–5. |
| CMP-013 | Bildirimi yalnız GPL olan bileşen | GPL-3.0-only | Birleşik çalışmanın dağıtımı planlanıyor. Tek girdi manifest etiketi. Sürüm, istisna ve lisans metni doğrulanamıyor. | **UNKNOWN** | Genel manifest etiketinden only, or-later veya istisna türetilemez. Tespit ve bağlam kanıtı sağlanana kadar karar bekler. SRC-036 §9, SRC-037 §§7, 14, RES-002. |

### Referans kümesi

MIT, Apache-2.0, LGPL-2.1-only, LGPL-3.0-only, MPL-2.0, GPL-2.0-only, GPL-3.0-only ve AGPL-3.0-only için yukarıdaki senaryolar incelendi. BSD-2-Clause, BSD-3-Clause, ISC ve EPL-2.0’ın özellikleri RES-003’te kayıtlıdır. Bu dört lisans için çift kararı değerlendirme dışında bırakıldı. GPL-2.0-or-later ek sürüm karşılaştırmasıdır.

## Çıktılar ve ilgili gereksinimler ve kararlar

Matris, Aday-02, Aday-04, Aday-05, Aday-06, Aday-09, Aday-10 ve Aday-11 için izin yolu ve kanıt örnekleri sağlar.

## Doğrulama kriterleri

Her satır kaynak, hedef, bağlam, ön koşul, karar ve madde dayanağı içerir. Satırlar kural kayıtlarıyla eşleşir.

## Sınırlılıklar

Tabloda bulunmayan çiftler ve farklı senaryolar ayrıca değerlendirilir. Kanıt gerekli olduğu halde eksikse sonuç UNKNOWN olarak kalır.

## Kaynakça

[RES-004 kaynak ve erişim kayıtları](license-compatibility.md#kaynakça).

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Görev |
|---|---|---|---|
| 0.1 | 2026-12-13 | İlk araştırma çıktısı incelemeye sunuldu. | RES-004 |
