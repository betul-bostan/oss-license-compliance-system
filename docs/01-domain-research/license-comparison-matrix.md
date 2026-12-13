# Lisans Özellikleri Karşılaştırma Matrisi

| Alan | Değer |
|---|---|
| Doküman kimliği | RES-MTX-003 |
| Başlık | Lisans Özellikleri Karşılaştırma Matrisi |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-13 |
| Güncellenme tarihi | 2026-12-13 |

## Amaç ve kapsam

On iki lisansın izin ve koşullarını eylem, biçim ve kapsam üzerinden karşılaştırmak. Lisans çiftlerinin uyumluluğu RES-004 kapsamında ele alınacaktır.

## Girdiler ve yöntem

[RES-003 kaynakçasındaki](license-taxonomy.md#kaynakça) OSI, SPDX ve lisans metinleri kullanıldı. Satırdaki kaynak ve maddeler ilgili lisans metnine gider. LGPLv3 için tamamlayıcı GPLv3 dayanağı SRC-037’dir.

| Değer | Anlamı |
|---|---|
| İzin verilir | Metin ilgili eyleme izin verir. |
| Koşullu | Sonuç belirtilen şart veya olgu gerçekleşirse uygulanır. |
| Açık hüküm mevcut | Metin incelenen konuda açıkça düzenleme içerir. |
| Açık hüküm bulunmuyor | Metin konuya ilişkin açık düzenleme sağlamaz. İzin veya yasak çıkarılmaz. |
| Uygulanamaz | İlgili özellik veya senaryo bu satırın kapsamı dışındadır. |
| Belirsiz / inceleme gerekli | Karar için lisans kanıtı veya kullanım bağlamı eksiktir. |

## Bulgular ve teknik açıklama

### 1. İzinler

| SPDX kimliği | Ticari kullanım, özel kullanım, değişiklik | Yeniden dağıtım | Alt lisanslama | Metin |
|---|---|---|---|---|
| MIT | İzin verilir | Koşullu | Açıkça izinli | SRC-026, İzin paragrafı |
| Apache-2.0 | İzin verilir | Koşullu | §2 açıkça izinli | SRC-027, §§2–4, 6–9 |
| BSD-2-Clause | İzin verilir | Koşullu | Açık hüküm bulunmuyor | SRC-029, Koşullar 1–2 |
| BSD-3-Clause | İzin verilir | Koşullu | Açık hüküm bulunmuyor | SRC-030, Koşullar 1–3 |
| ISC | İzin verilir | Koşullu | Açık hüküm bulunmuyor | SRC-031, İzin ve ret paragrafları |
| LGPL-2.1-only | İzin verilir | Koşullu | §8 açık alt lisanslama izni vermez. §10 haklar doğrudan geçer. | SRC-032, §§1–2, 4–6, 8, 10–12, 15–16 |
| LGPL-3.0-only | İzin verilir | Koşullu | GPLv3 §2 alt lisanslamaya gerek olmadığını ve izin verilmediğini belirtir. | SRC-021, LGPL §§0–5 ve GPLv3 §§4–6, 8, 10–12, 15–16 |
| MPL-2.0 | İzin verilir | Koşullu | §3.2(b) çalıştırılabilir biçim farklı şartlarla alt lisanslanabilir. Kaynak hakları korunur. | SRC-033, §§1.4–1.5, 1.8, 1.10, 1.12, 2.1–2.3, 3.1–3.5, 5–7, 10.4 |
| EPL-2.0 | İzin verilir | Koşullu | §2(a) katkı ve türevleri için açık izin, §3 şartlarına tabi. | SRC-035, §§1–7 ve Ek A |
| GPL-2.0-only | İzin verilir | Koşullu | §4 açık alt lisanslama izni vermez. §6 haklar doğrudan geçer. | SRC-036, §§0–4, 6–7, 11–12 |
| GPL-3.0-only | İzin verilir | Koşullu | §2 açıkça izin vermez. §10 haklar doğrudan geçer. | SRC-037, §§1–2, 4–8, 10–12, 15–16 |
| AGPL-3.0-only | İzin verilir | Koşullu | §2 açıkça izin vermez. §10 haklar doğrudan geçer. | SRC-020, §§0–2, 4–8, 10–13, 15–16 |

### 2. Yükümlülükler ve kısıtlamalar

Ayrı NOTICE koşulu bu örneklemde Apache-2.0 §4(d) için kaydedildi. MIT, BSD ve ISC metinlerinde ayrı değişiklik bildirimi hükmü bulunmuyor. MPL ve EPL için bildirim koruma hükümleri geçerlidir.

| SPDX kimliği | Bildirim ve dağıtım koşulu | Patent izni ve sona erme | Diğer hükümler |
|---|---|---|---|
| MIT | Telif ve izin bildirimi tüm kopyalarda veya önemli kısımlarda korunur. | Açık patent devri veya patent sona erme hükmü bulunmuyor. | Garanti ve sorumluluk reddi son paragrafta. |
| Apache-2.0 | §4(a–d) lisans kopyası, değiştirilen dosyada belirgin bildirim ve dağıtılan kaynak türevinde ilgili bildirimler. Özgün dağıtımda NOTICE varsa türev dağıtımında ilgili atıflar okunabilir biçimde taşınır. | §3 katkıcının lisanslayabildiği ve katkı tek başına veya başvurulan işle birleşince zorunlu olarak ihlal edilen istemlerle sınırlı patent izni. İş veya katkının ihlal oluşturduğunu ileri süren dava, karşı dava dahil, dosyalandığında o işe ilişkin patent izinleri sona erer. | §6 kökeni olağan biçimde tanımlama ve NOTICE içeriğini çoğaltma dışında lisans verene ait markalara izin vermez. Garanti ve sorumluluk §§7–9. |
| BSD-2-Clause | Kaynakta telif bildirimi, koşullar ve ret metni tutulur. İkilide bunlar dokümantasyonda veya dağıtım malzemesinde yeniden üretilir. | Açık patent izni ve patent sona erme hükmü bulunmuyor. | Ret paragrafı garanti ve sorumluluğu ele alır. |
| BSD-3-Clause | İlk iki şart BSD-2-Clause ile aynı bildirim yapısındadır. Üçüncü şart, önceden yazılı izin olmadan hak sahibi veya katkıcı adının türev ürünü destekliyor gibi göstermek ya da tanıtmak için kullanılmasını kısıtlar. | Açık patent izni ve patent sona erme hükmü bulunmuyor. | Ret paragrafı garanti ve sorumluluğu ele alır. |
| ISC | Telif ve izin bildirimi tüm kopyalarda yer alır. | Açık patent izni ve patent sona erme hükmü bulunmuyor. | Son paragraf garanti ve sorumluluğu ele alır. |
| LGPL-2.1-only | §§1–2 telif, ret, lisans ve değişiklik/tarih bildirimi. §6 birleşik eserde kütüphane kullanım bildirimi, lisans ve varsa çalışma zamanı telif bildirimi. | Açık katkıcı patent izni veya patent davasına özgü sona erme hükmü bulunmuyor. §11 çelişen dış şartlarda dağıtımı ele alır. | Kütüphane/değişiklik kapsamı. Garanti ve sorumluluk §§15–16. |
| LGPL-3.0-only | §4(a–c) kullanım bildirimi, GPL ve LGPL metinleri ve varsa çalışma zamanı telif bildirimi. GPLv3 kaynak ve değişiklik bildirimleri ilgili kapsamda uygulanır. | GPLv3 §11 katkıcı patent izni ve patent hükümleri, §8 ihlale bağlı sona erme ve geri kazanım. | Kütüphane ve birleşik eserin kütüphaneyle ilişkili kapsamı. GPLv3 §§15–16 garantiyi ve sorumluluğu ele alır. |
| MPL-2.0 | §§3.1–3.4 MPL kapsamı ve lisansın edinilme yolu bildirilir. Kaynaktaki ilgili bildirimler korunur. §10.4 durumunda Ek B bildirimi eklenir. | §2.1(b) kapsamlı fakat sınırlı katkıcı patent izni. §5.2, belirtilen patent davasında §2.1 haklarının sona ermesini düzenler ve sayılan istisnaları korur. | Kapsanan dosyalar ve kapsanan kod içeren yeni dosyalar. §2.3 sınırlı bildirim istisnası dışında marka izni vermez. Garanti ve sorumluluk §§6–7. |
| EPL-2.0 | §3 kaynak edinim bildirimi, dağıtılan kaynak kopyasında EPL metni ve mevcut bildirimlerin korunması. §4 ticari ürün dağıtımında belirli üçüncü taraf talepleri için savunma/tazmin, fikrî mülkiyet iddiaları hariç. | §2(b) belirli katkıcı patent istemleri. §7, Programın kendisini patent ihlaliyle suçlayan dava halinde §2(b) haklarını sona erdirir, diğer yazılım veya donanımla birleşim hariç. | Program/Modified Works kapsamı. §3.3 marka bildirimini korur. Garanti ve sorumluluk §§5–6. |
| GPL-2.0-only | §§1–2 telif ve ret bildirimleri, GPL kopyası, değişiklik ve tarih bildirimi ve uygulanabildiğinde etkileşimli duyuru. §6 ek kısıtlama koymayı yasaklar. | Açık katkıcı patent izni veya patent davasına özgü sona erme hükmü bulunmuyor. §7 çelişen dış şartlarda dağıtımı ele alır. | Kapsanan çalışma düzeyi. §4 ihlal hâlinde hakların sona ermesini düzenler. Garanti ve sorumluluk §§11–12. |
| GPL-3.0-only | §§4–5 lisans, telif, garanti ve değişiklik/tarih bildirimleri ve uygulanabilir arayüz bildirimleri. §7 belirli ek şartları düzenler. | §11 katkıcıların esas patent istemleri için açık izin, bazı patent anlaşmaları ve yayılma koşulları. §10 belirli patent davası iddialarını yasaklar. §8 ihlalde sona erme ve geri kazanımı düzenler. | Kapsanan çalışma düzeyi. §7(e) marka hakkı vermemeyi bir ek şart olarak mümkün kılar. Garanti ve sorumluluk §§15–16. |
| AGPL-3.0-only | §§4–5 lisans, telif, garanti ve değişiklik/tarih bildirimleri ve uygulanabilir arayüz bildirimleri. | §11 katkıcıların esas patent istemleri için açık izin. §10 patent davası kısıtı, §8 ihlalde sona erme ve geri kazanım. | Kapsanan çalışma ve §13 ağ tetikleyicisi. §7(e) marka hakkı vermemeyi bir ek şart olarak mümkün kılar. Garanti ve sorumluluk §§15–16. |

### 3. Copyleft kapsamı ve tetikleyiciler

| SPDX kimliği | Aile | Kapsam, kaynak sağlama ve tetikleyici |
|---|---|---|
| MIT | Permissive | Kaynak sağlama veya copyleft uygulanamaz. |
| Apache-2.0 | Permissive | Kaynak sağlama uygulanamaz. §4 özgün işe ilişkin koşulları koruyarak değişiklikler veya türev için farklı şartlara izin verir. |
| BSD-2-Clause | Permissive | Kaynak sağlama veya copyleft uygulanamaz. |
| BSD-3-Clause | Permissive | Kaynak sağlama veya copyleft uygulanamaz. |
| ISC | Permissive | Kaynak sağlama veya copyleft uygulanamaz. |
| LGPL-2.1-only | Weak copyleft | §4 ikili kütüphanede karşılık gelen kaynak. §6 yeniden bağlanabilir uygulama nesnesi/kaynağı ve kütüphane kaynağı, uygun paylaşımlı mekanizma veya belirtilen diğer yollar. Kullanıcının kendi değişikliği ve hata ayıklamak için tersine mühendislik şartı korunur. |
| LGPL-3.0-only | Weak copyleft | §4(d–e) asgari karşılık gelen kaynak ve yeniden birleştirilebilir uygulama kodu veya uygun paylaşımlı mekanizma. GPLv3 §6 gerektiriyorsa gerekli kurulum bilgisi ayrıca verilir. |
| MPL-2.0 | Weak copyleft | §3.2 ikili dağıtımda kapsanan kaynak ve edinme yolu. §3.3 ayrı dosyalı büyük eser farklı şartlarda dağıtılabilir. Uygun ikincil lisanslı eserle birleşim ve §1.5 uyumsuzluk durumunun yokluğu halinde kapsanan kod ayrıca ikincil lisansla sunulabilir. |
| EPL-2.0 | Weak copyleft | §3.1 Program dağıtımında kaynak erişimi. Program ve Modified Works incelenir. Sırf bağlamak veya alt sınıf oluşturmak için kullanılan ve §1 tanımına giren arayüz öğeleri kapsam dışı olabilir. §3.2(a) ayrı dosyalardaki ikincil lisanslı malzemeyle birleşim ve ilk katkıcının Ek A bildirimi şartlarında ikincil lisans yolu açılır. |
| GPL-2.0-only | Strong copyleft | §§2–3 kapsanan birleşik eser dağıtımında GPL şartları. İkili için karşılık gelen kaynak, uygun yazılı teklif veya sınırlı gayriticari teklif aktarımı. Salt yan yana derleme kapsamı genişletmez. |
| GPL-3.0-only | Strong copyleft | §§5–6 kapsanan eserin iletimi. İkilide karşılık gelen kaynak için fiziksel ortam, uygun teklif, eşdeğer erişim veya belirtilen diğer yollar. §6, tanımlanan User Product olayında ve koşullarında kurulum bilgisi ister. Ağda salt etkileşim §0 uyarınca iletim değildir. |
| AGPL-3.0-only | Network copyleft | §§5–6 dağıtım koşullarına ek olarak §13, değiştirilmiş sürüm uzaktan etkileşimi destekliyorsa onunla ağ üzerinden etkileşen tüm kullanıcılara o sürümün karşılık gelen kaynağını ağ sunucusundan ücretsiz edinme imkânının belirgin biçimde sunulmasını ister. |

## Çıktılar ve ilgili gereksinimler ve kararlar

Matris Aday-02, Aday-05, Aday-06 ve Aday-11 için karşılaştırmalı dayanak sağlar. Örneğin LGPL değerlendirmesinde kütüphanenin nasıl dağıtıldığı bilinmiyorsa vaka belirsizdir.

## Doğrulama kriterleri

Üç tablonun her birinde aynı 12 kimlik bulunur. Maddeler ve kavramsal kayıtlar ana belgeyle eşleşir.

## Sınırlılıklar

Kapalı kaynak dağıtımı, patent durumu veya belirli bir birleşimin lisans uyumluluğu için somut senaryo ve bileşen kanıtı gerekir.

## Kaynakça

[RES-003 kaynakça ve erişim kayıtları](license-taxonomy.md#kaynakça).

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Görev |
|---|---|---|---|
| 0.1 | 2026-12-13 | İlk araştırma çıktısı incelemeye sunuldu. | RES-003 |
