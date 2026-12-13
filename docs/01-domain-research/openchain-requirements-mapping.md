# OpenChain Gereklilikleri ve Proje Kapsamı Eşleştirmesi

| Alan | Değer |
|---|---|
| Doküman kimliği | RES-MAP-006 |
| Başlık | OpenChain Gereklilikleri ve Proje Kapsamı Eşleştirmesi |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-13 |
| Güncellenme tarihi | 2026-12-13 |

## Amaç ve kapsam

ISO/IEC 5230:2020 §§3.1–3.6 altındaki tüm gereklilikleri proje özelliği, beklenen doğrulama kanıtı ve sorumluluk sınırıyla ilişkilendirmek. Kapsam sütunu proje önceliği önerir.

## Girdiler ve yöntem

[Ana araştırma ve kaynakça](openchain-and-governance.md#kaynakça), SRC-047 OpenChain 2.1 İngilizce metni, [lisans bilgi tabanı taslağı](license-knowledge-base-concept.md) ve [uyumluluk kuralları](compatibility-rules-concept.md). Madde ve doğrulama materyali kimlikleri SRC-047’den alındı. Kanıt sütununda kurumun sağlaması gereken belge ile uygulamadan beklenen örnek çıktı birlikte gösterilir.

## Bulgular ve teknik açıklama

| Madde | Amaç | Proje özelliği veya temas noktası | Beklenen kanıt | Kapsam önerisi | Sınırlılık |
|---|---|---|---|---|---|
| 3.1.1 | Yazılı politika ve kurum içi duyuru | Analiz raporuna kullanılan politika kimliği ve sürümünü ekleme. | Onaylı politika ve duyurma prosedürü (§§3.1.1.1–2), raporda sürüm referansı. | MVP adayı | Rapordaki sürüm, politikanın onaylandığını veya duyurulduğunu tek başına doğrulamaz. |
| 3.1.2 | Rol, sorumluluk ve yetkinlik | İnceleme kaydına rol referansı eklenebilir. Eğitim ve yetkinlik yönetimi kurumun mevcut süreçlerindedir. | Rol ve sorumluluk listesi, rol yetkinlikleri, kişi bazında değerlendirme kaydı (§§3.1.2.1–3). | Kapsam dışı önerisi | Bir inceleme rolünün atanması, o kişinin yeterliliğini kanıtlamaz. |
| 3.1.3 | Farkındalık | Karar ekranında politika ve sorumluluk bağlantısı verilebilir. Farkındalık ölçümü kurum sürecindedir. | Hedefler, rollerin katkısı ve uygunsuzluğun sonuçlarını kapsayan değerlendirme kaydı (§3.1.3.1). | Kapsam dışı önerisi | Bağlantı erişimi, eğitim veya değerlendirme sonucu değildir. |
| 3.1.4 | Program kapsamı ve sınırı | Raporun ürün sürümü, girdi ve analiz kapsamı alanları. | Kurumun kapsam bildirimi (§3.1.4.1) ve ona bağlanan analiz kaydı. | MVP adayı | Tek manifestin sınırı, kurumsal programın tüm sınırı yerine kullanılamaz. |
| 3.1.5 | Haklar, kısıtlar ve yükümlülüklerin incelenmesi | Lisans kanıtını ilgili madde, kullanım senaryosu ve teknik gerekçeyle raporlama. | Belgelenmiş lisans inceleme prosedürü (§3.1.5.1) ve maddeye bağlı örnek inceleme kaydı. | MVP adayı | Belirsiz veya özel lisans için yetkili inceleme gerekir. |
| 3.2.1 | Dış uyumluluk soruları | Kurumca yayımlanmış iletişim kanalına rapordan referans verilebilir. Başvuru işletimi kurumun sorumluluğundadır. | Kamuya açık iletişim yöntemi ve iç yanıt prosedürü (§§3.2.1.1–2). | Kapsam dışı önerisi | Bir rapor bağlantısı, kanalın etkinliğini ve fiilî yanıtı kanıtlamaz. |
| 3.2.2 | Sorumluluk ve yeterli kaynak | Uygunsuzluk kaydı, sorumlu rol ve düzeltme durumunu izleyen vaka akışı. | Adlandırılmış roller, sağlanan personel/zaman/bütçe, uzmanlık erişimi, görev ve düzeltme prosedürleri (§§3.2.2.1–5). | Gelişmiş özellik adayı | Yönlendirme özelliği kurumun kaynak tahsisini, politika güncellemesini veya hukuki desteği ikame etmez. |
| 3.3.1 | Bileşen envanteri ve yönetimi | Manifestte gözlenen bileşen/sürüm, lisans, kaynak, kapsam ve belirsizlik için envanter görünümü. | Tanımlama, izleme, inceleme, onay ve arşiv prosedürü ile sağlanan sürümün bileşen kayıtları (§§3.3.1.1–2). | MVP adayı | Manifest tek başına transitif, gömülü, kopyalanmış veya derleme sırasında eklenen tüm bileşenleri kapsamayabilir. |
| 3.3.2 | Yaygın lisans kullanım senaryoları | Kaynak/ikili dağıtım, değişiklik, birleşim, lisans çatışması ve atıf koşullarını inceleme alanları. | Kurumun geçerli senaryoları için yazılı işlem prosedürü (§3.3.2.1) ve örnek gerekçeli karar. | Gelişmiş özellik adayı | Örnek liste açık uçludur. Teknik çıktı, fiilî koşulları doğrulayacak kullanım kanıtına bağlıdır. |
| 3.4.1 | Uyumluluk materyallerinin hazırlanması, teslimi ve arşivi | Sürümle ilişkilendirilmiş bildirim, lisans ve kaynak sağlama kontrol listesi, teslim ve arşiv referansları. | Hazırlama ve dağıtım prosedürü, arşiv prosedürü ve uygulandığını gösteren kayıtlar (§§3.4.1.1–2). | Gelişmiş özellik adayı | Analiz raporu gerçek materyal veya teslim kaydı yerine geçmez. Saklama süresi kurum ve lisans koşullarına göre belirlenir. |
| 3.5.1 | Açık kaynak topluluğuna katkı | Kurumun katkı politikasına referans verilebilir. Katkı yetkilendirmesi ayrı süreçtir. | Katkı politikası, uygulama prosedürü ve katılımcılara duyurma prosedürü (§§3.5.1.1–3), madde koşulları uygulanıyorsa. | Kapsam dışı önerisi | Bağımlılık kabul kararı dışarıya kod katkısını yetkilendirmez. |
| 3.6.1 | Programın uygunluk beyanı | Analiz kayıtları kurumun kanıt dosyasına girdi olabilir. | §3.1.4 ile kapsamı belirlenen program için bütün gerekliliklerin karşılandığına ilişkin kurum belgesi (§3.6.1.1). | Kapsam dışı önerisi | Matris veya ürün raporu beyan ve sertifika oluşturmaz. |
| 3.6.2 | Uygunluğun süresi | Doğrulama tarihi ve dönem bilgisi kurum kanıt dosyasından referans alınabilir. | Uygunluğun doğrulanmasından sonraki 18 aylık süre içinde tüm gerekliliklerin karşılandığını teyit eden belge (§3.6.2.1). | Kapsam dışı önerisi | Analiz tarihi, kurumsal doğrulama tarihi yerine kullanılamaz. |

### Kapsam önerileri

- **MVP adayı.** Mevcut manifest analizi, lisans eşleştirme ve raporlama kapsamına analiz sınırı, bileşen kanıtı, politika sürümü ve lisans gerekçesi gibi alanlar eklenmesi değerlendirilebilir.
- **Gelişmiş özellik adayı.** Manuel vaka yönetimi, senaryo bazlı değerlendirme, sürüm kanıtı arşivi ve materyal teslim takibi daha fazla süreç entegrasyonu gerektirir.
- **Kapsam dışı önerisi.** Kurum eğitimleri, yetkinlik değerlendirmesi, kamuya açık sorgu kanalının işletimi, dış katkı yetkilendirmesi, standart uygunluk beyanı ve sertifikasyon kurum süreçleridir. ISO/IEC 18974 güvenlik güvence değerlendirmesi ayrı kapsamdadır.

§3.4.1.2 uyarınca arşiv süresi, son yazılım teklifinden itibaren alan, yargı çevresi veya müşteri sözleşmesine göre makul süre ile lisansın gerektirdiği süre karşılaştırılarak belirlenir ve uzun olan esas alınır. Bu süreyi §3.6.2’deki 18 aylık program doğrulama süresiyle karıştırmamak için gerekçeleri ayrı kaydetmek gerekir. §3.5.1’de katkıyı değerlendiren kuruma yönelik süreç şartı ile katkıya izin verildiğinde listelenen doğrulama materyalleri ayrı okunur.

## Çıktılar ve ilgili gereksinimler ve kararlar

On üç eşleştirme, Aday-01, Aday-04, Aday-05, Aday-06, Aday-07, Aday-08, Aday-09 ve Aday-11 için süreç dayanağı sağlar. Nihai öncelikler gereksinim ve tasarım çalışmalarında değerlendirilecektir.

## Doğrulama kriterleri

Her alt madde için madde kimliği, amaç, proje teması, beklenen kanıt, kapsam ve sınırlılık vardır. Proje adayları ve kurumsal doğrulama materyalleri açıkça ayırt edilebilir.

## Sınırlılıklar

Matris kapsama veya örnek özelliğe bakarak ISO uygunluk yüzdesi hesaplamaz. Kurum programının fiilen işlediği ve gereken kanıtların mevcut olduğu ayrıca değerlendirilir.

## Kaynakça

[SRC-047 ve ilgili kurumsal referanslar](openchain-and-governance.md#kaynakça).

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Görev |
|---|---|---|---|
| 0.1 | 2026-12-13 | Araştırma çıktısı incelemeye sunuldu. | RES-006 |
