# FOSSology analizi

| Alan | Değer |
|---|---|
| Doküman kimliği | BEN-002 |
| Başlık | FOSSology analizi |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-14 |
| Güncellenme tarihi | 2026-12-14 |

## Amaç

FOSSology’nin dosya taramasını, lisans kanıtının insan tarafından incelenmesini ve sonuçların raporlanmasını nasıl yürüttüğünü incelemek.

## Kapsam

Nomos, Monk ve Ojo ajanları, kaynak kodu taraması, iş zamanlama, web arayüzü, veri tabanı, inceleme kararı ve raporlama ele alındı.

## Girdiler

FOSSology 4.7.3 yayını (kısa commit `13b389c`), etiketli README, resmî özellik sayfası ve wiki ile projenin [yönetişim akışı](../01-domain-research/governance-workflow-concept.md). [SRC-122]–[SRC-126].

## Yöntem

Sürüm ve teknoloji ön koşulları etiketli README ve yayın notuyla kontrol edildi. Ajanlar ve inceleme davranışı resmî wiki, özellik sayfası ve resmî tarayıcı entegrasyonu belgesinden incelendi. BEN-006 için [ortak ölçütler](README.md#ortak-ölçütler) kullanıldı. [SRC-122]–[SRC-131].

## Bulgular veya teknik açıklama

### Sürüm ve mimari

FOSSology’nin 4.7.3 etiketindeki README, GPL-2.0-only tanımlayıcısını taşır. Projenin resmî lisans sayfası kaynak kodunda GPL 2 ve LGPL 2.1 kullanıldığını belirtir. Bileşen bazında yeniden kullanma değerlendirmesinde ilgili dosyanın lisansı kontrol edilmelidir. Sistem, kaynak yüklemelerini işleyen zamanlayıcı ve ajanlar, PHP web uygulaması, Apache HTTP Server ve PostgreSQL veri tabanından oluşur. Etiketli README, PHP 7.3 ve sonrasını ve Apache HTTP Server 2.4 ve sonrasını belirtir. Depoda C/C++ ve PHP kaynakları yer alır. Zamanlayıcı, arşiv açma ve tarama işlerini yürütür. Tarama sonucu ve karar verileri, web arayüzünden okunur. Araç setinde komut satırından kullanılabilen tarayıcılar da bulunur. [SRC-122], [SRC-123], [SRC-124], [SRC-126], [SRC-140].

### Ajanlar ve inceleme

| Ajan | Girdi | Yöntem ve çıktı | Sınırlılık | Kaynak |
|---|---|---|---|---|
| Nomos | Dosya içeriği | Kısa ifade imzaları, düzenli ifadeler ve yakınlık gibi sezgisel kurallarla lisans adayı üretir. Eşleşen konumu işaretleyebilir. | İmza ve sezgisel kural kapsamı sonucu etkiler. | [SRC-127] |
| Monk | Dosya metni ve veri tabanındaki referans metinler | Dosya ve referansı sözcükler üzerinden karşılaştırır. Tam ve kısmi sonuçlar ile metin farklarını incelemeye sunar. | Veri tabanındaki referans metinlerinin kapsamıyla sınırlıdır. | [SRC-125], [SRC-128] |
| Ojo | Dosyadaki `SPDX-License-Identifier` bildirimi | SPDX başlığındaki lisans ifadesini bildirime dayalı bulgu olarak tanır. | Bildirimin mevcut ve dosya için doğru olması önemlidir. Başlık ile lisans metni çelişirse insan incelemesi gerekir. | [SRC-126], [SRC-129] |

Web görünümü ajan sonuçlarını, lisans kararlarını ve açık incelemeleri dosya/dizin seviyesinde gösterir. İnceleyen kişi, adayın metin dayanağına bakıp dosya için lisansı belirleyebilir, bilinmiyor olarak kaydedebilir veya yeniden görüşmeye bırakabilir. Bazı otomatik sonuçlandırma seçenekleri ajan bulgularındaki uyumu kullanır. Kayda alınan sonuçlandırılmış lisans ile tarayıcı adayının kaynağı izlenebilir. [SRC-126], [SRC-130], [SRC-131], [SRC-141].

### BEN-006 için araç profili

| Ölçüt | Belgelenen durum |
|---|---|
| Girdi ve çözümleme | Kaynak paketi veya dosya, yükleme ve açma akışına girer. Paket metaverisi çıkaran ajanlar belgelenir. npm, Python ve Dart için manifest/lockfile üzerinden geçişli çözümleme bu incelemede doğrulanmadı. [SRC-124], [SRC-126], [SRC-131] |
| Lisans kanıtı | Dosya başlığı, sezgisel imza ve referans metni eşleşmesi ayrı kökenler sağlar. Monk metin farkı ve Nomos konum bilgisi incelemeyi destekler. [SRC-127]–[SRC-129] |
| İnceleme ve politika | Açık ve sonuçlandırılmış inceleme durumları, ajan bulgusu ve insan kararı web arayüzünde izlenir. Compatibility Agent, yönetici tarafından tanımlanan lisans çifti veya lisans türü kurallarıyla, dosya lisansını ana lisansla karşılaştırır. Kuruma özgü genel politika dili ve değişmez denetim kaydı doğrulanmadı. [SRC-130], [SRC-131], [SRC-142], [SRC-143] |
| Çıktı ve SBOM | SPDX raporu, telif bildirimleri içeren README ve inceleme sonuçları belgelenir. 4.5.0 yayın notları SPDX 3.0 rapor desteğinin eklendiğini kaydeder. 4.7.3’te üretilen raporların şema uyumu ve bağımlılık ilişkisi kapsamı çalıştırılarak doğrulanmadı. [SRC-123], [SRC-125], [SRC-126], [SRC-143] |
| Çalıştırma ve ölçüm | Web, zamanlayıcı ve PostgreSQL kullanan sistem dağıtımı ile komut satırı taraması belgelenir. Kurulum, yükleme, karar ve rapor üretimi çalıştırılmadı. [SRC-123], [SRC-126] |

Güçlü yönler, aynı dosya için farklı kanıt türlerini yan yana göstermek ve operatörün sonucunu tarayıcı bulgusundan ayrı saklamaktır. İnsan incelemesi, kararın bağlamı ve kuruluş kurallarının ayrıca belgelenmesine elverişlidir. [SRC-125], [SRC-130], [SRC-131].

## Çıktılar

Projeye aktarılabilecek yöntemler, manifest bildirimi ile kaynak taramasının kanıtlarını ayrı kaydetmek, çelişkileri açık incelemeye yönlendirmek ve sonuçlandırılmış kararın dayanağını raporda göstermek.

## İlgili gereksinimler ve kararlar

Aday-04 eksik veya çelişkili kanıtın incelenmesine, Aday-08 politika ve teknik sonucun ayrımına, Aday-09 kanıt kökeninin korunmasına, Aday-11 inceleme durumu ile dayanak bağlantısına karşılık gelir. [Gereksinim adayları](../01-domain-research/domain-research-report.md).

## Doğrulama kriterleri

Sürüm ve lisans kaydı etiketli kaynağa bağlanmalı. Üç ajan için yöntem ve sınırlılık açık olmalı. Yüklemeden ajan önerilerine, insan kararına ve rapora giden akış kaynaklarla izlenebilmeli.

## Sınırlılıklar

Etiketli Ojo dizini web aracında açılamadı. Wiki’deki Ojo bağlantısı ana wiki sayfasına döndü. Başlık tespiti resmî ajan listesi ve FOSSology tarayıcı entegrasyonu belgesi ile doğrulandı. Wiki sürüme sabitlenmedi. Tam veri tabanı şeması, ajan sonuç kalitesi ve çalışma performansı ölçülmedi.

## Kaynakça

| Kimlik | Resmî kaynak | Sürüm veya kapsam | Erişim |
|---|---|---|---|
| SRC-122 | [FOSSology 4.7.3 yayın notları](https://github.com/fossology/fossology/releases/tag/4.7.3) | 4.7.3 | 2026-12-14 |
| SRC-123 | [FOSSology etiketli README](https://raw.githubusercontent.com/fossology/fossology/4.7.3/README.md) | 4.7.3 | 2026-12-14 |
| SRC-124 | [FOSSology resmî deposu](https://github.com/fossology/fossology) | Yaşayan depo | 2026-12-14 |
| SRC-125 | [FOSSology özellikleri](https://www.fossology.org/features/) | Yaşayan sayfa | 2026-12-14 |
| SRC-126 | [FOSSology Wiki](https://github.com/fossology/fossology/wiki/) | Yaşayan wiki | 2026-12-14 |
| SRC-127 | [FOSSology Nomos](https://github.com/fossology/fossology/wiki/Nomos) | Yaşayan wiki | 2026-12-14 |
| SRC-128 | [FOSSology Monk](https://github.com/fossology/fossology/wiki/Monk) | Yaşayan wiki | 2026-12-14 |
| SRC-129 | [FOSSology Scan Action](https://github.com/fossology/fossology-action) | Yaşayan entegrasyon belgesi | 2026-12-14 |
| SRC-130 | [FOSSology License View](https://github.com/fossology/fossology/wiki/License-View) | Yaşayan wiki | 2026-12-14 |
| SRC-131 | [FOSSology Uploading Packages](https://github.com/fossology/fossology/wiki/Uploading-Packages) | Yaşayan wiki | 2026-12-14 |
| SRC-140 | [FOSSology resmî lisans bilgisi](https://www.fossology.org/about/license/) | Yaşayan sayfa | 2026-12-14 |
| SRC-141 | [FOSSology Basic Workflow](https://www.fossology.org/get-started/basic-workflow/) | Yaşayan kılavuz | 2026-12-14 |
| SRC-142 | [FOSSology Compatibility Agent](https://github.com/fossology/fossology/wiki/Compatibility-Agent) | Yaşayan wiki | 2026-12-14 |
| SRC-143 | [FOSSology 4.5.0 yayın notları](https://github.com/fossology/fossology/releases/tag/4.5.0) | 4.5.0 özellik geçmişi | 2026-12-14 |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Yazar / görev |
|---|---|---|---|
| 0.1 | 2026-12-14 | İlk belge incelemeye hazırlandı. | BEN-002 |
