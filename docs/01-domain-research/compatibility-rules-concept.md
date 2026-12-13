# Kavramsal Uyumluluk Kuralları

| Alan | Değer |
|---|---|
| Doküman kimliği | RES-RUL-004 |
| Başlık | Kavramsal Uyumluluk Kuralları |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-13 |
| Güncellenme tarihi | 2026-12-13 |

## Amaç ve kapsam

Örnek vakalarla lisans tespiti, uyumluluk, yükümlülükler ve kurum kararı için ayrı sonuçlar tanımlamak. Mimari ve uygulama kararları sonraki aşamalara aittir.

## Girdiler ve yöntem

[Yönlü uyumluluk matrisi](license-compatibility-matrix.md), [metin dayanakları](license-compatibility.md#kaynakça) ve [kavramsal bilgi tabanı](license-knowledge-base-concept.md). Girdi, bileşen sürümü ve dosya kanıtı, ham ifade, hedef, alternatif sürüm veya istisna, kaynak/ikili biçim, alıcı, değişiklik, bağlantı ve uzak etkileşim olgularını içerebilir.

## Bulgular ve teknik açıklama

| Sonuç | Önerilen kayıt |
|---|---|
| Lisans tespiti | Ham bildirim, normalize ifade, kanıt ve doğrulama durumu. |
| Teknik uyumluluk | COMPATIBLE, CONDITIONAL, INCOMPATIBLE veya UNKNOWN. Kural, senaryo, varsayım ve dayanakla birlikte saklanır. |
| Yükümlülük | Hüküm, tetikleyici, kapsam ve alıcı. Yerine getirilme durumu ve kanıtı ayrı kaydedilir. |
| Kurum politikası | ALLOW, DENY veya REVIEW. Politika sürümü ve gerekçesiyle saklanır. |

- **COMPATIBLE** doğrulanmış senaryoda şartlar birlikte uygulanabilir.
- **CONDITIONAL** belirli bir izin yolunun koşulları uygulanmalı ve doğrulanmalıdır.
- **INCOMPATIBLE** doğrulanmış haklar ve olgular altında istenen hedef mümkün değildir.
- **UNKNOWN** lisans, kapsam, istisna, kullanım olgusu veya dayanak eksik ya da çelişkilidir. Eksik bağlam ve gerekli kanıt kaydedilir.

**ALLOW** kurumun kabul koşullarına ve kanıta dayanır. **DENY** uygulanabilir politika kuralına dayanır. **REVIEW** eksik kanıt, koşul kontrolü veya politika değerlendirmesi gereken vakayı açık tutar. Politika kararı teknik sonucu değiştirmez. Kaynak verme şartının tespitiyle doğru kaynak sürümünün alıcıya sağlanması ayrı kayıtlardır. Kanıt yoksa yerine getirme “doğrulanmadı”, teslim kanıtı şartla çelişiyorsa “karşılanmadı” olarak ele alınır.

### Örnek kural kayıtları

#### CMP-001

| Alan | Değer |
|---|---|
| Girdi | İlgili bileşen sürümü, ham lisans kanıtı, hedef planı ve aşağıdaki olgular. |
| Kaynak lisans | MIT |
| Hedef lisans veya kullanım | GPL-3.0-only |
| Kullanım bağlamı | MIT kodunun GPLv3 kapsamındaki birleşik çalışmaya alınması ve çalışmanın dağıtımı. |
| Ön koşul | İlgili kodun MIT bildirimi ve birleşik çalışma kapsamı doğrulanmış. |
| İstisna veya ayrı inceleme | Ek izin veya farklı MIT varyantı varsa tekrar incele. |
| Teknik çıktı | CONDITIONAL |
| Gerekçe | MIT telif ve izin bildirimini koru. Birleşik çalışmanın uygun GPLv3 dağıtım yolu, kaynak biçiminde §5 ve ikili biçimde §6 ile değerlendirilir. |
| Kaynak maddesi | SRC-026 izin paragrafı, SRC-037 §§4–7 |
| Gelecekteki test | Bildirimli kaynak örneğinde yol açık. İkili örneğinde kaynak sağlama yükümlülüğü eklenir. Bildirim kanıtı eksikse yerine getirme doğrulanmaz. |

#### CMP-002

| Alan | Değer |
|---|---|
| Girdi | İlgili bileşen sürümü, ham lisans kanıtı, hedef planı ve aşağıdaki olgular. |
| Kaynak lisans | MIT |
| Hedef lisans veya kullanım | Apache-2.0 |
| Kullanım bağlamı | MIT kodunun Apache lisanslı türeve alınması ve dağıtımı. |
| Ön koşul | Apache-2.0’ın uygulanacağı yeni katkılar üzerinde dağıtıcı yetkili ve gelen MIT metni belirli. |
| İstisna veya ayrı inceleme | ASF proje kabul politikası veya ek katkı şartları ayrı değerlendirilir. |
| Teknik çıktı | CONDITIONAL |
| Gerekçe | MIT alt lisanslamaya imkân verir. MIT bildirimi kalır. Apache kapsamındaki katkı veya türev için ilgili §4 şartları uygulanır. Üçüncü taraf adına kapsam dışı patent izni varsayılmaz. |
| Kaynak maddesi | SRC-026 izin paragrafı, SRC-027 §§2–4 |
| Gelecekteki test | MIT bildiriminin tutulduğu paket ve kaldırıldığı paket farklı yerine getirme sonuçları üretir. |

#### CMP-003

| Alan | Değer |
|---|---|
| Girdi | İlgili bileşen sürümü, ham lisans kanıtı, hedef planı ve aşağıdaki olgular. |
| Kaynak lisans | Apache-2.0 |
| Hedef lisans veya kullanım | GPL-3.0-only |
| Kullanım bağlamı | Apache kodunun GPLv3 kapsamındaki birleşik çalışmaya alınması ve dağıtımı. |
| Ön koşul | Apache metni ve GPLv3 kapsamı doğrulanmış. |
| İstisna veya ayrı inceleme | Ters yön için bu kural çalışmaz. ASF proje kabul politikası ayrıdır. |
| Teknik çıktı | CONDITIONAL |
| Gerekçe | ASF bu yönde bir dağıtım yolu tanımlar. Apache §4’ün ilgili bildirimleri ve koşullu NOTICE atıfları korunur. GPLv3 kapsamındaki çalışma için ilgili kaynak ve dağıtım koşulları uygulanır. |
| Kaynak maddesi | SRC-038, SRC-027 §§3–4, SRC-037 §§5–7, 11 |
| Gelecekteki test | Apache dağıtımında NOTICE varsa ve türev dağıtılıyorsa atıf kontrolü açılır. NOTICE yoksa bu koşul tetiklenmez. |

#### CMP-004

| Alan | Değer |
|---|---|
| Girdi | İlgili bileşen sürümü, ham lisans kanıtı, hedef planı ve aşağıdaki olgular. |
| Kaynak lisans | Apache-2.0 |
| Hedef lisans veya kullanım | GPL-2.0-only |
| Kullanım bağlamı | Tek bir GPLv2-only kapsamındaki birleşik çalışmanın dağıtımı. |
| Ön koşul | GPLv2-only kesin ve tüm birleşik kapsam için yalnız bu yol talep ediliyor. |
| İstisna veya ayrı inceleme | Bağımsız kopyaları aynı ortamda dağıtma veya geçerli ayrı izin, farklı vaka olarak incelenir. |
| Teknik çıktı | INCOMPATIBLE |
| Gerekçe | ASF açıklaması patent sona ermesi ve tazmin şartları gibi GPLv2’de bulunmayan kısıtları belirtir. GPLv2 ek kısıtları yasaklar ve eşzamanlı uyum sağlanamıyorsa dağıtım yolu açmaz. |
| Kaynak maddesi | SRC-038, SRC-027 §§3, 9, SRC-036 §§2(b), 6–7 |
| Gelecekteki test | Birleşik ve ayrı agregat örnekleri aynı kararı almamalı. |

#### CMP-005

| Alan | Değer |
|---|---|
| Girdi | İlgili bileşen sürümü, ham lisans kanıtı, hedef planı ve aşağıdaki olgular. |
| Kaynak lisans | GPL-2.0-only |
| Hedef lisans veya kullanım | GPL-3.0-only |
| Kullanım bağlamı | GPLv2-only kapsamındaki üçüncü taraf kodunu içeren tek çalışmanın yalnız GPLv3 ile dağıtımı. |
| Ön koşul | Ham bildirim yalnız v2 ve dağıtıcıda yeniden lisans yetkisi yok. |
| İstisna veya ayrı inceleme | Hak sahibinin ayrı izni ya da doğrulanmış alternatif lisans, yeni değerlendirme açar. |
| Teknik çıktı | INCOMPATIBLE |
| Gerekçe | GPLv2 §9 sürüm seçeneği yalnız v2 bildirimini genişletmez. GPLv2 §2(b) kapsamındaki dağıtım şartı korunur. |
| Kaynak maddesi | SRC-036 §§2(b), 9–10, SRC-037 §§5(c), 14 |
| Gelecekteki test | Only bildirimi reddedilir. Aynı dosyada doğrulanmış or-later bildirimi varsa CMP-006 incelenir. |

#### CMP-006

| Alan | Değer |
|---|---|
| Girdi | İlgili bileşen sürümü, ham lisans kanıtı, hedef planı ve aşağıdaki olgular. |
| Kaynak lisans | GPL-2.0-or-later |
| Hedef lisans veya kullanım | GPL-3.0-only |
| Kullanım bağlamı | Or-later bildirimli kod için v3 seçilerek birleşik çalışmanın dağıtımı. |
| Ön koşul | Hak sahibinin bildirimi or-later seçeneğini tanıyor ve dahil edilen tüm ilgili parçaların v3 yolu doğrulanmış. |
| İstisna veya ayrı inceleme | Çelişkili dosya bildirimleri veya istisna varsa kapsamını incele. |
| Teknik çıktı | CONDITIONAL |
| Gerekçe | GPLv2 §9 sonraki FSF sürümünü seçmeye izin verir. Bu dağıtımın seçimi kaydedilir, bileşenin özgün or-later ifadesi korunur. |
| Kaynak maddesi | SRC-036 §9, SRC-037 §§5–6, 14 |
| Gelecekteki test | Seçim kaydı ve ham bildirim birlikte kalır. Yalnız manifestte GPL yazıyorsa UNKNOWN. |

#### CMP-007

| Alan | Değer |
|---|---|
| Girdi | İlgili bileşen sürümü, ham lisans kanıtı, hedef planı ve aşağıdaki olgular. |
| Kaynak lisans | GPL-3.0-only |
| Hedef lisans veya kullanım | Yalnız MIT |
| Kullanım bağlamı | GPLv3 kapsamındaki kodu içeren çalışmanın üçüncü tarafa yalnız MIT şartlarıyla dağıtımı. |
| Ön koşul | Dağıtıcı üçüncü taraf GPL haklarına dayanıyor ve çalışmanın GPL kapsamı belirli. |
| İstisna veya ayrı inceleme | Geçerli çift lisans veya tüm ilgili hak sahiplerinin ayrı izni yeni bir yol açabilir. |
| Teknik çıktı | INCOMPATIBLE |
| Gerekçe | GPLv3 §5(c) kapsanan çalışmanın bütününe GPLv3 uygulanmasını ister. Yalnız MIT bu şartı karşılamaz. |
| Kaynak maddesi | SRC-037 §§4–6, 10, SRC-026 izin paragrafı |
| Gelecekteki test | MIT lisanslı özgün parçaların varlığı, birleşik eserin yalnız MIT altında verilmesini mümkün kılmaz. |

#### CMP-008

| Alan | Değer |
|---|---|
| Girdi | İlgili bileşen sürümü, ham lisans kanıtı, hedef planı ve aşağıdaki olgular. |
| Kaynak lisans | LGPL-2.1-only veya LGPL-3.0-only |
| Hedef lisans veya kullanım | Kapalı kaynak uygulama |
| Kullanım bağlamı | Kütüphane ile birleşik uygulamanın statik veya dinamik bağlantıyla dağıtımı. |
| Ön koşul | Kütüphane sürümü, değişiklikleri, paket içeriği ve dağıtım biçimi belirli. |
| İstisna veya ayrı inceleme | Uygun paylaşımlı kütüphane mekanizması veya ilgili sürümdeki alternatif yol kontrol edilir. |
| Teknik çıktı | CONDITIONAL |
| Gerekçe | Kütüphane bildirimleri ve ilgili lisanslar korunur. LGPL 2.1 §6 veya LGPL 3.0 §4’ün değiştirme/hata ayıklama ve yeniden bağlama seçenekleri incelenir. v3’te gerekli olduğunda kurulum bilgisi de değerlendirilir. |
| Kaynak maddesi | SRC-032 §§4–6, SRC-021 §§3–4, SRC-037 §6 |
| Gelecekteki test | Statik yeniden bağlama malzemesi olan örnek ile değiştirilebilir kütüphaneyi kabul etmeyen dinamik örnek ayrılır. |

#### CMP-009

| Alan | Değer |
|---|---|
| Girdi | İlgili bileşen sürümü, ham lisans kanıtı, hedef planı ve aşağıdaki olgular. |
| Kaynak lisans | MPL-2.0 |
| Hedef lisans veya kullanım | Kapalı kaynak uygulama |
| Kullanım bağlamı | MPL kapsamındaki dosyaların bağımsız kapalı dosyalarla bir Larger Work içinde kaynak veya ikili dağıtımı. |
| Ön koşul | Dosya sınırları açık ve kapalı olarak teslim edilecek ayrı dosyalara MPL kodu kopyalanmamış. |
| İstisna veya ayrı inceleme | MPL kodu eklenmiş yeni dosya §1.10 kapsamında yeniden değerlendirilir. |
| Teknik çıktı | CONDITIONAL |
| Gerekçe | Kapsanan kaynak MPL altında kalır. İkili dağıtım alıcılarına kapsanan kaynağı edinme yolu gösterilir. Ayrı dosyalar için kendi şartları korunabilir. |
| Kaynak maddesi | SRC-033 §§1.4, 1.8, 1.10, 3.1–3.4, SRC-034 |
| Gelecekteki test | Ayrı kapalı dosya ile içine kapsanan kod kopyalanmış dosya aynı kapsamı almamalı. |

#### CMP-010

| Alan | Değer |
|---|---|
| Girdi | İlgili bileşen sürümü, ham lisans kanıtı, hedef planı ve aşağıdaki olgular. |
| Kaynak lisans | MPL-2.0 |
| Hedef lisans veya kullanım | GPL-3.0-only |
| Kullanım bağlamı | GPLv3 bileşeni ve MPL kapsamındaki dosyaları içeren Larger Work için ikincil lisans yoluyla dağıtım. |
| Ön koşul | Birleşim gerçekten §3.3 kapsamına giriyor. §1.5 uyumsuzluğu bulunmadığına ilişkin yeterli kanıt var. |
| İstisna veya ayrı inceleme | Ek B bildirimi veya daha önce yalnız MPL 1.1 ya da önceki sürümle sunulmuş olma durumu bu yolu kapatır (§1.5). Alıcının MPL veya ilgili ikincil lisansla yeniden dağıtım seçeneği korunur. |
| Teknik çıktı | CONDITIONAL |
| Gerekçe | §3.3, koşullar sağlandığında MPL kapsamındaki yazılımı GPLv3 altında ek olarak dağıtma yolu açar. Bu yol MPL haklarını kaldırmaz ve tek başına MPL kodu için genel GPL yeniden lisanslama izni vermez. |
| Kaynak maddesi | SRC-033 §§1.5, 1.8, 1.12, 3.3, 10.4 ve Ek B, SRC-039 |
| Gelecekteki test | Ek B doğrulanırsa bu yol INCOMPATIBLE. Geçmiş bilinmiyorsa UNKNOWN. Koşullar sağlanırsa iki seçenek korunur. |

#### CMP-011

| Alan | Değer |
|---|---|
| Girdi | İlgili bileşen sürümü, ham lisans kanıtı, hedef planı ve aşağıdaki olgular. |
| Kaynak lisans | AGPL-3.0-only |
| Hedef lisans veya kullanım | Aynı AGPL kapsamında SaaS |
| Kullanım bağlamı | Değiştirilmiş ve uzaktan etkileşimi destekleyen programla kullanıcıların ağ üzerinden etkileşimi. |
| Ön koşul | Program değişikliği ve fiilî uzak etkileşim doğrulanmış. |
| İstisna veya ayrı inceleme | Değişiklik veya ağ etkileşimi bilinmiyorsa UNKNOWN. Kopya da aktarılıyorsa §§4–6 ayrı değerlendirilir. |
| Teknik çıktı | CONDITIONAL |
| Gerekçe | §13 uyarınca uzaktan etkileşen tüm kullanıcılara, o sürümün karşılık gelen kaynağını ağ sunucusundan ücretsiz edinme imkânı belirgin biçimde sunulur. |
| Kaynak maddesi | SRC-020 §§0–2, 4–6, 13 |
| Gelecekteki test | Değiştirilmiş ve değiştirilmemiş örneklerde §13 tetikleyicisi ayrılır. Hatalı kaynak sürümü yerine getirme kontrolünü geçmez. |

#### CMP-012

| Alan | Değer |
|---|---|
| Girdi | İlgili bileşen sürümü, ham lisans kanıtı, hedef planı ve aşağıdaki olgular. |
| Kaynak lisans | MIT |
| Hedef lisans veya kullanım | GPL-3.0-only |
| Kullanım bağlamı | Diğerinin kodu kapsamına girmeyen iki bağımsız kaynak paketi aynı ortamda ayrı kopyalar olarak dağıtılıyor. |
| Ön koşul | Paket sınırı, ayrı bildirimler, kaynak kopyaları ve dağıtım senaryosu doğrulanmış. Hedef GPLv3 yalnız GPL paketine uygulanıyor. |
| İstisna veya ayrı inceleme | Paketler tek bir kapsanan eser oluşturuyorsa birleşik çalışma kuralı gerekir. |
| Teknik çıktı | COMPATIBLE |
| Gerekçe | Aynı ortamda toplanmaları GPL’yi MIT paketine genişletmez. Her bağımsız paketin bildirim ve diğer dağıtım yükümlülükleri ayrıca izlenir. |
| Kaynak maddesi | SRC-026 izin paragrafı, SRC-037 §§4–5 |
| Gelecekteki test | Ayrı paketler doğrulanırsa COMPATIBLE. Bağımsızlık bilinmiyorsa UNKNOWN. |

#### CMP-013

| Alan | Değer |
|---|---|
| Girdi | İlgili bileşen sürümü, ham lisans kanıtı, hedef planı ve aşağıdaki olgular. |
| Kaynak lisans | Bildirimi yalnız GPL olan bileşen |
| Hedef lisans veya kullanım | GPL-3.0-only |
| Kullanım bağlamı | Birleşik çalışmanın dağıtımı planlanıyor. Tek girdi manifest etiketi. |
| Ön koşul | Sürüm, istisna ve lisans metni doğrulanamıyor. |
| İstisna veya ayrı inceleme | İlgili sürüme ait kanıt bulunursa önce tespiti yeniden yap. |
| Teknik çıktı | UNKNOWN |
| Gerekçe | Genel manifest etiketinden only, or-later veya istisna türetilemez. Tespit ve bağlam kanıtı sağlanana kadar karar bekler. |
| Kaynak maddesi | SRC-036 §9, SRC-037 §§7, 14, RES-002 |
| Gelecekteki test | Dosya bildirimi yoksa UNKNOWN. Sonradan gelen only ve or-later kanıtları farklı kurala yönlendirir. |

## Çıktılar ve ilgili gereksinimler ve kararlar

Kural kimliği ve gerekçesi teknik raporda, kaynak maddesi bilgi tabanında, politika kararı kurum değerlendirmesinde izlenebilir. Aday-01, Aday-02, Aday-04–Aday-06 ve Aday-08–Aday-11 ile ilişkilidir.

## Doğrulama kriterleri

Kural kayıtları matrise birebir bağlanır. Senaryolar kanıt eksikliği, istisna ve koşul başarısızlığı için farklı çıktıları tarif eder.

## Sınırlılıklar

Örnekler kavramsaldır. Gelecekteki test senaryoları yürütülmemiştir. Kurum politikası, hukuki eser kapsamı ve desteklenecek senaryolar değerlendirmeye açıktır.

## Kaynakça

[RES-004 kaynak ve erişim kayıtları](license-compatibility.md#kaynakça).

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Görev |
|---|---|---|---|
| 0.1 | 2026-12-13 | İlk araştırma çıktısı incelemeye sunuldu. | RES-004 |
