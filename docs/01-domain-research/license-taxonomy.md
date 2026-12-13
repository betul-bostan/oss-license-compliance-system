# Açık Kaynak Lisans Aileleri ve Sınıflandırılması

| Alan | Değer |
|---|---|
| Doküman kimliği | RES-003 |
| Başlık | Açık Kaynak Lisans Aileleri ve Sınıflandırılması |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-13 |
| Güncellenme tarihi | 2026-12-13 |

## Amaç

Lisansların izinlerini, yükümlülüklerini, kısıtlamalarını, patent hükümlerini ve tetikleyicilerini ileride kullanılabilecek bir bilgi tabanı için karşılaştırmak.

## Kapsam

On iki lisans bir araştırma örneklemidir. MVP desteği gereksinim çalışmasında kararlaştırılacaktır.

## Girdiler

[RES-001](open-source-fundamentals.md), [RES-002](gnu-fsf-linux.md), resmî lisans metinleri, SPDX verisi ve OSI onay listesi.

## Yöntem

Kimlik ve onay alanları SPDX JSON verisi ve OSI listesiyle karşılaştırıldı. İzin ve yükümlülükler doğrudan lisans metinlerinden çıkarıldı. Apache ve Mozilla rehberleri uygulama bağlamı sağlar. Matris her lisansın madde dayanağını ve tetikleyicisini korur.

## Araştırma soruları

Aileler copyleft kapsamı ve tetikleyiciye göre nasıl ayrılır? Aynı ailedeki bildirim, patent ve dağıtım şartları nasıl değişir? Ticari kullanım ile kapalı kaynak dağıtımı nasıl ayrılır? Lisans özelliği, senaryo ve politika nasıl temsil edilir?

## Bulgular ve teknik açıklama

| Aile | Önerilen analitik tanım | Örnekler |
|---|---|---|
| Permissive | Dağıtımın bildirim gibi koşulları vardır. Türev için aynı lisans ve kaynak sunma koşulu bu örneklerde uygulanmaz. | MIT, Apache-2.0, BSD-2-Clause, BSD-3-Clause, ISC |
| Weak copyleft | Copyleft, değiştirilen kütüphane, kapsanan dosya veya lisansın tanımladığı Program gibi bir kapsama bağlıdır. Ayrı parçalar için farklı şartlar mümkün olabilir. | LGPL-2.1-only, LGPL-3.0-only, MPL-2.0, EPL-2.0 |
| Strong copyleft | Dağıtım veya iletimde lisansın tanımladığı kapsanan çalışma düzeyinde koşullar değerlendirilir. | GPL-2.0-only, GPL-3.0-only |
| Network copyleft | Güçlü copyleft ile örtüşür. AGPL §13, değiştirilmiş sürümle uzak ağ etkileşimini ayrıca ele alır. | AGPL-3.0-only |

Aileler projenin karşılaştırma etiketleridir. SPDX kimlikleri ve OSI onayı ayrı kaynaklardan gelir. Ticari kullanım, örneğin şirket içinde bir aracı çalıştırmayı kapsar. Kapalı kaynak dağıtımında alıcıya kopya verilir ve kapsanan eserin şartları ayrıca değerlendirilir. Aynı lisans, farklı kullanım ve dağıtım senaryolarında farklı politika kararı doğurabilir.

`only` ile `or-later` farklı sürüm seçeneklerini kaydeder. `WITH` ifadesi bir istisnayı lisansa bağlar. Örneğin `GPL-2.0-only WITH Linux-syscall-note` ayrı bir bileşen kanıtı gerektirir. Kimlik normalizasyonu ham metni ve kapsamı korur. [RES-002](gnu-fsf-linux.md)

### Lisanslara göre inceleme

#### MIT

The MIT License. Sürüm numarası uygulanamaz, aile Permissive, OSI onayı mevcut (SRC-025, SRC-022). Dayanak SRC-026, İzin paragrafı.

- **İzinler.** Ticari ve özel kullanım ile değişiklik izinlidir. Yeniden dağıtım aşağıdaki koşullara tabidir. Alt lisanslama açıkça izinli.
- **Bildirimler.** Telif ve izin bildirimi tüm kopyalarda veya önemli kısımlarda korunur. Apache tipi NOTICE hükmü bulunmuyor.
- **Kaynak, kapsam ve tetikleyici.** Kaynak sağlama veya copyleft uygulanamaz.
- **Patent.** Açık patent devri veya patent sona erme hükmü bulunmuyor.
- **Marka, garanti ve sorumluluk.** Garanti ve sorumluluk reddi son paragrafta. Açık marka lisansı hükmü bulunmuyor.
- **Projeye etkisi.** İzin bildirimini lisans kanıtıyla sakla.

#### Apache-2.0

Apache License. Sürüm 2.0, aile Permissive, OSI onayı mevcut (SRC-025, SRC-022). Dayanak SRC-027, §§2–4, 6–9.

- **İzinler.** Ticari ve özel kullanım ile değişiklik izinlidir. Yeniden dağıtım aşağıdaki koşullara tabidir. Alt lisanslama §2 açıkça izinli.
- **Bildirimler.** §4(a–d) lisans kopyası, değiştirilen dosyada belirgin bildirim ve dağıtılan kaynak türevinde ilgili bildirimler. Özgün dağıtımda NOTICE varsa türev dağıtımında ilgili atıflar okunabilir biçimde taşınır.
- **Kaynak, kapsam ve tetikleyici.** Kaynak sağlama uygulanamaz. §4 özgün işe ilişkin koşulları koruyarak değişiklikler veya türev için farklı şartlara izin verir.
- **Patent.** §3 katkıcının lisanslayabildiği ve katkı tek başına veya başvurulan işle birleşince zorunlu olarak ihlal edilen istemlerle sınırlı patent izni. İş veya katkının ihlal oluşturduğunu ileri süren dava, karşı dava dahil, dosyalandığında o işe ilişkin patent izinleri sona erer.
- **Marka, garanti ve sorumluluk.** §6 kökeni olağan biçimde tanımlama ve NOTICE içeriğini çoğaltma dışında lisans verene ait markalara izin vermez. Garanti ve sorumluluk §§7–9.
- **Projeye etkisi.** NOTICE varlığını, dosya değişikliğini ve patent olayını farklı alanlarda taşı.

#### BSD-2-Clause

BSD 2-Clause “Simplified” License. Sürüm numarası uygulanamaz, aile Permissive, OSI onayı mevcut (SRC-025, SRC-022). Dayanak SRC-029, Koşullar 1–2.

- **İzinler.** Ticari ve özel kullanım ile değişiklik izinlidir. Yeniden dağıtım aşağıdaki koşullara tabidir. Alt lisanslama açık hüküm bulunmuyor.
- **Bildirimler.** Kaynakta telif bildirimi, koşullar ve ret metni tutulur. İkilide bunlar dokümantasyonda veya dağıtım malzemesinde yeniden üretilir. Apache tipi NOTICE hükmü bulunmuyor.
- **Kaynak, kapsam ve tetikleyici.** Kaynak sağlama veya copyleft uygulanamaz.
- **Patent.** Açık patent izni ve patent sona erme hükmü bulunmuyor.
- **Marka, garanti ve sorumluluk.** Ret paragrafı garanti ve sorumluluğu ele alır. Açık marka lisansı hükmü bulunmuyor.
- **Projeye etkisi.** Kaynak ile ikili bildirim konumunu ayır.

#### BSD-3-Clause

BSD 3-Clause “New” or “Revised” License. Sürüm numarası uygulanamaz, aile Permissive, OSI onayı mevcut (SRC-025, SRC-022). Dayanak SRC-030, Koşullar 1–3.

- **İzinler.** Ticari ve özel kullanım ile değişiklik izinlidir. Yeniden dağıtım aşağıdaki koşullara tabidir. Alt lisanslama açık hüküm bulunmuyor.
- **Bildirimler.** İlk iki şart BSD-2-Clause ile aynı bildirim yapısındadır. Üçüncü şart, önceden yazılı izin olmadan hak sahibi veya katkıcı adının türev ürünü destekliyor gibi göstermek ya da tanıtmak için kullanılmasını kısıtlar. Apache tipi NOTICE hükmü bulunmuyor.
- **Kaynak, kapsam ve tetikleyici.** Kaynak sağlama veya copyleft uygulanamaz.
- **Patent.** Açık patent izni ve patent sona erme hükmü bulunmuyor.
- **Marka, garanti ve sorumluluk.** Ret paragrafı garanti ve sorumluluğu ele alır.
- **Projeye etkisi.** Ad kullanımı kısıtını ayrı kaydet.

#### ISC

ISC License. Sürüm numarası uygulanamaz, aile Permissive, OSI onayı mevcut (SRC-025, SRC-022). Dayanak SRC-031, İzin ve ret paragrafları.

- **İzinler.** Ticari ve özel kullanım ile değişiklik izinlidir. Yeniden dağıtım aşağıdaki koşullara tabidir. Alt lisanslama açık hüküm bulunmuyor.
- **Bildirimler.** Telif ve izin bildirimi tüm kopyalarda yer alır. Apache tipi NOTICE hükmü bulunmuyor.
- **Kaynak, kapsam ve tetikleyici.** Kaynak sağlama veya copyleft uygulanamaz.
- **Patent.** Açık patent izni ve patent sona erme hükmü bulunmuyor.
- **Marka, garanti ve sorumluluk.** Son paragraf garanti ve sorumluluğu ele alır. Açık marka lisansı hükmü bulunmuyor.
- **Projeye etkisi.** Dağıtımda izin bildiriminin korunduğunu göster.

#### LGPL-2.1-only

GNU Lesser General Public License v2.1 only. Sürüm 2.1, aile Weak copyleft, OSI onayı mevcut (SRC-025, SRC-022). Dayanak SRC-032, §§1–2, 4–6, 8, 10–12, 15–16.

- **İzinler.** Ticari ve özel kullanım ile değişiklik izinlidir. Yeniden dağıtım aşağıdaki koşullara tabidir. Alt lisanslama §8 açık alt lisanslama izni vermez. §10 haklar doğrudan geçer.
- **Bildirimler.** §§1–2 telif, ret, lisans ve değişiklik/tarih bildirimi. §6 birleşik eserde kütüphane kullanım bildirimi, lisans ve varsa çalışma zamanı telif bildirimi. Apache tipi NOTICE hükmü bulunmuyor.
- **Kaynak, kapsam ve tetikleyici.** §4 ikili kütüphanede karşılık gelen kaynak. §6 yeniden bağlanabilir uygulama nesnesi/kaynağı ve kütüphane kaynağı, uygun paylaşımlı mekanizma veya belirtilen diğer yollar. Kullanıcının kendi değişikliği ve hata ayıklamak için tersine mühendislik şartı korunur.
- **Patent.** Açık katkıcı patent izni veya patent davasına özgü sona erme hükmü bulunmuyor. §11 çelişen dış şartlarda dağıtımı ele alır.
- **Marka, garanti ve sorumluluk.** Kütüphane/değişiklik kapsamı. Garanti ve sorumluluk §§15–16. Açık marka lisansı hükmü bulunmuyor.
- **Projeye etkisi.** Yeniden bağlama yöntemini ve kütüphane kaynağını belgele.

#### LGPL-3.0-only

GNU Lesser General Public License v3.0 only. Sürüm 3.0, aile Weak copyleft, OSI onayı mevcut (SRC-025, SRC-022). Dayanak SRC-021, LGPL §§0–5 ve GPLv3 §§4–6, 8, 10–12, 15–16.

- **İzinler.** Ticari ve özel kullanım ile değişiklik izinlidir. Yeniden dağıtım aşağıdaki koşullara tabidir. Alt lisanslama gPLv3 §2 alt lisanslamaya gerek olmadığını ve izin verilmediğini belirtir.
- **Bildirimler.** §4(a–c) kullanım bildirimi, GPL ve LGPL metinleri ve varsa çalışma zamanı telif bildirimi. GPLv3 kaynak ve değişiklik bildirimleri ilgili kapsamda uygulanır. Apache tipi NOTICE hükmü bulunmuyor.
- **Kaynak, kapsam ve tetikleyici.** §4(d–e) asgari karşılık gelen kaynak ve yeniden birleştirilebilir uygulama kodu veya uygun paylaşımlı mekanizma. GPLv3 §6 gerektiriyorsa gerekli kurulum bilgisi ayrıca verilir.
- **Patent.** GPLv3 §11 katkıcı patent izni ve patent hükümleri, §8 ihlale bağlı sona erme ve geri kazanım.
- **Marka, garanti ve sorumluluk.** Kütüphane ve birleşik eserin kütüphaneyle ilişkili kapsamı. GPLv3 §§15–16 garantiyi ve sorumluluğu ele alır. Açık marka lisansı hükmü bulunmuyor.
- **Projeye etkisi.** GPLv3 dayanağını ve koşullu kurulum bilgisini sakla.

#### MPL-2.0

Mozilla Public License. Sürüm 2.0, aile Weak copyleft, OSI onayı mevcut (SRC-025, SRC-022). Dayanak SRC-033, §§1.4–1.5, 1.8, 1.10, 1.12, 2.1–2.3, 3.1–3.5, 5–7, 10.4.

- **İzinler.** Ticari ve özel kullanım ile değişiklik izinlidir. Yeniden dağıtım aşağıdaki koşullara tabidir. Alt lisanslama §3.2(b) çalıştırılabilir biçim farklı şartlarla alt lisanslanabilir. Kaynak hakları korunur.
- **Bildirimler.** §§3.1–3.4 MPL kapsamı ve lisansın edinilme yolu bildirilir. Kaynaktaki ilgili bildirimler korunur. §10.4 durumunda Ek B bildirimi eklenir. Apache tipi NOTICE hükmü bulunmuyor.
- **Kaynak, kapsam ve tetikleyici.** §3.2 ikili dağıtımda kapsanan kaynak ve edinme yolu. §3.3 ayrı dosyalı büyük eser farklı şartlarda dağıtılabilir. Uygun ikincil lisanslı eserle birleşim ve §1.5 uyumsuzluk durumunun yokluğu halinde kapsanan kod ayrıca ikincil lisansla sunulabilir.
- **Patent.** §2.1(b) kapsamlı fakat sınırlı katkıcı patent izni. §5.2, belirtilen patent davasında §2.1 haklarının sona ermesini düzenler ve sayılan istisnaları korur.
- **Marka, garanti ve sorumluluk.** Kapsanan dosyalar ve kapsanan kod içeren yeni dosyalar. §2.3 sınırlı bildirim istisnası dışında marka izni vermez. Garanti ve sorumluluk §§6–7.
- **Projeye etkisi.** Kapsanan dosyaları ve Ek B durumunu kaydet.

#### EPL-2.0

Eclipse Public License. Sürüm 2.0, aile Weak copyleft, OSI onayı mevcut (SRC-025, SRC-022). Dayanak SRC-035, §§1–7 ve Ek A.

- **İzinler.** Ticari ve özel kullanım ile değişiklik izinlidir. Yeniden dağıtım aşağıdaki koşullara tabidir. Alt lisanslama §2(a) katkı ve türevleri için açık izin, §3 şartlarına tabi.
- **Bildirimler.** §3 kaynak edinim bildirimi, dağıtılan kaynak kopyasında EPL metni ve mevcut bildirimlerin korunması. §4 ticari ürün dağıtımında belirli üçüncü taraf talepleri için savunma/tazmin, fikrî mülkiyet iddiaları hariç. Apache tipi NOTICE hükmü bulunmuyor.
- **Kaynak, kapsam ve tetikleyici.** §3.1 Program dağıtımında kaynak erişimi. Program ve Modified Works incelenir. Sırf bağlamak veya alt sınıf oluşturmak için kullanılan ve §1 tanımına giren arayüz öğeleri kapsam dışı olabilir. §3.2(a) ayrı dosyalardaki ikincil lisanslı malzemeyle birleşim ve ilk katkıcının Ek A bildirimi şartlarında ikincil lisans yolu açılır.
- **Patent.** §2(b) belirli katkıcı patent istemleri. §7, Programın kendisini patent ihlaliyle suçlayan dava halinde §2(b) haklarını sona erdirir, diğer yazılım veya donanımla birleşim hariç.
- **Marka, garanti ve sorumluluk.** Program/Modified Works kapsamı. §3.3 marka bildirimini korur. Garanti ve sorumluluk §§5–6.
- **Projeye etkisi.** Program kapsamını ve Ek A kanıtını sakla.

#### GPL-2.0-only

GNU General Public License v2.0 only. Sürüm 2.0, aile Strong copyleft, OSI onayı mevcut (SRC-025, SRC-022). Dayanak SRC-036, §§0–4, 6–7, 11–12.

- **İzinler.** Ticari ve özel kullanım ile değişiklik izinlidir. Yeniden dağıtım aşağıdaki koşullara tabidir. Alt lisanslama §4 açık alt lisanslama izni vermez. §6 haklar doğrudan geçer.
- **Bildirimler.** §§1–2 telif ve ret bildirimleri, GPL kopyası, değişiklik ve tarih bildirimi ve uygulanabildiğinde etkileşimli duyuru. §6 ek kısıtlama koymayı yasaklar. Apache tipi NOTICE hükmü bulunmuyor.
- **Kaynak, kapsam ve tetikleyici.** §§2–3 kapsanan birleşik eser dağıtımında GPL şartları. İkili için karşılık gelen kaynak, uygun yazılı teklif veya sınırlı gayriticari teklif aktarımı. Salt yan yana derleme kapsamı genişletmez.
- **Patent.** Açık katkıcı patent izni veya patent davasına özgü sona erme hükmü bulunmuyor. §7 çelişen dış şartlarda dağıtımı ele alır.
- **Marka, garanti ve sorumluluk.** Kapsanan çalışma düzeyi. §4 ihlal hâlinde hakların sona ermesini düzenler. Garanti ve sorumluluk §§11–12. Açık marka lisansı hükmü bulunmuyor.
- **Projeye etkisi.** İkili kaynak sunma yolunu v2 maddelerine bağla.

#### GPL-3.0-only

GNU General Public License v3.0 only. Sürüm 3.0, aile Strong copyleft, OSI onayı mevcut (SRC-025, SRC-022). Dayanak SRC-037, §§1–2, 4–8, 10–12, 15–16.

- **İzinler.** Ticari ve özel kullanım ile değişiklik izinlidir. Yeniden dağıtım aşağıdaki koşullara tabidir. Alt lisanslama §2 açıkça izin vermez. §10 haklar doğrudan geçer.
- **Bildirimler.** §§4–5 lisans, telif, garanti ve değişiklik/tarih bildirimleri ve uygulanabilir arayüz bildirimleri. §7 belirli ek şartları düzenler. Apache tipi NOTICE hükmü bulunmuyor.
- **Kaynak, kapsam ve tetikleyici.** §§5–6 kapsanan eserin iletimi. İkilide karşılık gelen kaynak için fiziksel ortam, uygun teklif, eşdeğer erişim veya belirtilen diğer yollar. §6, tanımlanan User Product olayında ve koşullarında kurulum bilgisi ister. Ağda salt etkileşim §0 uyarınca iletim değildir.
- **Patent.** §11 katkıcıların esas patent istemleri için açık izin, bazı patent anlaşmaları ve yayılma koşulları. §10 belirli patent davası iddialarını yasaklar. §8 ihlalde sona erme ve geri kazanımı düzenler.
- **Marka, garanti ve sorumluluk.** Kapsanan çalışma düzeyi. §7(e) marka hakkı vermemeyi bir ek şart olarak mümkün kılar. Garanti ve sorumluluk §§15–16.
- **Projeye etkisi.** User Product ve karşılık gelen kaynak koşullarını ayır.

#### AGPL-3.0-only

GNU Affero General Public License v3.0 only. Sürüm 3.0, aile Network copyleft, OSI onayı mevcut (SRC-025, SRC-022). Dayanak SRC-020, §§0–2, 4–8, 10–13, 15–16.

- **İzinler.** Ticari ve özel kullanım ile değişiklik izinlidir. Yeniden dağıtım aşağıdaki koşullara tabidir. Alt lisanslama §2 açıkça izin vermez. §10 haklar doğrudan geçer.
- **Bildirimler.** §§4–5 lisans, telif, garanti ve değişiklik/tarih bildirimleri ve uygulanabilir arayüz bildirimleri. Apache tipi NOTICE hükmü bulunmuyor.
- **Kaynak, kapsam ve tetikleyici.** §§5–6 dağıtım koşullarına ek olarak §13, değiştirilmiş sürüm uzaktan etkileşimi destekliyorsa onunla ağ üzerinden etkileşen tüm kullanıcılara o sürümün karşılık gelen kaynağını ağ sunucusundan ücretsiz edinme imkânının belirgin biçimde sunulmasını ister.
- **Patent.** §11 katkıcıların esas patent istemleri için açık izin. §10 patent davası kısıtı, §8 ihlalde sona erme ve geri kazanım.
- **Marka, garanti ve sorumluluk.** Kapsanan çalışma ve §13 ağ tetikleyicisi. §7(e) marka hakkı vermemeyi bir ek şart olarak mümkün kılar. Garanti ve sorumluluk §§15–16.
- **Projeye etkisi.** Değişiklik ile uzaktan etkileşimi birlikte sorgula.

Lisansın bir alanda sessiz kalması izin veya yasak kararı üretmez. Özellikle açık patent hükmünün yokluğu, ilgili olayda hiçbir patent hakkının bulunmadığı sonucuna dayanak oluşturmaz. Apache uygulama rehberi, lisans metnindeki koşullu NOTICE kuralından ayrı değerlendirilir (SRC-027 §4(d), SRC-028).

**Birleşik eser ve kaynak sağlama örnekleri.** LGPLv2.1 §6 ile LGPLv3 §4, değiştirilen kütüphaneyle çalışabilen uygun paylaşımlı mekanizmaları alternatif olarak tanımlar. Bağlantı türü tek başına yeterli kanıt sağlamaz. Bildirimler, metinler, kullanıcının değiştirme ve hata ayıklama olanakları ve ilgili durumda kurulum bilgisi birlikte değerlendirilir (SRC-032 §6, SRC-021 §4). GPLv2 §3(b) ve GPLv3 §6(b) kaynak teklifinin kapsamını farklı belirler. Örneğin v3, belirli bir fiziksel ürünle sunulan teklifte yedek parça veya müşteri desteğinin üç yıldan uzun sürdüğü durumları da kapsar. GPLv3 §6 ayrıca belirli User Product devirlerinde kurulum bilgisini düzenler (SRC-036 §3, SRC-037 §6).

**İkincil lisans kanıtı.** MPL §1.5 uyarınca Ek B bildiriminin yanı sıra, bir eserin yalnızca MPL 1.1 veya daha eski koşullarla sunulmuş olması da ikincil lisans yolunu kapatabilir. EPL §3.2(a) ise ilk katkıcının Ek A bildirimi ve ayrı dosyalardaki uygun ikincil lisanslı malzemeyle birleşim için kanıt ister. Her iki mekanizma için dosya ve dağıtım olguları gerekir (SRC-033 §§1.5, 3.3, SRC-035 §§1, 3.2 ve Ek A).

## Çıktılar

- [Madde dayanaklı lisans özellikleri matrisi](license-comparison-matrix.md)
- [Kavramsal bilgi tabanı ve beş örnek kayıt](license-knowledge-base-concept.md)

## İlgili gereksinimler ve kararlar

| Bulgu | Dayanak | Açıklama | Projeye etkisi | Aday |
|---|---|---|---|---|
| FND-017 | SRC-025, SRC-036, SRC-033, SRC-020 | Lisanslar proje için analitik ailelere ayrılabilir. | Gezinmeyi ve açıklamayı kolaylaştırır. | Aday-07 |
| FND-018 | SRC-027, SRC-026, SRC-030 | Aynı ailedeki lisansların şartları değişir. | Aile etiketi madde ayrıntılarını temsil edemez. | Aday-02, Aday-06 |
| FND-019 | SRC-019, SRC-025, karşılaştırma matrisi | İncelenen lisanslar ticari kullanıma izin verir. Kopya dağıtımı farklı şartlar doğurabilir. | Senaryo alanları kullanım ile kopya aktarımını ayırır. | Aday-05 |
| FND-020 | SRC-026, SRC-027 §3, SRC-037 §§10–11 | Açık patent izni ve sona erme mekanizmaları farklıdır. | Patent hükmü ve tetikleyicisi ayrı kaydedilir. | Aday-02, Aday-06 |
| FND-021 | SRC-026, SRC-027 §4, SRC-029 koşullar 1–2 | Telif ve lisans bildiriminin içeriği ve konumu değişebilir. | Kaynak ve ikili dağıtım kanıtları ayrılır. | Aday-06 |
| FND-022 | SRC-033 §§1, 3, SRC-032 §6, SRC-037 §5 | Dosya, kütüphane ve kapsanan çalışma farklı kapsamlardır. | Rapor yükümlülüğün hangi parçaya bağlandığını gösterir. | Aday-06, Aday-10 |
| FND-023 | SRC-021 §4, SRC-020 §13, SRC-027 §4(d) | Dağıtım, değişiklik ve uzaktan etkileşim gibi olgular koşulları tetikler. | Senaryo eksikse değerlendirme gerekçesiyle bekletilir. | Aday-04, Aday-05, Aday-06 |
| FND-024 | SRC-025, SRC-020 §13 ve proje çıkarımı | Lisans ailesi tek başına politika riskini belirlemez. | Kurum kararı senaryo ve uygulanabilir hükümlere dayanır. | Aday-08 |
| FND-025 | SRC-022, SRC-027 §4 ve proje çıkarımı | Kimlik ve koşullu lisans özellikleri yapılandırılmış temsil edilebilir. | İzin, yükümlülük ve koşul ilişkilendirilebilir. | Aday-02, Aday-06, Aday-09 |
| FND-026 | SRC-027 §§3–4, SRC-035 §3 ve proje çıkarımı | Özellik iddiası lisans maddesi ve kaynak sürümüyle denetlenebilmelidir. | Genel lisans açıklamasının dayanağı, bileşen bildirim kanıtından ayrı izlenir. | Aday-11 |

Aday-11, her genel lisans özelliğinin kaynak metnine, ilgili hükme ve gözden geçirme durumuna bağlanmasını önerir. Aday-01 bileşenin ilgili sürümünde hangi lisansın bulunduğunu kanıtlar. Aday-03, bir OSS kopyasının ücretli olabileceğini korur. Aday-04 ve Aday-09 belirsiz kanıtı ve ham ifadeyi, Aday-10 istisnayı korur. Bu adaylar gereksinim incelemesine tabidir.

## Doğrulama kriterleri

On iki kimlik ve OSI durumu kaynakla eşleşir. Matris izinleri, kapsamı ve tetikleyiciyi metne bağlar. Beş örnek kayıt ve on benzersiz bulgu diğer belgelerle tutarlıdır.

## Sınırlılıklar

Araştırma seçilmiş 12 kimlikle sınırlıdır. Lisanslar arası uyumluluk RES-004 konusudur. Kurum politikaları, risk modeli ve bilgi tabanının uygulama tasarımı açıktır. Sonuçlar teknik doküman incelemesidir, kesin hukuki görüş niteliği taşımaz.

## Kaynakça

13 Aralık 2026 erişim kontrolü. SRC-022 için resmî JSON alanı `licenseListVersion` değeri `4103e93` olarak okundu. On iki kayıt da etkin ve OSI onaylı işaretlendi. OSI metin sayfalarında eski GNU kısa kimlikleri bulunabilir. Kimlik referansı SPDX JSON, hüküm referansı lisans metnidir.

- SRC-025 [OSI onaylı lisans listesi](https://opensource.org/licenses) — erişildi.
- SRC-026 [MIT](https://opensource.org/license/mit) — erişildi.
- SRC-027 [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0) — erişildi.
- SRC-028 [Apache uygulama rehberi](https://www.apache.org/legal/apply-license.html) — erişildi.
- SRC-029 [BSD-2-Clause](https://opensource.org/license/bsd-2-clause) — erişildi.
- SRC-030 [BSD-3-Clause](https://opensource.org/license/bsd-3-clause) — erişildi.
- SRC-031 [ISC](https://opensource.org/license/isc) — erişildi.
- SRC-032 [LGPL 2.1](https://opensource.org/license/lgpl-2-1) — erişildi.
- SRC-033 [MPL 2.0](https://www.mozilla.org/en-US/MPL/2.0/) — erişildi.
- SRC-034 [MPL SSS](https://www.mozilla.org/en-US/MPL/2.0/FAQ/) — erişildi.
- SRC-035 [Eclipse EPL 2.0](https://www.eclipse.org/legal/epl-2.0/) — giriş sayfasına erişildi. Madde metni [Eclipse’in lisans belgesinden](https://www.eclipse.org/org/documents/epl-2.0/EPL-2.0.html) okundu.
- SRC-036 [GPL 2.0](https://opensource.org/license/gpl-2.0) — erişildi.
- SRC-037 [GPL 3.0](https://opensource.org/license/gpl-3.0) — erişildi.
- SRC-014 [GNU GPL SSS](https://www.gnu.org/licenses/gpl-faq.html) — doğrudan erişilemedi.
- SRC-018 [SPDX ana dizini](https://spdx.org/licenses/) — doğrudan erişilemedi.
- SRC-019 [OSI SSS](https://opensource.org/faq) — erişildi.
- SRC-020 [AGPL 3.0](https://opensource.org/license/agpl-3.0) — önceki AGPL adresinin yönlendiği kanonik metin açıldı.
- SRC-021 [LGPL 3.0](https://opensource.org/license/lgpl-3-0) — erişildi.
- SRC-022 [SPDX JSON verisi](https://github.com/spdx/license-list-data/blob/main/json/licenses.json) — GitHub gösterimi ve ham JSON aynı kaynak olarak kullanıldı. İlk aktarım zaman aşımına uğradı, sıkıştırılmış tekrar tamamlandı.

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Görev |
|---|---|---|---|
| 0.1 | 2026-12-13 | İlk araştırma çıktısı incelemeye sunuldu. | RES-003 |
