# Problem tanımı ve hedef kullanıcılar

| Alan | Değer |
|---|---|
| Doküman kimliği | SCP-001 |
| Başlık | Problem tanımı ve hedef kullanıcılar |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-14 |
| Güncellenme tarihi | 2026-12-14 |

## Amaç

Açık Kaynak Lisans Uyumluluk Analiz Sistemi’nin çözeceği problemi ve yazılım geliştiricilerin hangi kararlarını destekleyeceğini tanımlamak.

## Kapsam

Birincil ve ikincil kullanıcılar, ihtiyaçlar, önerilen çözüm ve gözlenebilir başarı beklentileri ele alınır. Roller, arayüz ve kesin kabul ölçütleri sonraki kapsam ve gereksinim onaylarına bağlıdır.

## Girdiler

Proje tanımlama belgesi, CR-001, alan araştırması ve Aşama 02 doküman temelli benchmark raporu.

## Yöntem

Araştırma ve benchmark bulgularından bağımlılık ekleme ve inceleme senaryoları çıkarıldı. Kullanıcı ihtiyaçları proje hipotezi olarak yazıldı. Görüşme veya gözlem yapılmadı.

## Bulgular veya teknik açıklama

### Problem ve mevcut ihtiyaç

Geliştirici bağımlılık eklerken lisans verisi manifest, kilit dosyası, paket kayıt servisi ve dağıtılan kaynak arasında dağılabilir. Manifestteki sürüm aralığı kesin kurulu sürümü göstermez. Dolaylı bağımlılıklar yalnız manifestten güvenilir biçimde çıkarılamaz. Paket lisans bildirimi eksik, belirsiz veya farklı kaynaklarla çelişkili olabilir. Bir lisansın tespiti, dağıtım bağlamında uyumluluk değerlendirmesi ve kurum politikası ayrı sorulara yanıt verir. Kullanıcının hangi paketin hangi sürümü için hangi kanıta dayanıldığını ve hangi sonucun inceleme gerektirdiğini görmesi gerekir. [RES-007](../01-domain-research/sca-and-sbom.md), [RES-009](../01-domain-research/domain-research-report.md) ve [BEN-006](../02-benchmark/benchmark-analysis-report.md).

### Önerilen çözüm ve proje amacı

Geliştirici bir bağımlılık tanımı yükler. Sistem girdi kapsamını ve sürümün nasıl belirlendiğini gösterir. Elde edilebilen lisans bildirimini ham biçimi, paket sürümü ve kaynak bilgisiyle saklar, tanınan ifadeyi SPDX biçiminde sunar ve incelenmesi gereken belirsizlikleri raporlar. Bağlam yeterliyse teknik uyumluluk bulguları gösterilebilir. Kurum politikası sonucu ayrı değerlendirilir. CR-001 için aday AI işlevi, doğrulanmış kaynak maddesiyle bulguyu Türkçe açıklamaktır. Model çıktısı teknik kararı değiştiremez. Sistem **karar destek aracıdır**. Kesin hukuki karar, sertifikasyon veya yükümlülüğün fiilen yerine getirildiğine dair teyit vermez.

### Hedef kullanıcılar

| Kullanıcı | Karar anı | Beklenen bilgi |
|---|---|---|
| Yazılım geliştiricileri · birincil | Bağımlılık eklemeden, sürüm yükseltmeden veya dağıtımdan önce | Paket ve sürüm, kanıt kaynağı, analiz kapsamı, risk gerekçesi ve gerektiğinde inceleme yolu. |
| Ekip liderleri · ikincil | Kod incelemesi ve yayın hazırlığı | Açık risklerin özeti, hangi bulguların hangi kanıta dayandığı ve inceleme gerektiren paketler. |
| OSS Governance ekipleri · ikincil | Kurum politikası ve uyumluluk incelemesi | Lisans kanıtı, politika sonucunun bağımsız kaydı ve karar dayanağı. |
| Araştırmacılar · ikincil | Analiz yöntemini ve sonuçların tekrarlanabilirliğini değerlendirirken | Girdi türü, sürümlü veri ve kurallar, yöntem, eksik veri davranışı ve doğrulanmış test kayıtları. |

### Başarı beklentileri

| Beklenti | İleride aranacak kanıt |
|---|---|
| Kapsam ve sürüm anlaşılır | Geliştirici, örnek raporda beyan edilen aralığı kilitlenmiş sürümden ve doğrudan bağımlılığı çözülebilen dolaylı bağımlılıktan ayırt edebilir. |
| Lisans kanıtı izlenebilir | Örnek bir lisans bulgusu paket, sürüm, ham ifade ve kanıt kaynağına geri izlenebilir. Eksik veya çelişkili kanıt incelemeye gider. |
| Karar katmanları anlaşılır | Teknik sonuç, varsa kurum politikası ve insan inceleme ihtiyacı ayrı tanımlanır. AI açıklamasından kaynak maddesine ulaşılır ve doğrulanmış teknik karar değişmez. |
| Akademik teslim gösterilebilir | Onaylanan MVP senaryosu ve AI işlevi gösterilir. Testler kanıtlarıyla sunulur. Kullanılan teknolojilerin çalışma mantığı 10–15 dakikalık sunumda açıklanır. |

## Çıktılar

Problem tanımı, dört kullanıcı grubu, önerilen karar destek akışı ve dört başarı beklentisi.

## İlgili gereksinimler ve kararlar

Aday-01 sürüme bağlı lisans kanıtı, Aday-04 belirsizlikte inceleme, Aday-05 kullanım bağlamı, Aday-08 teknik/politika ayrımı, Aday-09 ham ifade ve Aday-11 kaynak izlenebilirliği. Gereksinimlerin son kapsamı SCP-009’da onaya sunulacaktır.

## Doğrulama kriterleri

Her kullanıcı grubu için rol, karar anı ve bilgi ihtiyacı bulunmalı. Beklenen sonuçlar gözlenebilir olmalı. Hukuki sınır, politika ayrımı ve AI’nin açıklama rolü açık olmalı.

## Sınırlılıklar

Kullanıcı grupları paydaş görüşmeleriyle doğrulanmadı. Başarı eşikleri ve erişilebilirlik ölçümleri belirlenmedi. Benchmark doküman temellidir.

## Kaynakça

| Kimlik | Kaynak | Sürüm veya kapsam | Kontrol tarihi |
|---|---|---|---|
| PM-CHR-001 | [Proje tanımlama belgesi](../00-project-management/project-charter.md) | Akademik hedef ve teslim | 2026-12-14 |
| CR-001 | [AI kapsam değişikliği](../00-project-management/change-requests/CR-001-ai-integration.md) | AI ve sunum beklentileri | 2026-12-14 |
| RES-007 | [SCA ve SBOM](../01-domain-research/sca-and-sbom.md) | Manifest, kilit dosyası ve kanıt | 2026-12-14 |
| RES-009 | [Alan araştırması](../01-domain-research/domain-research-report.md) | Bulgular ve adaylar | 2026-12-14 |
| BEN-006 | [Benchmark raporu](../02-benchmark/benchmark-analysis-report.md) | Doküman temelli bulgular | 2026-12-14 |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Yazar / görev |
|---|---|---|---|
| 0.1 | 2026-12-14 | İlk belge incelemeye hazırlandı. | SCP-001 |
