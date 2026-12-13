# OpenChain ve Açık Kaynak Yazılım Yönetişimi

| Alan | Değer |
|---|---|
| Doküman kimliği | RES-006 |
| Başlık | OpenChain ve Açık Kaynak Yazılım Yönetişimi |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-13 |
| Güncellenme tarihi | 2026-12-13 |

## Amaç

Açık kaynak yazılım kullanımını ve dağıtımını yönetmek için kurumun süreçlerini, OpenChain standartlarını ve analiz uygulamasının kanıt üretebileceği noktaları açıklamak.

## Kapsam

ISO/IEC 5230:2020 §§3.1–3.6 ayrıntılı incelenir. ISO/IEC 18974:2023, lisans uyumluluğundan ayrılan güvenlik güvence kapsamını açıklamak için kullanılır.

## Girdiler

[RES-004 uyumluluk araştırması](license-compatibility.md), [RES-005 kanıt ve normalizasyon araştırması](license-normalization-concept.md), ISO katalogları, OpenChain spesifikasyonu ve kurum uygulama örneği.

## Yöntem

Yayın yılı ve durum ISO kataloglarından doğrulandı. Madde ve doğrulama malzemesi kimlikleri, OpenChain’in ISO/IEC 5230:2020 ile işlevsel olarak eşdeğer gösterdiği İngilizce 2.1 metninden okundu. OpenChain referans kütüphanesi ve Eclipse Foundation örneği uygulama bağlamı sağlar. Bu örneklerdeki süreçler kurumlara özgüdür.

## Bulgular ve teknik açıklama

**OSS Governance**, kurumun açık kaynak yazılımı edinme, kullanma, değiştirme, dağıtma ve topluluğa katkı verme kararlarını roller, politikalar ve süreçlerle yönetmesidir. Süreç, geliştiricinin bağımlılık bildiriminden başlayıp sürüm sahibinin teslim kayıtlarına kadar uzanır. OpenChain projesi, açık kaynak yazılım tedarik zincirinde kurumların süreçlerini ortak ölçütlerle değerlendirebilmesi için standartlar, eğitim ve uygulama kaynakları sağlar (SRC-046, SRC-048, SRC-049).

| Yayımlanmış standart | Odak | Bu projedeki karşılığı |
|---|---|---|
| ISO/IEC 5230:2020, 1. baskı, Aralık 2020 | Açık kaynak lisans uyumluluk programı. ISO kataloğu 2026’da teyit edildiğini ve yürürlükteki baskı olduğunu bildiriyor. | Bileşen ve lisans kanıtı, inceleme, politika kararı ve uyumluluk çıktısı için dayanak. |
| ISO/IEC 18974:2023, 1. baskı, Aralık 2023 | Açık kaynak güvenlik güvence programı. OpenChain, bilinen güvenlik açıklarına ilişkin kontrolleri bu bağlamda örnekler. | Aynı bileşen envanterinden yararlanabilecek ayrı süreç. Güvenlik taraması ve güvenlik güvence değerlendirmesi kapsam dışı önerileridir. |

ISO/IEC 18974’ün önceki güvenlik rehberi ve şartname sürümleri tarihsel kaynaklardır. Bu araştırmada standart olarak ISO kataloğundaki yayımlanmış 2023 baskısı esas alınır (SRC-050, SRC-052).

### ISO/IEC 5230 madde grupları

| Madde | Doğrulanan konu | Uygulamanın rolü |
|---|---|---|
| 3.1 | Yazılı ve duyurulan politika, görev ve yetkinlik, farkındalık, program sınırı ve lisans hükümlerini inceleme süreci. | Analiz kapsamı, lisans kanıtı ve kural gerekçesi sunabilir. Eğitim ve farkındalık kurum kanıtıdır. |
| 3.2 | Dış lisans uyumluluk sorularına erişilebilir kanal ve yanıt süreci. Sorumluluk, zaman, bütçe, güncelleme, hukuki uzmanlık ve düzeltme kaynakları. | İnceleme yönlendirmesini ve vaka durumunu destekleyebilir. Kaynak ve uzmanı kurum sağlar. |
| 3.3 | Sağlanan yazılımın bileşen envanteri ve sık görülen lisans kullanım senaryolarının incelenmesi. | Manifestten kısmi envanter çıkarır. Kaynak/ikili dağıtım, değişiklik, bileşen birleşimi ve atıf gibi koşullar için ek veri isteyebilir. |
| 3.4 | Gerekli uyumluluk materyallerinin hazırlanması, dağıtımı ve arşivlenmesi. | Bildirim ve kaynak sağlama ihtiyacını raporlayabilir. Gerçek teslim farklı kanıt gerektirir. |
| 3.5 | Kurum katkıyı değerlendiriyorsa katkı politikasına, duyurusuna ve uygulama sürecine ilişkin şartlar. Doğrulama malzemeleri katkıya izin verilen durum için listelenir. | Dışarı katkı akışı, üçüncü taraf bileşen alımından farklıdır. |
| 3.6 | Kurumun kapsamı beyan edilmiş program için uygunluğu doğrulaması ve 18 aylık süreyi izlemesi. | Kanıt bağlantıları sağlayabilir. Uygunluk beyanı ve doğrulama kurumsal süreçtir. |

**Üç ayrı sonuç.** Teknik lisans uyumluluğu, belirli bileşen ve dağıtım senaryosundaki şartların birlikte karşılanabilmesidir. Kurum politikası kararı, kurumun o kullanımı kabul edip etmediğini gösterir. ISO uygunluğu, kapsamı ilan edilmiş programın bütün uygulanabilir standart gerekliliklerini yerine getirdiğine ilişkin değerlendirmedir. Uygulama tek başına sertifikasyon sağlamaz. OpenChain öz değerlendirme ile bağımsız değerlendirme veya üçüncü taraf sertifikasyonu yollarını ayrı sunar (SRC-046, SRC-047 §§3.1.4, 3.6, SRC-049).

Uyumluluk çıktılarının bileşimi dağıtım ve lisans koşullarına göre değişebilir. Telif veya atıf bildirimleri, lisans kopyaları, karşılık gelen kaynak ya da geçerli yazılı teklif ve envanter bu çıktılara örnektir. Uygulama raporunun varlığı, çıktıların doğru sürümle alıcıya sağlandığını kanıtlamaz (SRC-047 §§2.1, 3.4.1). Eclipse örneğinde fikrî mülkiyet incelemesi, periyodik değerlendirme ve SBOM kanıtları kendi yönetişim modeli içinde açıklanır (SRC-051).

## Çıktılar

- [OpenChain madde ve proje kapsamı eşleştirmesi](openchain-requirements-mapping.md)
- [Yönetişim akışı, örnek politika ve denetim izi](governance-workflow-concept.md)

## İlgili gereksinimler ve kararlar

| Bulgu | Konu | Açıklama ve projeye etkisi | Dayanak | Mevcut aday |
|---|---|---|---|---|
| FND-047 | Yönetişim süreçleri | Bağımlılık yönetimi, sorumluluk ataması, inceleme ve sürüm teslimi birlikte tasarlanır. | SRC-047 §§3.1–3.4, SRC-051 | Aday-05, Aday-06 |
| FND-048 | ISO/IEC 5230 kapsamı | Ölçüt, üçüncü taraflara sağlanan yazılımı kapsayan, sınırları beyan edilmiş kurumsal programdır. Analiz kapsamı ve program kapsamı ayrı izlenir. | SRC-045, SRC-047 §§2.5, 2.8, 3.1.4 | Aday-01, Aday-05 |
| FND-049 | Kurum politikaları | Yazılı ve duyurulmuş politika kurumca belirlenir. Kural sonucu teknik lisans bulgusuyla birlikte fakat ayrı gösterilir. | SRC-047 §3.1.1, SRC-048 | Aday-08 |
| FND-050 | Bileşen envanteri | Sağlanan sürümün OSS bileşenleri ve tespit edilen lisansları izlenir. Manifest bulgusunun kapsamadığı bileşenler açık kalır. | SRC-047 §3.3.1 | Aday-01, Aday-04, Aday-09 |
| FND-051 | Karar kayıtları | İnceleme ve onay kayıtları bileşen, senaryo ve gerekçeye bağlanır. Önerilen kayıtlar sürecin izlenmesine yardımcı olur. | SRC-047 §§3.3.1–3.3.2 ve proje çıkarımı | Aday-05, Aday-08, Aday-11 |
| FND-052 | Uyumluluk çıktıları | Lisansın ve dağıtımın gerektirdiği bildirim, lisans metni veya kaynak sağlama çıktıları belirlenir. Teslim edildiği ayrıca doğrulanır. | SRC-047 §§2.1, 3.4.1 | Aday-02, Aday-06 |
| FND-053 | Manuel inceleme | Belirsiz lisans ve dağıtım bağlamı yetkili incelemeye yönlendirilir. Gerekirse kurumun sağladığı hukuki uzmanlık kullanılır. | SRC-047 §§3.1.5, 3.2.2, 3.3.2 ve proje çıkarımı | Aday-04, Aday-10 |
| FND-054 | Sürüm izlenebilirliği | Sürüm anındaki bileşen, lisans kanıtı ve politika sürümü korunur. Yeni analiz eski kararın üzerine yazılmaz. | SRC-047 §§3.3.1, 3.4.1 ve proje çıkarımı | Aday-09, Aday-11 |
| FND-055 | Güvenlik ayrımı | ISO/IEC 18974 güvenlik güvence programı, ISO/IEC 5230 lisans uyumluluk programı için ölçüt sağlar. Ortak envanterden yararlanılabilir. | SRC-045, SRC-050, SRC-052 | Aday-07, Aday-08 |
| FND-056 | Sertifikasyon sınırı | Uygulama kanıt hazırlamayı destekler. Beyan, kapsamı belirlenmiş kurum programına ve tüm uygulanabilir gerekliliklere dayanır. | SRC-047 §§3.6.1–3.6.2, SRC-049 | Aday-07, Aday-11 |

Eşleştirmeler mevcut adayları ayrıntılandırır. Bu aşamada özellik kapsamı veya kurumsal süreç kararı alınmadı.

## Doğrulama kriterleri

Altı madde grubu ve alt maddeleri kaynakla izlenebilmeli. Politika, teknik lisans sonucu, standarda uygunluk ve güvenlik güvence kapsamı ayrılmalı. On bulgunun her biri ilgili mevcut adaylara bağlanmalı.

## Sınırlılıklar

Yayımlanmış standartların uygulama ve kanıt gereklilikleri, proje adaylarına kısmi olarak eşlenmiştir. Tam kurumsal uygunluk, güvenlik denetimi veya hukuki görüş bu araştırmanın kapsamı dışındadır.

## Kaynakça

13 Aralık 2026 erişim kontrolü. Madde numaraları için SRC-047, yayın yılı ve durum için ISO katalogları esas alındı.

- SRC-045 [ISO — ISO/IEC 5230:2020 katalog kaydı](https://www.iso.org/standard/81039.html) — erişildi. Yayın ve 2026 teyit bilgisi katalogdan doğrulandı.
- SRC-046 [OpenChain — License Compliance](https://openchainproject.org/license-compliance) — erişildi. ISO ile işlevsel eşdeğerlik ve uygunluk yolları açıklandı.
- SRC-047 [OpenChain — İngilizce 2.1 spesifikasyonu](https://github.com/OpenChain-Project/License-Compliance-Specification/blob/master/ISO-5230-2020/en/ISO-5230-2020.md) — erişildi. [Aynı metnin ham kopyasında](https://raw.githubusercontent.com/OpenChain-Project/License-Compliance-Specification/master/ISO-5230-2020/en/ISO-5230-2020.md) §§3.1–3.6 ve doğrulama malzemeleri okundu. [OpenChain sayfasının işaret ettiği 2.1 PDF kaydı](https://github.com/OpenChain-Project/License-Compliance-Specification/blob/master/Official/en/2.1/openchainspec-2.1.pdf) ayrıca açıldı.
- SRC-048 [OpenChain — Reference Material](https://github.com/OpenChain-Project/Reference-Material) — erişildi. Uygulama ve eğitim kaynakları olarak kullanıldı.
- SRC-049 [OpenChain — SSS ve öz değerlendirme](https://openchainproject.org/resources/faq) — erişildi. Program kapsamı ve öz değerlendirme açıklamaları incelendi.
- SRC-050 [OpenChain — Security Assurance](https://openchainproject.org/security-assurance) — erişildi. Güvenlik güvence kapsamı ve önceki rehberlerin tarihçesi incelendi.
- SRC-051 [Eclipse Foundation — OpenChain uygulama örneği](https://www.eclipse.org/projects/articles/governance/openchain-5230/) — erişildi. Kuruma özgü süreç ve inceleme örneği olarak kullanıldı.
- SRC-052 [ISO — ISO/IEC 18974:2023 katalog kaydı](https://www.iso.org/standard/86450.html) — erişildi. Yayın ve kapsam bilgisi katalogdan doğrulandı.

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Görev |
|---|---|---|---|
| 0.1 | 2026-12-13 | Araştırma çıktısı incelemeye sunuldu. | RES-006 |
