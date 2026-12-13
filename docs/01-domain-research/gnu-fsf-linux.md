# GNU, Free Software Foundation, Linux ve GNU Lisans Ailesi

| Doküman kimliği | Sürüm | Durum | Oluşturulma ve güncellenme tarihi |
|---|---|---|---|
| RES-002 | 0.1 | İncelemeye hazır | 2026-12-13 |

## Amaç ve kapsam

GNU sisteminin, onu destekleyen kurumun ve Linux çekirdeğinin tarihini izleyerek lisans analizinde bileşen, sürüm ve istisna bilgisinin neden birlikte gerektiğini açıklamak.

## Girdiler

[RES-001](open-source-fundamentals.md), [araştırma planı](research-plan.md), kurum tarihçeleri, lisans metinleri, çekirdek belgeleri ve SPDX verisi.

## Kaynak seçimi ve yöntem

Tarihleri kurumların kendi kayıtlarıyla, yükümlülükleri ilgili metinlerle, çekirdek örneğini Linux projesinin belgelediği gerçek bildirimlerle karşılaştırdık. SPDX kimlikleri resmî JSON listesindeki licenseId alanlarıyla birebir karşılaştırıldı. Erişim ayrıntıları kaynakçada kayıtlıdır.

## Araştırma soruları

GNU hangi amaçla kuruldu ve FSF nasıl destekledi? Linux bu sisteme ne kattı? GPL hangi sürümlerden geçti? Copyleft hangi olaylarda önem kazanır? GPL, LGPL ve AGPL hangi koşulları ayırır? Sürüm seçeneği ve istisna nasıl korunur? Eksik kanıt analiz raporunu nasıl etkiler?

## Teknik açıklama

GNU’s Not Unix özyinelemeli adıyla duyurulan GNU, Unix benzeri özgür bir işletim sistemi geliştirme projesidir. FSF ise özgür yazılımı savunan, GNU'ya örgütsel ve mali destek veren kâr amacı gütmeyen kuruluştur. GNU GPL, FSF'nin yayımladığı yazılım lisansıdır. Bir paketin GNU projesine ait olması tek başına lisans sürümünü belirlemez. [FSFE proje tarihçesi](https://fsfe.org/freesoftware/gnuproject.en.html) · [FSF](https://www.fsf.org/about/)

| GNU bileşeni | Sistemdeki görevi |
|---|---|
| GCC | Kaynak programları hedef mimari için derleyen derleyici koleksiyonu. |
| GNU Bash | Komutları ve kabuk betiklerini yorumlar. |
| GNU Make | Hedefleri ve bağımlılıklarını izleyerek derleme adımlarını yürütür. |
| GNU Emacs | Genişletilebilir metin düzenleyicisi. |
| GNU C Library | Uygulamalara C çalışma zamanı ve sistem işlevleri için arayüz sağlar. |
| GNU Coreutils | Dosya, metin ve ortamla çalışan temel komutları sağlar. |
| GNU Hurd | GNU Mach üzerinde işletim sistemi hizmetlerini sunan sunucular topluluğu. |

### Kronoloji

| Yıl | Olay | Dayanak |
|---|---|---|
| 1983 | Richard Stallman GNU projesini duyurdu. | SRC-023 |
| 1985 | FSF kuruldu. | SRC-010, SRC-012 |
| 1989 | GNU GPL sürüm 1 yayımlandı. | SRC-012 |
| 1991 | GPL sürüm 2 yayımlandı. Linus Torvalds bağımsız Linux çekirdeğini geliştirmeye başladı. | SRC-012, SRC-010 |
| 1992 | Linux GNU GPL ile yeniden lisanslandı. GNU kullanıcı alanıyla bir araya gelen çekirdek kullanılabilir bir GNU/Linux sistemi sağladı. | SRC-023 |
| 2007 | GPL sürüm 3 yayımlandı. | SRC-024 |

Çekirdek süreçleri, belleği ve donanım erişimini yönetir. Kullanıcının çalıştırdığı kabuk ve araçlar ayrı bileşenlerdir. Bu nedenle Linux kullanan bir sistem farklı bir kullanıcı alanı seçebilir. Örneğin Android'in Linux çekirdeği kullanması ona GNU kullanıcı alanı veya tek bir dağıtım lisansı atamak için yeterli kanıt sağlamaz.

```mermaid
flowchart TD
    F[FSF] -->|destekler| G[GNU projesi]
    F -->|yayımlar| P[GNU GPL]
    G -->|kullanıcı alanı sağlar| S[GNU/Linux]
    L[Linux çekirdeği] -->|çekirdek sağlar| S
    L -->|sürüm 2 kapsamında| P
```

### Copyleft ve kullanım bağlamı

Copyleft, telif sahibinin kopyalama, değiştirme ve dağıtım izinlerini, belirtilen durumlarda alıcıların da özgürlüklerini koruyan koşullara bağlamasıdır. Kişisel kullanımda değişiklik yapmak, aynı tüzel kişi içinde çalıştırmak ve bir müşteriye kopya teslim etmek farklı olaylardır. Bir kuruluş değiştirdiği aracı kendi içinde çalıştırdığında sırf değişiklik yaptığı için herkese kaynak yayımlaması gerekmez. Üçüncü tarafa ikili kopya verildiğinde ilgili sürümün kaynak sağlama koşulları, alıcı ve kapsanan eserin sınırı incelenir. Bağımsız programları aynı ortamda vermek ile tek bir birleşik eser dağıtmak farklı değerlendirmeler gerektirir. Ağ üzerinden hizmette ayrıca uzak etkileşim koşulu aranır (SRC-019, SRC-020, SRC-021).

| Lisans | Kullanım ve dağıtım | Bağlantı ve ağ senaryosu |
|---|---|---|
| GPL | Program çalıştırılabilir ve değiştirilebilir. Kapsanan eserin dağıtımında bildirimler, lisans ve ilgili kaynak sağlama koşulları incelenir. | Bağlanan parçaların tek eser oluşturup oluşturmadığı önemlidir. Salt uzaktan kullanım GPL'de AGPL §13 benzeri kaynak teklifi doğurmaz. |
| LGPL | Kütüphane ve üzerindeki değişiklikler için sürüme özgü copyleft koşulları bulunur. | LGPLv3 §4, birleşik eserin farklı koşullarla dağıtımına belirli izinler verir. Bildirim, değiştirilmiş kütüphaneyle yeniden bağlama veya uygun paylaşımlı kütüphane mekanizması incelenir. |
| AGPL | GPL benzeri dağıtım koşullarına ek olarak ağ etkileşimini düzenler. | §13 uyarınca programı değiştiren kişi, sürüm uzaktan ağ etkileşimini destekliyorsa, onunla bu yolla etkileşen tüm kullanıcılara o sürümün karşılık gelen kaynağını ağ sunucusundan ücretsiz alabilecekleri belirgin bir imkân sunmalıdır. Bağlantı kapsamı ayrıca incelenir. |
| GFDL | Kılavuz ve benzeri belgelerin kopyalanması, değiştirilmesi ve dağıtılması için dokümantasyon lisansıdır. | Kütüphane bağlantısı ve programın ağda çalıştırılması bu karşılaştırmada uygulanamaz. |

### Sürüm, istisna ve gerçek çekirdek bildirimi

SPDX listesinde doğrulanan kimlikler (SRC-022, liste alanı `4103e93`): `GPL-1.0-only`, `GPL-2.0-only`, `GPL-2.0-or-later`, `GPL-3.0-only`, `GPL-3.0-or-later`, `LGPL-2.1-only`, `LGPL-3.0-only`, `AGPL-3.0-only`. **Only** belirtilen sürümle sınırlar. **Or-later** alıcıya belirtilen sürümü veya FSF'nin sonraki bir sürümünü seçme imkânı verir. Bildirimdeki bu seçim hakkı otomatik olarak en yeni sürümü atayarak temsil edilemez.

Linux belgeleri çekirdeğin bütününü GPL sürüm 2 only ve açık sistem çağrısı istisnasıyla tanımlar. UAPI başlıklarında belgelenen ham örnek `GPL-2.0 WITH Linux-syscall-note`, güncel gösterimle `GPL-2.0-only WITH Linux-syscall-note` olur. Normal sistem çağrılarıyla çekirdek hizmetlerinden yararlanmak kullanıcı alanı programını bu nedenle çekirdeğin türevi yapmaz. Bu sınır çekirdek kodunun programa kopyalanması hakkında genel izin vermez. Dosyaların kendi bildirimleri bulunabilir. Bir dağıtımın diğer paketleri bağımsız incelenir (SRC-016, SRC-017).

| Ham lisans bildirimi (temsili) | SPDX ifadesi | Belirsizlik | Önerilen işlem |
|---|---|---|---|
| GNU General Public License | — | Sürüm ve seçenek açık | Paket sürümüne ait bildirimleri manuel incele. |
| GNU General Public License version 2 only | GPL-2.0-only | Sürüm açık | Ham metni ve kaynağını sakla. |
| GNU GPL version 2 or later | GPL-2.0-or-later | Seçim hakkı açık | Seçeneği koru. |
| GNU GPL version 3 only | GPL-3.0-only | Sürüm açık | Paket bildirimiyle doğrula. |
| GPL v2 only with Linux syscall exception | GPL-2.0-only WITH Linux-syscall-note | İstisna adlandırılmış | İstisna metnini ve dosya kapsamını doğrula. |

## Çıktılar ve ilgili gereksinimler ve kararlar

Aşağıdaki adaylar gereksinim incelemesine girdidir. Önceki aday numaraları aynı önerinin kapsamını genişletir.

| Bulgu | Kaynak ve açıklama | Projeye etkisi | Gereksinim adayı |
|---|---|---|---|
| FND-009 | SRC-010, SRC-012. Proje, kuruluş ve lisans ayrı varlıklardır. | Yayıncı adından lisans çıkarılamaz. | Aday-01 kapsamında lisans kanıtını iste. |
| FND-010 | SRC-019–021. GPL ailesinde dağıtım, bağlantı ve ağ koşulları değişir. | Aile etiketi yetersiz kalır. | Aday-06 kapsamında hükmü lisans türüne bağla. |
| FND-011 | SRC-012, SRC-024. GPL'nin üç ana sürümü vardır. | Rapor doğru metne dayanmalıdır. | Aday-09: Ham bildirimle birlikte sürümü sakla. |
| FND-012 | SRC-022. Only ve or-later farklı seçimler verir. | Normalizasyon seçim hakkını silebilir. | Aday-09 kapsamında sürüm seçeneğini koru. |
| FND-013 | SRC-019–021. Değişiklik, özel kullanım ve dağıtım farklı koşulları tetikler. | Alıcı ve eser bileşimi önemlidir. | Aday-05 kapsamında dağıtım bağlamını kaydet. |
| FND-014 | SRC-020 §13. Değiştirilmiş AGPL programında uzak etkileşim koşulu vardır. | Kopya teslimi tek tetikleyici değildir. | Aday-06 kapsamında değişiklik ve ağ etkileşimini birlikte incele. |
| FND-015 | SRC-016, SRC-017. İstisna belirli kullanımların kapsamını değiştirir. | İstisnanın atılması hatalı uyarı üretebilir. | Aday-10: İstisnayı bağlı olduğu lisans ve dosyayla sakla. |
| FND-016 | SRC-016, SRC-022. Genel ad sürüm seçeneğini kanıtlamaz. | Yanlış kesinlik riski oluşur. | Aday-04 kapsamında eksik tanımı manuel incelemeye gönder. |

## Doğrulama kriterleri

Sekiz bulgu kaynaklara ve adaylara izlenebilir olmalı, sekiz kimlik resmî listede bulunmalı, eşleştirme örneklerinde ham kanıt ve belirsizlik korunmalıdır.

## Sınırlılıklar

Örnekler kavramsal tasarım girdileridir. Uyumluluk matrisi ve ayrıntılı kurallar RES-003 ve RES-004 çalışmaları için açıktır. Risk modeli, SPDX ayrıştırma algoritması ve kullanım senaryoları henüz belirlenmemiştir. Değerlendirmeler kesin hukuki görüş niteliği taşımaz.

## Kaynakça

13 Aralık 2026 erişim kontrolü. Önceki araştırmadaki kaynak kimlikleri korunmuştur. Bu incelemenin erişim kayıtları ayrı numaralandırılmıştır.

- SRC-009 [GNU tarihçesi](https://www.gnu.org/gnu/gnu-history.html) — doğrudan erişilemedi.
- SRC-010 [FSFE — GNU projesi](https://fsfe.org/freesoftware/gnuproject.en.html) — erişildi.
- SRC-011 [FSF — About](https://www.fsf.org/about/) — erişildi.
- SRC-012 [FSF — Licensing and Compliance Lab tarihçesi](https://www.fsf.org/blogs/licensing/celebrating-the-fsf2019s-35th-anniversary-stories-from-the-licensing-and-compliance-lab) — erişildi.
- SRC-013 [GNU lisansları](https://www.gnu.org/licenses/) — doğrudan erişilemedi.
- SRC-014 [GNU GPL FAQ](https://www.gnu.org/licenses/gpl-faq.html) — doğrudan erişilemedi.
- SRC-015 [GNU lisans tanımlama](https://www.gnu.org/licenses/identify-licenses-clearly.html) — doğrudan erişilemedi.
- SRC-016 [Linux Kernel Licensing Rules](https://docs.kernel.org/process/license-rules.html) — erişildi.
- SRC-017 [Linux-syscall-note](https://github.com/torvalds/linux/blob/master/LICENSES/exceptions/Linux-syscall-note) — erişildi.
- SRC-018 [SPDX License List](https://spdx.org/licenses/) — doğrudan erişilemedi.
- SRC-019 [OSI FAQ](https://opensource.org/faq) — erişildi.
- SRC-020 [AGPLv3 metni](https://opensource.org/license/agpl-v3) — erişildi.
- SRC-021 [LGPLv3 metni](https://opensource.org/license/lgpl-3-0) — erişildi.
- SRC-022 [SPDX resmî JSON listesi](https://raw.githubusercontent.com/spdx/license-list-data/main/json/licenses.json) — erişildi.
- SRC-023 [FSF — GNU sisteminin 30 yılı](https://www.fsf.org/news/gnu-system-free-software-celebrate-30-years) — kurumsal duyurunun dizinlenmiş metni incelendi.
- SRC-024 [FSF — GPLv3 duyurusu](https://gplv3.fsf.org/) — kurumsal duyurunun dizinlenmiş metni incelendi.

## Değişiklik geçmişi

| Sürüm | Tarih | Görev |
|---|---|---|
| 0.1 | 2026-12-13 | RES-002 ilk araştırma metni incelemeye sunuldu. |
