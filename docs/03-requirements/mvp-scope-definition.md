# MVP kapsam tanımı

| Alan | Değer |
|---|---|
| Doküman kimliği | SCP-006 |
| Başlık | MVP kapsam tanımı |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-14 |
| Güncellenme tarihi | 2026-12-14 |

## Amaç

Açık Kaynak Lisans Uyumluluk Analiz Sistemi’nin akademik MVP sınırını, önceliklerini ve mevcut gereksinim adaylarıyla bağını tanımlamak.

## Kapsam

npm statik analizi, teknik uyumluluk ve politika karar desteği, kaynak destekli AI açıklaması ve Türkçe kullanıcı akışı. Bu belge kapsam önerisidir. Nihai onay SCP-009’a aittir.

## Girdiler

CR-001, SCP-001–SCP-005, ADR-001–ADR-003, RES-004/005/007/009/012/014 ve BEN-006.

## Yöntem

Birincil kullanıcının dosya yüklemeden rapora kadar tamamlayacağı asgari akıştan yola çıkıldı. Çekirdek işlevler, akademik teslimdeki AI beklentisi ve doğrulama yükü birlikte ele alındı. Öncelik kararları ölçülmüş süre veya performansa dayanmıyor.

## Bulgular veya teknik açıklama

### MVP kapsamı

| İşlev | Önerilen sınır | Gelecekteki kabul kanıtı |
|---|---|---|
| Manifest ve lockfile | Statik `package.json` ve kök `package-lock.json` v2/v3. Yalnız manifestle doğrudan bildirim ve sürüm aralığı, lockfile ile elde edilebilen sürüm, paket konumu ve ilişkiler. | Sabit temsilî v2/v3 girdileri, manifest-only, uyuşmazlık ve desteklenmeyen sürüm vakaları. |
| Bağımlılık ve npm metadata | İsteğe bağlı, genel npm kayıt servisinden tam sürüm eşleşmesi. Paket adı, sürüm kaynağı, rol ve kanıt kökeni tutulur. Aralık veya `latest` çözümlenmiş sürüm kabul edilmez. | Ağ kesintisi, birden çok sürüm, bulunamayan kayıt ve çelişkili metadata örneklerinde kısmi sonuç. |
| SPDX normalizasyonu ve ifade ayrıştırma | Ham bildirim ve kaynağı, ayrıştırma sonucu, SPDX veri sürümü ve normalleştirilmiş ifade saklanır. `AND`, `OR`, `WITH` ve parantez korunur. Belirsiz ya da geçersiz ifade incelemeye bırakılır. | RES-005 test adaylarında basit/bileşik ifadeler, eski kimlikler, istisna, geçersiz ve belirsiz durumlar açıkça ayrılır. |
| Lisans bilgi tabanı | Doğrulanmış ve sınırlı lisans kümesi. Kimlik, lisans sürümü, izin/şart/yükümlülük ve dayanak madde kaydı. Kapsam dışı kimliğe tahmin yapılmaz. | Aynı isimli farklı sürümler, madde ve istisna kapsamı kanıta geri izlenir. |
| Kural tabanlı uyumluluk ve politika | Kapsanan yönlü lisans birleşimleri ve kullanıcı tarafından bildirilen kullanım/dağıtım bağlamı. Teknik sonuç `COMPATIBLE`, `CONDITIONAL`, `INCOMPATIBLE` veya `UNKNOWN`. Ayrı kurum politikası katmanı `ALLOW`, `DENY`, `REVIEW` üretir. | Aynı teknik bulguyla politika sonucu farklılaşabilir. Eksik bağlam kendiliğinden izin sonucu doğurmaz. Tespit edilen yükümlülük, yerine getirildi kanıtı sayılmaz. |
| LLM ve RAG açıklaması | SPDX kimliği, sürüm ve maddeye göre getirilen resmî metinlerle Türkçe gerekçe. Yapılandırılmış çıktı, kapsamlı olmayan kanıtta çekimserlik, kaynak doğrulama. | Yanlış madde veya şema, sağlayıcı kesintisi ve izin yokluğu vakaları. Teknik ve kurum kararlarının aynı kaldığı gösterilir. |
| Türkçe arayüz, rapor ve geçmiş | Dosya yükleme, bulgu ve kanıt görüntüleme, okunabilir analiz raporu ve geçmişte kayıt seçme. Sürümlü kurallar, politikalar, kanıt ve eksik veri gerekçesi rapora yansır. | İlk analiz, kısmi rapor ve geçmiş kaydı aynı vaka setinde tekrar izlenir. |
| Akademik gösterim ve değerlendirme | Çalışan Türkçe akış, AI açıklamasına ait geçerli ve reddedilmiş örnekler, gerçek doğrulama kanıtları ve kullanılan teknolojilerin açıklanacağı sunum. | Tekrarlanabilir senaryolar ve [RES-014](../01-domain-research/ai-evaluation-plan.md) değerlendirme planı. |

### Gelişmiş özellikler ve kapsam dışı işler

| Sınıf | Özellik | Öncelik gerekçesi |
|---|---|---|
| Gelişmiş | SPDX/CycloneDX SBOM çıktısı | Raporlamadan ayrı şema ve ilişki doğrulaması gerektirir. Çekirdek envanter kapsamı doğrulanınca değerlendirilebilir. |
| Gelişmiş | Etkileşimli bağımlılık grafı | Grafik veri kapsamı ve kullanıcı ihtiyacı doğrulanınca görselleştirme eklenebilir. MVP tablo ve raporla karar desteği verir. |
| Gelişmiş | CI/CD ve PR entegrasyonu | Çekirdek analiz ve deterministik API sözleşmesi olgunlaştığında ele alınabilir. |
| Gelişmiş | Gelişmiş politika yönetimi | Rol bazlı politika düzenleme, sürüm onayları, çoklu kurum ve kapsamlı audit trail ek iş akışı gerektirir. MVP’de sürümlü sınırlı bir politika kaydı kullanılır. |
| Gelişmiş | Embedding tabanlı erişim | Yalnız doğrudan kimlik/madde erişiminin ölçülen kapsama açığı varsa adaydır. Vector altyapısı MVP bağımlılığı değildir. |
| Kapsam dışı | Diğer ekosistemler, npm v1 ve özel registry/Git/path/workspace çözümleme | Kaynak davranışı ve test matrisi genişler. MVP bunları tespit edip desteklenmeyen veya çözümlenmemiş olarak gösterebilir. |
| Kapsam dışı | Paket çalıştırma, depo veya binary kaynak taraması, zafiyet taraması, kurumsal sertifikasyon ve kesin hukuki karar | Statik bağımlılık ve lisans karar desteğinin hedefiyle uyumlu değildir. |

### Mevcut 11 adayla izlenebilirlik

| Kimlik | Kapsam ilişkisi |
|---|---|
| Aday-01 | Bileşen ve biliniyorsa kesin sürüm ile paket lisans kanıtı. |
| Aday-02 | Bilgi tabanında izin, yükümlülük ve şart ayrı. |
| Aday-03 | Bilgi tabanı ve arayüz ücretli OSS dağıtımını yalnız ücrete dayanarak açık kaynak dışı sınıflandırmaz. Fiyat takibi kapsam dışı. |
| Aday-04 | Belirsiz ifadeler, eksik sürüm, veri çelişkisi ve geçersiz AI açıklaması için inceleme durumları. |
| Aday-05 | Kullanım ve dağıtım bağlamı kural girdisi. Bağlam eksikse teknik sonuç `UNKNOWN`. |
| Aday-06 | Onaylı kural kümesinde tetikleyici eylem ve yükümlülük. Uygulandığına ilişkin kanıt ayrı. |
| Aday-07 | Lisans sınıfı ve analizin kapsadığı/kapsamadığı alanın arayüzde açıklanması. |
| Aday-08 | Teknik uyumluluk, kurum politikası ve AI açıklaması ayrı. |
| Aday-09 | Ham ifade, metadata kaynağı ve sürümlü SPDX/kanıt kaydı. |
| Aday-10 | SPDX `WITH` istisnasının yalnız bağlı olduğu lisans ifadesinde korunması. |
| Aday-11 | Kural, kaynak madde ve inceleme durumu arasında bağlantı, doğrulanabilen AI atfı. |

### Açık kapsam sınırları

İlk bilgi tabanı lisansları ve çiftleri, desteklenen senaryolar, gerekli rapor alanları, geçmiş saklama süresi, AI bütçe/çağrı sınırı, Türkçe kabul ölçütleri ve yama sürümleri henüz kilitlenmedi. Analiz kapsamı veya AI erişimi yetersizse kullanıcıya hangi bulguların mevcut olduğu, hangi bilginin eksik kaldığı gösterilir.

## Çıktılar

MVP, gelişmiş ve kapsam dışı işlev ayrımı, mevcut 11 adayın karşılığı ve gelecekteki kabul kanıtları.

## İlgili gereksinimler ve kararlar

ADR-001 npm girdisi, ADR-002 yazılım taban çizgisi, ADR-003 AI ve RAG. Aday-01–Aday-11 için nihai gereksinim kimlikleri onaylı kapsam sonrasında belirlenecek. Nihai kapsam onayı SCP-009’a aittir.

## Doğrulama kriterleri

Zorunlu çekirdek işlevlerin her biri için gözlenebilir kanıt, gelişmiş işlevlerden ayrı öncelik ve 11 adayın birer izlenebilir karşılığı bulunmalı. 10–15 dakikalık sunum ve test kanıtları akademik teslim ile ilişkili olmalı.

## Sınırlılıklar

Belge, işlevlerin uygulanmış veya kabul testlerinin geçmiş olduğunu göstermez. Teknik karar desteği ve rapor, kesin hukuki görüş oluşturmaz.

## Kaynakça

| Kimlik | Kaynak | Sürüm veya kapsam | Kontrol tarihi |
|---|---|---|---|
| CR-001 | [AI kapsam değişikliği ve sunum beklentisi](../00-project-management/change-requests/CR-001-ai-integration.md) | Akademik teslim | 2026-12-14 |
| RES-004 | [Uyumluluk kuralları](../01-domain-research/compatibility-rules-concept.md) | Teknik ve politika durumları | 2026-12-14 |
| RES-005 | [Lisans normalizasyonu](../01-domain-research/license-normalization-concept.md) | SPDX aday vakaları | 2026-12-14 |
| RES-009 | [Bütünleşik araştırma ve adaylar](../01-domain-research/domain-research-report.md) | Aday-01–Aday-11 | 2026-12-14 |
| SCP-003 | [Manifest ekosistemi](manifest-ecosystem-selection.md) | npm giriş sınırı | 2026-12-14 |
| SCP-004 | [Yazılım teknoloji seçimi](software-technology-selection.md) | Önerilen teknoloji yığını | 2026-12-14 |
| SCP-005 | [AI ve RAG seçimi](ai-technology-selection.md) | Model, erişim ve doğrulama | 2026-12-14 |
| BEN-006 | [Benchmark değerlendirmesi](../02-benchmark/benchmark-analysis-report.md) | Farklılaşma ve kanıt | 2026-12-14 |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Yazar / görev |
|---|---|---|---|
| 0.1 | 2026-12-14 | İlk belge incelemeye hazırlandı. | SCP-006 |
