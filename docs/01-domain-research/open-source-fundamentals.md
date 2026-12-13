# Açık Kaynak Yazılım ve Özgür Yazılım Temelleri

| Doküman kimliği | Sürüm | Durum | Oluşturulma ve güncellenme tarihi |
|---|---|---|---|
| RES-001 | 0.1 | İncelemeye hazır | 2026-12-13 |

## Amaç

Bir bağımlılığın erişilebilirliği, lisansının sağladığı haklar ve planlanan kullanımın kurum tarafından kabulü arasındaki ilişkiyi açıklamak.

## Kapsam

Açık kaynak tanımı, kullanıcı özgürlükleri, lisans kanıtları ve bunların analiz raporuna etkileri.

## Girdiler

[Araştırma planı](research-plan.md), OSI tanımı ve SSS, FSF açıklamaları ve GitHub lisanslama rehberleri.

## Kaynak seçimi ve yöntem

Tanımlar için ölçütleri yayımlayan kurumların metinleri, depo görünürlüğü için platformun kendi belgeleri seçildi. Belirlenen metinlerdeki tanımlar ve örnekler sorularla eşleştirildi. Tablodaki proje önerileri bu incelemeden çıkarılmıştır.

## Araştırma soruları

OSS nedir? Kod görünürlüğü yeterli midir? OSI hangi on ölçütü kullanır? FSF hangi dört özgürlüğü tanımlar? İki yaklaşım nasıl ayrılır? Ücretsiz sunum gerekir mi? Lisans hangi izinleri açıklar? Eksik bilgi nasıl işlenir? Kurum bir bağımlılık hakkında verdiği kararı nasıl gerekçelendirebilir?

## Bulgular ve teknik açıklama

GitHub'da herkese açık bir depoyu görmek ve platformda çatallamak mümkündür. Bu özellikler kodu başka bir ürünle dağıtma iznini kanıtlamaz. Açık kaynak sınıflandırması, kodun incelenebilmesiyle birlikte kullanım, değişiklik ve dağıtım haklarını sağlayan koşullara dayanır (SRC-001, SRC-006).

### Open Source Definition

| İngilizce ölçüt | Türkçe karşılığı ve anlamı (SRC-001) |
|---|---|
| Free Redistribution | Serbest yeniden dağıtım. Yazılımın bir derlemede satışı veya ücretsiz paylaşımı için lisans bedeli şart koşulamaz. |
| Source Code | Kaynak kodu. Geliştiricinin değişiklik yapacağı biçim makul biçimde edinilebilmeli, kaynak ve derlenmiş biçim dağıtılabilmelidir. |
| Derived Works | Türev eserler. Değişiklik yapılabilmeli ve türevler özgün lisans koşullarıyla dağıtılabilmelidir. |
| Integrity of The Author's Source Code | Özgün kodun bütünlüğü. Değişikliklerin yamalarla sunulması istenebilir. Değiştirilmiş koddan derlenen sürüm dağıtılabilmelidir. |
| No Discrimination Against Persons or Groups | Kişiler ve gruplar arasında ayrım yapılamaz. |
| No Discrimination Against Fields of Endeavor | Faaliyet alanı kısıtlanamaz. Ticarette ve araştırmada kullanım buna dahildir. |
| Distribution of License | Lisansın aktarılması. Her alıcı, ek sözleşme imzalamadan aynı hakları edinmelidir. |
| License Must Not Be Specific to a Product | Üründen bağımsızlık. Yazılım derlemeden çıkarıldığında haklar korunmalıdır. |
| License Must Not Restrict Other Software | Aynı ortamda dağıtılan bağımsız yazılımlara lisans dayatılamaz. |
| Technology Neutrality | Teknoloji tarafsızlığı. Haklar belirli bir teknolojiye veya arayüze bağlanamaz. |

### Dört özgürlük

FSF'nin yaklaşımında kişi (0) programı her amaçla çalıştırabilir, (1) işleyişini inceleyip ihtiyaçlarına göre değiştirebilir, (2) özgün kopyaları başkalarına verebilir ve (3) kendi değiştirdiği sürümü dağıtabilir. 1 ve 3 için kaynak koda erişim ön koşuldur. Kopyanın ücretle satılması bu haklarla bağdaşır (SRC-002, SRC-003, SRC-008).

### Kavramsal karşılaştırma

Özgür yazılım hareketi kullanıcı özerkliğini ve paylaşmanın etik değerini öne çıkarır. Daha sonra yaygınlaşan açık kaynak yaklaşımı lisans koşullarını ve açık geliştirmenin pratik yararlarını vurgular. Kapsadıkları yazılımlar büyük ölçüde ortaktır (SRC-002, SRC-003).

| Terim | Ayırt edici özellik |
|---|---|
| OSS | Open Source Software. Dağıtım koşulları OSI ölçütlerini karşılar. |
| FOSS | Free and Open Source Software. İki geleneği birlikte anan üst terim. |
| FLOSS | Free/Libre and Open Source Software. Libre sözcüğü özgürlük anlamını belirginleştirir. |
| Free Software | Kullanıcısına dört özgürlüğü sağlayan yazılım. |
| Freeware | Ücretsiz sunulan yazılım. Adlandırma yalnızca fiyat hakkında bilgi verir. |
| Proprietary Software | Kullanıcının çalıştırma, inceleme, değiştirme veya paylaşma özgürlüklerinden birini ya da birkaçını kısıtlayan yazılım. |
| Source-Available Software | Kod incelenebilir. Örneğin ticari kullanım yasaksa açık kaynak ölçütleri karşılanmaz. |
| Public Domain | Eserin telif koruması dışında olması. Durum ilgili yargı alanına bağlıdır. |
| Copyright | Eser üzerindeki çoğaltma ve dağıtım gibi hakların hukuki temeli. |
| Software License | Hak sahibinin yazılım üzerinde hangi işlemlere hangi şartlarla izin verdiğini bildiren metin. |

### Lisans koşulları ve kurumsal değerlendirme

Ticari kullanım, örneğin bir işletmede program çalıştırmayı kapsar. Özel kullanımda bir ekip yaptığı değişikliği kendi içinde tutabilir. Ürünün kopyasını müşteriye vermek ise dağıtımdır. Bu durumda özgün telif bildirimini koruma, lisans metnini ekleme, değişiklikleri belirtme veya ilgili kaynak kodu sağlama gibi koşullar gündeme gelebilir. Patent izninin kapsamı, garanti reddi ve zararlar için sorumluluk sınırlaması ayrıca metinden okunur. Her lisans bu hükümleri aynı biçimde içermez (SRC-001, SRC-002, SRC-005).

Bir bileşen için envanterde paket sürümü ve bulunan metin tutulursa inceleyen kişi hangi sürüm hakkında karar verildiğini görebilir. Lisans yükümlülüğü, kullanım senaryosu ve kurumun kabul ölçütü ayrı kaydedildiğinde bir politika değişikliğinin önceki risk kararını neden etkilediği denetlenebilir. Manifest alanının boş olması yalnızca bir kanıt eksikliğidir. Paket içeriği ve ilgili sürümün deposu incelenir. İzin doğrulanamazsa rapor belirsizliği ve inceleme gerekçesini taşır (SRC-005, SRC-006 üzerinden proje çıkarımı).

## Çıktılar ve ilgili gereksinimler ve kararlar

Son sütun gereksinim mühendisliğinde değerlendirilecek önerileri içerir.

| Bulgu | Dayanak ve açıklama | Projeye etkisi | Gereksinim adayı |
|---|---|---|---|
| FND-001 | SRC-001, SRC-006. Herkese açık depo dağıtım iznini kanıtlamaz. | Görünürlük yanlış pozitif üretebilir. | Aday-01: Sınıflandırmayı sürüme ait lisans kanıtına bağla. |
| FND-002 | SRC-002. Lisansların tanıdığı hak ve koşullar değişir. | Tek bir serbest/kısıtlı etiketi bilgi kaybettirir. | Aday-02: İzinleri ve koşulları ayrı göster. |
| FND-003 | SRC-002, SRC-003. Kopyalar ücretle sunulabilir. | Fiyat sınıflandırma ölçütü olamaz. | Aday-03: Ücretli dağıtılan OSS örneğini doğru sınıflandır. |
| FND-004 | SRC-005, SRC-006. Lisans kaydının eksikliği izin kanıtı sağlamaz. | Belirsiz vakalar insan incelemesi gerektirir. | Aday-04: Eksik ve çelişkili kanıtı gerekçesiyle incelemeye yönlendir. |
| FND-005 | SRC-001, SRC-002. Ticari faaliyet ile kaynak sunmadan dağıtım ayrı eylemlerdir. | Ticari kullanım izni dağıtım koşullarını çözmez. | Aday-05: Kullanım ve dağıtım senaryosunu ayrı kaydet. |
| FND-006 | SRC-002. İzin verici ve copyleft lisansların türev dağıtımındaki koşulları değişebilir. | Yükümlülüğün hangi eylemde doğduğu önemlidir. | Aday-06: Yükümlülüğü ilgili lisans ve tetikleyici eylemle göster. |
| FND-007 | SRC-002, SRC-003. OSS ve özgür yazılım büyük ölçüde örtüşür. | Terminoloji iki ayrı bağımlılık sınıfı izlenimi verebilir. | Aday-07: Raporda kullanılan sınıflandırmanın tanımını belirt. |
| FND-008 | SRC-001 ve proje çıkarımı. OSI ölçütleri kurumun dağıtım politikasını değerlendirmez. | Aynı lisans farklı senaryolarda farklı iç kararlar alabilir. | Aday-08: Politika kararını lisans bulgusundan ayrı gerekçelendir. |

### Kavramsal karar akışı

Araştırma modeli inceleme içindir. Nihai algoritma ve mimari tasarım ileride kararlaştırılacaktır.

```mermaid
flowchart TD
    A[Bağımlılık tespiti] --> B{Lisans bilgisi var mı?}
    B -->|Evet| C{Lisans doğrulandı mı?}
    B -->|Hayır| M[Manuel inceleme]
    C -->|Hayır| M
    C -->|Evet| D[Lisans özellikleri]
    D --> E[Kullanım senaryosu]
    E --> F[Politika değerlendirmesi]
    F --> G[Gerekçeli rapor]
    M --> G
```

## Doğrulama kriterleri

On OSI ölçütü, dört özgürlük ve sekiz farklı bulgu belgelenir. Her bulgu kaynak ve adayla ilişkilendirilir. Eksik veya doğrulanamayan bilgi incelemeye gider.

## Sınırlılıklar

Çalışma temel kavramlarla sınırlıdır. Ayrıntılı uyumluluk kuralları, SPDX eşleştirme yöntemi, kurum politikaları ve uygulamanın destekleyeceği senaryolar açıktır. Lisans açıklamaları genel teknik değerlendirmelerdir, kesin hukuki görüş içermez.

## Kaynakça

Erişim kontrolü 2026-12-13 tarihinde yapıldı.

- SRC-001 [OSI — The Open Source Definition](https://opensource.org/osd) — sayfa incelendi.
- SRC-002 [OSI — Frequently Answered Questions](https://opensource.org/faq) — sayfa incelendi.
- SRC-003 [FSF — About](https://www.fsf.org/about/) — sayfa incelendi.
- SRC-004 [GNU — The Free Software Definition](https://www.gnu.org/philosophy/free-sw.html) — doğrudan erişilemedi. Dört özgürlük SRC-008 üzerinden doğrulandı.
- SRC-005 [Choose a License — No License](https://choosealicense.com/no-license/) — [yönlendirme hedefi](https://choosealicense.com/no-permission/) incelendi.
- SRC-006 [GitHub Docs — Licensing a repository](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository) — sayfa incelendi.
- SRC-007 [FSF — Your digital life isn’t yours](https://www.fsf.org/blogs/community/your-digital-life-is-not-yours) — doğrudan açılamadı, arama dizinindeki özet görüldü.
- SRC-008 [FSF — The Four Freedoms](https://static.fsf.org/nosvn/posters/handout-four-freedoms.pdf) — kurumsal belgenin dizinlenmiş metni incelendi.

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik |
|---|---|---|
| 0.1 | 2026-12-13 | RES-001 ilk araştırma metni kullanıcı incelemesine hazırlandı. |
