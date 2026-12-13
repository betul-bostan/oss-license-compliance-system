# SPDX ve OSI Araştırması

| Alan | Değer |
|---|---|
| Doküman kimliği | RES-005 |
| Başlık | SPDX ve OSI Araştırması |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-13 |
| Güncellenme tarihi | 2026-12-13 |

## Amaç

Lisans bildirimini temsil eden SPDX standardı, lisans ve istisna kataloğu ile OSI’nin lisans onay sürecini teknik açıdan açıklamak.

## Kapsam

İfade grameri için SPDX **3.0.1 Ek B** esas alındı. **2.3.1 Ek D** karşılaştırma profilidir. Lisans ve istisna örnekleri için **License List v3.29.0** sabit veri sürümüdür. Spesifikasyon sürümü grameri, liste sürümü tanınan kimlikleri ve metin verisini belirler.

## Girdiler

[RES-003 lisans aileleri](license-taxonomy.md), [RES-004 uyumluluk çalışması](license-compatibility.md), SPDX ekleri, yayımlanmış veri paketi ve OSI belgeleri.

## Yöntem

SPDX ifade grameri ve metin eşleştirme rehberi karşılaştırıldı. Listeye dahil olma ve OSI onayı için ilgili kurumların belgeleri ayrı okundu. Aşağıdaki yöntem ve politika örnekleri proje için değerlendirme adaylarıdır.

## Bulgular ve teknik açıklama

**SPDX (Software Package Data Exchange)**, yazılım ve ilgili eserler hakkında bileşen, lisans ve köken gibi bilgilerin yapılandırılmış biçimde paylaşılmasını sağlayan bir standarttır. **SPDX License List**, yaygın lisans ve istisnalar için kısa kimlik, tam ad, metin ve kalıcı bağlantı sağlar. Bir kimlik tek bir lisansı veya istisnayı işaret eder. Bir ifade ise birden çok koşulu veya seçim hakkını temsil edebilir. Bileşenin o ifadeye tabi olduğunun kanıtı, ilgili sürümün bildirimi veya dosyasında aranır (SRC-018, SRC-022, SRC-041).

**Listeye dahil olma ve OSI onayı farklı alanlardır.** Örneğin v3.29.0’da `MIT` ve `Adobe-2006` listelenir. MIT OSI onaylı işaretlenir, Adobe-2006 işaretlenmez. OSI, lisansın Open Source Definition ölçütlerine uygunluğunu kendi sürecinde inceler. OSD, yeniden dağıtım, kaynak koda erişim, türevler ve ayrımcılık yasağı gibi ölçütleri kapsar. Resmî onay, incelenen lisans metni ve sürümüne aittir. Bir bileşenin gerçekten o metinle lisanslanması, kullanımın teknik uyumluluğu ve kurumun kabulü ayrı değerlendirmelerdir (SRC-001, SRC-018, SRC-022, SRC-025, SRC-043).

**OSI inceleme süreci.** Başvuru `license-review` listesine yapılır. Başvuran, açık tartışmadaki sorulara yanıt verir. Metin değişikliği gerektiğinde mevcut sürüm geri çekilip yeni sürüm sunulur. Lisans komitesi görüşleri ve uzlaşmayı değerlendirir, önerisini OSI yönetim kuruluna iletir. Kurul oylar, karar listeye bildirilir ve onaylanan lisans için web kaydı güncellenir (SRC-043).

**Metin eşleştirme rehberi.** SPDX 3.0.1 Ek C metnin sözcüklerini, sırasını ve hukuki kapsamını esas alır. Boşluk veya harf biçimi gibi izin verilen değişimleri ve şablonda değiştirilebilir ya da çıkarılabilir olarak işaretlenen parçaları tanımlar. Bir lisans adı sözlükte bulunsa bile metnin koşullarının eşleştiği ayrıca kanıtlanır. Ek şart veya farklı bir hüküm, benzerliğe dayanarak silinemez. İstisna ve ek metin varsa dayanağı ana lisansla birlikte incelenir (SRC-044).

## Çıktılar

- [SPDX ifade analizi ve AST](spdx-expression-analysis.md)
- [Kavramsal normalizasyon ve test adayları](license-normalization-concept.md)

## İlgili gereksinimler ve kararlar

| Bulgu | Sonuç ve proje etkisi | Dayanak | Mevcut aday |
|---|---|---|---|
| FND-037 | Standart kimlikler metni sürüme bağlı biçimde işaret eder. Paket kanıtından ayrı saklanır. | SRC-018, SRC-022 | Aday-01, Aday-09 |
| FND-038 | Listelenme, OSI onayı ve kurum kabulü farklı kayıtlardır. | SRC-001, SRC-025, SRC-043 | Aday-07, Aday-08 |
| FND-039 | AND eşzamanlı şartları, OR lisans seçimini gösterir. OR dalı seçildiğinde koşulları ve gerekçeyi sakla. | SRC-041 Ek B | Aday-02, Aday-05, Aday-06, Aday-08 |
| FND-040 | WITH ek metni basit ifadenin kapsamına bağlar. Ekin etkisi somut kanıtla değerlendirilir. | SRC-041 Ek B, SRC-042 Ek D | Aday-06, Aday-10 |
| FND-041 | Öncelik ve parantez ağaç yapısını ve değerlendirilecek dalları belirler. | SRC-041 Ek B | Aday-02, Aday-06 |
| FND-042 | Kullanımdan kaldırılan kimlikler ve eski birleşik kayıtlar için sürüme bağlı dönüşüm gerekir. Ham ifade korunur. | SRC-018, SRC-022, RES-002 | Aday-04, Aday-09, Aday-10 |
| FND-043 | Özel lisans referansı bir belge ve metne bağlanır. Çözüm bulunamazsa incelemeye gider. | SRC-041 Ek B | Aday-01, Aday-04, Aday-11 |
| FND-044 | İfade geçerliliği ve lisans uyumluluğu bağımsızdır. Geçersiz ifade otomatik politika onayı üretmez. | SRC-041 Ek B, RES-004 | Aday-04, Aday-05, Aday-08 |
| FND-045 | Ham bildirim, konum ve dönüşüm dayanağı denetlenebilirlik için korunur. | SRC-044 ve proje çıkarımı | Aday-01, Aday-09, Aday-11 |
| FND-046 | Veri sürümü değiştiğinde kimlik ve eski kayıt durumları yeniden değerlendirilebilir. Sonucun hangi sürümle üretildiği kaydedilir. | SRC-018, SRC-022 | Aday-09, Aday-11 |

Aday-03 kapsamındaki ücretli dağıtım olgusu ifade kimliğinden çıkarılmaz. Araştırma mevcut Aday-01–Aday-11 kapsamını ayrıntılandırır.

## Doğrulama kriterleri

Gramer ve veri sürümü ayrılır. Her bulgunun kaynağı ve aday ilişkisi bulunur. Ayrıştırma ve normalizasyon belgeleri ortak test profili ve durumları kullanır.

## Sınırlılıklar

Araştırma, ifade gramerine ve seçilmiş eşleştirme örneklerine odaklanır. Bir kütüphane, ayrıştırıcı, politika veya kullanım senaryosu modeli seçilmedi. Eşleştirme ve onay bilgileri tek başına kesin hukuki görüş sağlamaz.

## Kaynakça

13 Aralık 2026 erişim kontrolü. JSON için RES-003’teki SRC-022 kimliği korundu. RES-005 örnekleri sabit yayımlanmış sürüme bağlandı.

- SRC-001 [OSI Open Source Definition](https://opensource.org/osd) — erişildi.
- SRC-018 [SPDX License List](https://spdx.org/licenses/) — bu görevde erişildi.
- SRC-022 [SPDX license-list-data](https://github.com/spdx/license-list-data) — erişildi. [v3.29.0 yayını](https://github.com/spdx/license-list-data/releases/tag/v3.29.0) ve [sabit lisans JSON](https://github.com/spdx/license-list-data/blob/v3.29.0/json/licenses.json), [sabit istisna JSON](https://github.com/spdx/license-list-data/blob/v3.29.0/json/exceptions.json).
- SRC-025 [OSI Approved Licenses](https://opensource.org/licenses) — erişildi.
- SRC-041 [SPDX 3.0.1 Ek B](https://spdx.github.io/spdx-spec/v3.0.1/annexes/spdx-license-expressions/) — [istenen 3.0 adresinin](https://spdx.github.io/spdx-spec/v3.0/annexes/SPDX-license-expressions/) yönlendirdiği sürüm açıldı.
- SRC-042 [SPDX 2.3.1 Ek D](https://spdx.github.io/spdx-spec/v2.3.1/SPDX-license-expressions/) — erişildi.
- SRC-043 [OSI License Review Process](https://opensource.org/licenses/review-process) — erişildi.
- SRC-044 [SPDX 3.0.1 Ek C, resmî eşleştirme rehberi](https://spdx.github.io/spdx-spec/v3.0.1/annexes/license-matching-guidelines-and-templates/) — License List’teki rehber bağlantısının sürümlenmiş karşılığı açıldı. İlk denenen eski 3.0 rehber yolu açılmadı.

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Görev |
|---|---|---|---|
| 0.1 | 2026-12-13 | Araştırma çıktısı incelemeye sunuldu. | RES-005 |
