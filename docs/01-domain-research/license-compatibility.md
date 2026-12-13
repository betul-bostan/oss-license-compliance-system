# Lisans Uyumluluğu ve Yükümlülükler

| Alan | Değer |
|---|---|
| Doküman kimliği | RES-004 |
| Başlık | Lisans Uyumluluğu ve Yükümlülükler |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-13 |
| Güncellenme tarihi | 2026-12-13 |

## Amaç

Planlanan kullanım veya dağıtımda lisans şartlarının birlikte karşılanabileceği yolları ve bunları doğrulamak için gereken kanıtları belirlemek.

## Kapsam

RES-003’ün 12 lisansı referans kümesidir. GPL-2.0-or-later ek sürüm seçimi örneğidir. Sonuçlar belgelenen senaryo ve lisans ifadelerine özgüdür.

## Girdiler

[RES-002 sürüm ve istisna analizi](gnu-fsf-linux.md), [RES-003 lisans aileleri ve kaynak envanteri](license-taxonomy.md), lisans metinleri ve kurumsal rehberler.

## Yöntem

İzin ve yükümlülükler lisans maddelerinden, yön ve yorum noktaları ASF ile Mozilla rehberlerinden incelendi. Matris her vakanın varsayımını, kullanım bağlamını ve madde dayanağını belirtiyor.

## Bulgular ve teknik açıklama

Uyumluluk, kaynak bileşenin şartlarıyla hedef çalışmanın dağıtım şartlarının aynı senaryoda birlikte karşılanabilmesidir. Apache-2.0 kodu GPLv3 kapsamındaki birleşik çalışmaya girebilir. GPLv3 kapsamındaki birleşik çalışmanın yalnız Apache-2.0 ile dağıtımı ters yönde aynı sonucu vermez. Birleşik eserin hedef lisansı, her dosyadaki özgün bildirimleri kaldırma yetkisi sağlamaz (SRC-038, SRC-027 §§2–4, SRC-037 §§5–7).

| Senaryo | İncelenecek olgu ve kanıt | Madde |
|---|---|---|
| Kurum içi kullanım | Aynı tüzel kişi içindeki kullanım ile üçüncü kişiye kopya aktarımı ayrılır. Grup şirketi ve yüklenici ilişkisi gözden geçirilir. GPLv3 §2’nin sizin adınıza ve talimatınızla hizmet için iletim izni koşulludur. | SRC-037 §§0, 2, SRC-036 §0 |
| Özel değişiklik | Dışarı kopya aktarılmadığı varsayılır. Ağdan erişim varsa değiştirilmiş AGPL sürümü ayrıca değerlendirilir. | SRC-037 §2, SRC-020 §§2, 13 |
| Kaynak dağıtımı | Alıcıya iletilen dosyalar ve lisans, telif ve değişiklik bildirimleri denetlenir. | SRC-036 §§1–2, SRC-037 §§4–5, SRC-033 §3.1 |
| İkili dağıtım | Paket sürümü, alıcı, karşılık gelen kaynak ve sağlama yolu doğrulanır. GPLv3’ün ilgili User Product senaryosunda kurulum bilgisi incelenir. | SRC-036 §3, SRC-037 §6, SRC-033 §3.2 |
| SaaS | Salt uzak etkileşim GPLv3 kapsamında iletim sayılmaz. İstemciye kopya aktarımı ayrı olaydır. Değiştirilen AGPL sürümüyle uzak etkileşim §13 kaynak teklifini tetikleyebilir. | SRC-037 §0, SRC-020 §§0, 13 |
| Statik bağlantı | Çıktıya dahil edilen nesne kodu ve birleşik çalışma kapsamı incelenir. LGPL yolunda kaynak ve yeniden bağlamaya elverişli malzeme değerlendirilebilir. | SRC-032 §6, SRC-021 §4 |
| Dinamik bağlantı | Bağlantı biçimi tek başına sonucu belirlemez. LGPL paylaşımlı mekanizmasının arayüz uyumlu değiştirilmiş kütüphaneyle çalışması ve ilgili diğer şartlar kontrol edilir. | SRC-032 §6(b), SRC-021 §4(d–e) |
| Kod dahil etme | Kopyalanan kodun dosya, sürüm ve kapsamı incelenir. MPL kodu içeren yeni kaynak dosyası §1.10 kapsamına girebilir. | SRC-033 §§1.4, 1.10, 3.1, SRC-037 §5 |
| Bağımsız dağıtım | Aynı ortamda sunulan bağımsız kopyaların kendi şartları geçerlidir. Pakette yan yana durmaları birleşik eser kapsamını kanıtlamaz. | SRC-036 §2, SRC-037 §5 |

GPLv2 §9’daki sürüm belirtilmemiş program hükmü, yalnızca kısaltılmış bir manifest etiketine dayanarak uygulanamaz. Hak sahibinin doğrulanmış only veya or-later bildirimi, varsa istisna ve belirli dağıtımda seçilen lisans yolu ayrı kayıtlar olarak saklanır (SRC-036 §§9–10, SRC-037 §§7, 14).

## Çıktılar

- [Yönlü uyumluluk matrisi](license-compatibility-matrix.md)
- [Kavramsal kurallar ve gelecekteki test senaryoları](compatibility-rules-concept.md)

## İlgili gereksinimler ve kararlar

| Bulgu | Konu | Açıklama | Projeye etkisi | Dayanak | Mevcut aday |
|---|---|---|---|---|---|
| FND-027 | Yönlü uyumluluk | Apache kodunun GPLv3 kapsanan çalışmasına alınabilmesi ters yönde izin vermez. | Kaynak, hedef ve kapsam birlikte raporlanır. | SRC-038, SRC-037 §5(c) | Aday-02, Aday-08 |
| FND-028 | Birleşik çalışma ayrımı | Bağımsız paketlerle tek kapsanan eser farklıdır. | Kapsam bilinmeden şartlar diğer bileşenlere taşınmaz. | SRC-036 §2, SRC-037 §5 | Aday-05, Aday-06 |
| FND-029 | Kullanım bağlamı | İç kullanım, kopya iletimi ve uzak etkileşim farklı olaylardır. | Alıcı, biçim, değişiklik ve ağ ayrı kaydedilir. | SRC-037 §§0, 2, 4–6, SRC-020 §13 | Aday-05, Aday-06 |
| FND-030 | Sürüm seçeneği | Doğrulanmış or-later bildirimi sonraki FSF sürümünü seçmeye imkân verir. | Özgün bildirimin yanında seçilen yol kaydedilir. | SRC-036 §9, SRC-037 §14 | Aday-09, Aday-10 |
| FND-031 | Koşullu uyumluluk | LGPL yeniden bağlama ve MPL ikincil lisans yollarının şartları vardır. | İzin yolu ve tetikleyiciler ayrı gösterilir. | SRC-021 §4, SRC-032 §6, SRC-033 §3.3 | Aday-02, Aday-06 |
| FND-032 | Belirsizlik | Eksik sürüm, eser kapsamı veya kullanım kanıtı kararı engelleyebilir. | UNKNOWN eksik alanı ve inceleme gerekçesini taşır. | SRC-036 §9, SRC-033 §3.3 ve proje çıkarımı | Aday-04, Aday-09 |
| FND-033 | Politika ayrımı | Kurum ek kabul koşulları belirleyebilir. | Teknik karar ve politika gerekçesi ayrı saklanır. | SRC-038 ve proje çıkarımı | Aday-08 |
| FND-034 | Kural dayanakları | Koşullar metin ve maddeyle yeniden incelenebilir. | Kararın hangi maddeye ve varsayıma dayandığı kaydedilir. | SRC-027 §4, SRC-033 §3 ve proje çıkarımı | Aday-07, Aday-11 |
| FND-035 | Manifest sınırlılıkları | Manifest etiketi dosya kapsamını, istisnayı veya dağıtım olgusunu tek başına doğrulamaz. | İlgili sürüme ait kanıt ve kullanım verisi istenir. | SRC-036 §9, SRC-037 §§6–7, SRC-033 §3.2 ve proje çıkarımı | Aday-01, Aday-04, Aday-05, Aday-09, Aday-10 |
| FND-036 | Yükümlülüklerin yerine getirilmesi | Kaynak sağlama şartı metinden, doğru kaynağın sunulması teslim kanıtından belirlenir. | Tespit, tetikleyici ve doğrulama ayrı sonuçlara bağlanır. | SRC-037 §6, SRC-020 §13 ve proje çıkarımı | Aday-06, Aday-11 |

Aday-03 ücretli dağıtım ile lisans haklarının ayrı değerlendirilmesini destekler. Bulgular Aday-01–Aday-11’i ayrıntılandırır.

## Doğrulama kriterleri

Örneklerin lisansları, ön koşulları ve madde dayanakları izlenebilir olmalı. Matris ve kural kayıtları aynı durumları kullanmalı. Yükümlülük tespiti ve yerine getirme kanıtı ayrı izlenmeli.

## Sınırlılıklar

Somut hukuki kapsam, doğrulanmamış lisans çiftleri ve kurum politikası ek inceleme gerektirir. Araştırma teknik doküman incelemesidir ve kesin hukuki görüş niteliği taşımaz.

## Kaynakça

Erişim kontrolü 13 Aralık 2026. GNU sayfalarından doğrudan alınamayan dayanaklar için erişilen lisans metinleri ve kurumsal rehberler kullanıldı. Kimlikler RES-003 ve SRC-022 envanterine dayanır.

- SRC-038 [ASF — GPL uyumluluğu](https://www.apache.org/licenses/GPL-compatibility) — erişildi.
- SRC-014 [GNU GPL SSS](https://www.gnu.org/licenses/gpl-faq.html) — doğrudan erişilemedi.
- SRC-040 [GNU lisans listesi](https://www.gnu.org/licenses/license-list.html) — doğrudan erişilemedi.
- SRC-033 [MPL 2.0](https://www.mozilla.org/en-US/MPL/2.0/) — erişildi.
- SRC-034 [Mozilla MPL SSS](https://www.mozilla.org/en-US/MPL/2.0/FAQ/) — erişildi.
- SRC-039 [Mozilla — MPL ve GPL birleştirme rehberi](https://www.mozilla.org/en-US/MPL/2.0/combining-mpl-and-gpl/) — erişildi.
- SRC-021 [LGPLv3](https://opensource.org/license/lgpl-3-0) — erişildi.
- SRC-020 [AGPLv3](https://opensource.org/license/agpl-3-0) — erişildi.
- SRC-026 [MIT](https://opensource.org/license/mit) — erişildi.
- SRC-027 [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0) — erişildi.
- SRC-036 [GPLv2](https://opensource.org/license/gpl-2.0) — erişildi.
- SRC-037 [GPLv3](https://opensource.org/license/gpl-3.0) — erişildi.
- SRC-032 [LGPL 2.1](https://opensource.org/license/lgpl-2-1) — erişildi.

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Görev |
|---|---|---|---|
| 0.1 | 2026-12-13 | İlk araştırma çıktısı incelemeye sunuldu. | RES-004 |
