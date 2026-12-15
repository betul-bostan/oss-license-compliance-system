# Fonksiyonel gereksinimler

| Alan | Değer |
|---|---|
| Doküman kimliği | REQ-003 |
| Başlık | Fonksiyonel gereksinimler |
| Sürüm | 0.2 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

## Amaç

Onaylı MVP davranışlarını en küçük gözlenebilir işlevler halinde tanımlamak ve doğrulama yaklaşımını kaydetmek.

## Kapsam

Statik npm girdi analizi, registry, SPDX, lisans bilgi tabanı, kural ve kurum politikası, AI açıklaması, Türkçe arayüz, rapor ve geçmiş. Ayrıntılı NFR, AI gereksinimleri, kullanım senaryoları ve nihai kabul kriterleri bu belgenin kapsamı dışındadır.

## Girdiler

Onaylı SCP-009, SCP-006, REQ-001, REQ-002, ADR-001–ADR-003 ve mevcut RES/BEN kayıtları.

## Yöntem

Her FR bir işlev veya tek hata/kapsam yolunu tanımlar. Doğrulama sütunu ileride gözlenecek davranışı belirtir. **MVP zorunlu**, onaylı çekirdeği ve gerekli hata yollarını gösterir. FR-030’da canlı entegrasyon teslimde zorunludur. Belirli bir sağlayıcıya çağrı ADR-003 koşullarına bağlıdır.

## Bulgular veya teknik açıklama

### Girdi ve envanter

| Kimlik | Gereksinim | Kaynak | Gerekçe | Öncelik | Doğrulama yaklaşımı |
|---|---|---|---|---|---|
| FR-001 | **Girdi doğrulama.** Sistem, ayrıştırılamayan JSON’u veya npm şemasına uymayan dosyayı dosya bazında gerekçeli hata ile işaretlemelidir. Kullanılabilir girdi kalmazsa analiz başlatılmamalıdır. | ADR-001, Aday-04, RSK-011 | Hatalı dosyayı sessizce işlemek eksik envanteri geçerli gösterebilir. | MVP zorunlu | Bozuk JSON ve yanlış alan tipi örneklerinin dosya hata sonucunu karşılaştır. |
| FR-002 | **Kilit sürümü.** Sistem, `lockfileVersion` 2 veya 3 ve geçerli `packages` nesnesi olan kök `package-lock.json` dosyasından kilit envanteri çıkarmalıdır. | ADR-001, Aday-01, RSK-012 | İki onaylı biçim sürümü aynı ana yapıyı taşır. | MVP zorunlu | Aynı ağacın v2/v3 örneklerinin konum ve sürüm envanterlerini karşılaştır. |
| FR-003 | **Kilit dosyası hatası.** Sistem, bozuk, desteklenmeyen veya sürümü bilinmeyen kilit dosyasını dışlayarak geçerli manifest varsa manifest-only analiz yapmalı, kullanılabilir başka girdi yoksa analizi reddetmelidir. | ADR-001, Aday-04, RSK-012 | Desteklenmeyen biçimden kesin sürüm üretmek yanlış yönlendirir. | MVP zorunlu | v1, eksik sürüm ve bozuk kilidi geçerli manifestli ve manifestsiz vakalarda dene. |
| FR-004 | **Girdi uyuşmazlığı.** Sistem, karşılaştırılabilir kök veya bağımlılık beyanı uyuşmazlığı olan dosyaları tek çözülmüş envanter olarak birleştirmemelidir. | ADR-001, Aday-04 | Farklı revizyonlardan gelen kanıt sürümü bozabilir. | MVP zorunlu | Adı eşit ama kök bağımlılık beyanı farklı iki dosyayı ver. Uyuşmazlık ile birleşmemiş çıktı bekle. |
| FR-005 | **Yalnız lockfile.** Sistem, geçerli kök kaydı olan desteklenen kilit dosyası tek başına verildiğinde kapsamı sınırlı kilit envanteri sunmalıdır. | ADR-001, Aday-07 | Manifest uyumu kontrol edilemese de mevcut kilit bilgisi kullanılabilir. | MVP zorunlu | Manifest vermeden geçerli v3 kilidi yükle. Envanter ve manifest uyumu doğrulanmadı kaydı bekle. |
| FR-006 | **Manifest bildirimi.** Sistem, tek başına geçerli `package.json` girdisinde doğrudan bağımlılık beyanı ve ham sürüm belirtecini göstermeli, kurulu sürüm ve dolaylı kapsamı doğrulanmamış olarak işaretlemelidir. | ADR-001, Aday-01, Aday-07 | Aralık, etiket ve tam görünümlü ifade bir kurulumun kanıtı değildir. | MVP zorunlu | Aralık, etiket ve kesin görünümlü sürüm içeren örneklerin her birinde beyanı koru. Kurulu sürüm çıkarılmamalı. |
| FR-007 | **Statik işleme.** Sistem, yüklenen dosyalardaki komut, betik veya bağımlılıkları çalıştırmadan girdiyi veri olarak incelemelidir. | ADR-001, RSK-011 | MVP statik kanıta dayanır. | MVP zorunlu | Zararsız işaretli betik ve dış URL içeren fikstürde komut, yükleme veya URL takip çağrısının yapılmadığını denetle. |
| FR-008 | **Paket kimliği.** Sistem, analizde aynı adlı kayıtları sürüm ve bulunabiliyorsa paket konumuyla ayırt etmelidir. | ADR-001, Aday-01, RES-007 | Bir ağacın farklı dallarında aynı adın farklı sürümleri yer alabilir. | MVP zorunlu | Aynı paketin iki sürümü ve ayrı konumu için ayrı kayıt bekle. |
| FR-009 | **Bağımlılık rolü.** Sistem, kaynakta belirlenebilen doğrudan veya dolaylı rolü ve dev, optional veya peer işaretlerini envanterde korumalıdır. | ADR-001, Aday-07, RES-007 | Rol ve kapsam analizin hangi bileşene dayandığını gösterir. | MVP zorunlu | Karma bağımlılık fikstüründe belirlenebilen rollerin kaynakla eşleştiğini gözle. |
| FR-010 | **İlişki kapsamı.** Sistem, dosya kanıtıyla doğrulanan bağımlılık ilişkilerini göstermeli ve çözümlenemeyen ilişkileri kapsama boşluğu olarak bildirmelidir. | ADR-001, Aday-04, RES-007 | Kenarın eksikliği, paketin envanterden düşürülmesi veya tam grafik iddiası anlamına gelmemeli. | MVP zorunlu | Bir eksik kenarlı kilit örneğinde paket kaydının korunduğunu ve kenarın uydurulmadığını denetle. |
| FR-011 | **Desteklenmeyen kaynak.** Sistem, tanıyabildiği özel registry, Git, yerel yol veya workspace kaynaklarını desteklenmiyor veya çözümlenmemiş olarak göstermelidir. | ADR-001, SCP-009, RSK-010 | Kaynağı bilinmeyen bileşen genel npm paketiyle karıştırılabilir. | MVP zorunlu | Örnek özel kaynakların çözülmüş genel npm paketi sayılmadığını denetle. |

### Registry ve lisans kanıtı

| Kimlik | Gereksinim | Kaynak | Gerekçe | Öncelik | Doğrulama yaklaşımı |
|---|---|---|---|---|---|
| FR-012 | **Sürüm eşleşmesi.** Sistem, registry zenginleştirmesi istendiğinde yalnız genel npm kaynağı doğrulanan ve tam sürümü bilinen paket için ilgili sürüm metadata nesnesini kullanmalıdır. | ADR-001, Aday-01, RSK-010 | Üst düzey veya latest beyanı başka sürüme ait olabilir. | MVP zorunlu | Sahte kayıt servisinde latest ve hedef sürüm farklı lisans versin. Özel veya aralıklı girdide istek oluşturulmamalı. |
| FR-013 | **Registry kesintisi.** Sistem, registry erişilemez veya sürüm metadata’sı eksik olduğunda dosyadan çıkarılan envanteri gerekçeli kısmi sonuç olarak korumalıdır. | ADR-001, Aday-04, RSK-004 | Ağ erişimi, statik raporun ön koşulu değildir. | MVP zorunlu | Sahte zaman aşımı ve bulunamadı cevaplarını ayrı gerekçelerle sınayıp statik envanteri karşılaştır. |
| FR-014 | **Kanıt çelişkisi.** Sistem, çelişen dosya ve registry lisans beyanlarını birlikte gösterip inceleme gerektirdiğini belirtmelidir. | ADR-001, Aday-04, Aday-09, RSK-001 | Çelişkinin sessiz giderilmesi kaynak dayanağını kaybettirir. | MVP zorunlu | Farklı iki lisans beyanının ham değer ve kaynaklarıyla görünmesini denetle. |
| FR-015 | **Kanıt kökeni.** Sistem, paket lisans beyanını ham değeri, kaynak türü, bilinen sürümü ve gözlem kaydıyla ilişkilendirmelidir. | Aday-01, Aday-09, BEN-003 | Sürüm ve kaynak izlenebilirliği tekrar incelemeyi sağlar. | MVP zorunlu | Lockfile ve sahte registry örneklerinde köken alanlarını karşılaştır. |
| FR-016 | **SPDX normalizasyonu.** Sistem, tanımlanabilen lisans bildirimini kullanılan SPDX liste sürümüne göre normalleştirmelidir. | Aday-07, Aday-09, RES-005 | Beyanlar ortak kimliklerle denetlenebilir. | MVP zorunlu | Sürümlü eşleme tablosuyla tanınan kimlik ve eski eşdeğer gösterimi karşılaştır. |
| FR-017 | **SPDX ayrıştırma.** Sistem, geçerli SPDX ifadesindeki `AND`, `OR`, `WITH` ve parantez bağlarını koruyan yapıyı çıkarmalıdır. | Aday-10, RES-005 | Eşleme mantığı doğru bileşime ve istisna kapsamına bağlıdır. | MVP zorunlu | Bileşik ve parantezli ifadeyi beklenen ağaçla, geçersiz ifadeyi sözdizimi hatasıyla karşılaştır. |
| FR-018 | **Çözülemeyen lisans.** Sistem, eksik, belirsiz, geçersiz veya bilgi tabanında desteklenmeyen lisans beyanlarını ayırt edilebilir inceleme gerekçeleriyle bildirmelidir. | Aday-04, Aday-07, RSK-001 | Bunların hiçbiri doğrulanmış lisans kanıtı sağlamaz. | MVP zorunlu | Eksik değer, `GNU GPL`, hatalı ifade ve kapsam dışı geçerli kimliği ayrı sınayıp uydurma eşleme olmadığını denetle. |
| FR-019 | **Lisans bilgi tabanı.** Sistem, kapsanan lisansın kimlik ve sürümüne göre resmî dayanak maddesine bağlı izin, şart ve yükümlülük kayıtlarını ayrı alanlarda sunmalıdır. | Aday-02, Aday-09, Aday-11, SCP-006 | Hak, şart ve yükümlülük yorumları birbirinin yerine kullanılmaz. | MVP zorunlu | İki lisans sürümü için ayrı kayıtları ve resmî madde bağlantılarını incele. |
| FR-020 | **Ücretli OSS.** Sistem, belirlenebilen lisans sınıfını yazılımın ücretli dağıtılması olgusundan bağımsız olarak göstermelidir. | Aday-03, FND-003, SCP-006 | Ücret tek başına lisansın açık kaynak niteliğini belirlemez. | MVP zorunlu | Aynı doğrulanmış lisansın ücret bilgisi farklı iki örneğinde aynı lisans sınıfı bekle. |

### Kurallar ve politika

| Kimlik | Gereksinim | Kaynak | Gerekçe | Öncelik | Doğrulama yaklaşımı |
|---|---|---|---|---|---|
| FR-021 | **Kullanım bağlamı.** Sistem, kullanıcının sağladığı desteklenen kullanım ve dağıtım bağlamını ilgili analizle ilişkilendirmelidir. | Aday-05, RES-004, SCP-006 | Yönlü uyumluluk kararı kullanım olgularına bağlıdır. | MVP zorunlu | Aynı paketlerle iki farklı bağlamı analiz girdilerinde ayrı kayıtlı olarak karşılaştır. |
| FR-022 | **Teknik uyumluluk.** Sistem, doğrulanmış lisans kanıtı ve desteklenen bağlam için yönlü kuralı uygulayıp `COMPATIBLE`, `CONDITIONAL`, `INCOMPATIBLE` veya `UNKNOWN` teknik sonucu üretmelidir. | Aday-05, Aday-10, RES-004 | Sonucun yönü, istisna ve dağıtım bağlamıyla değişebilir. | MVP zorunlu | Onaylı referanslarda yön, istisna ve dağıtım bağlamı değişimlerini beklenen teknik etiketle karşılaştır. |
| FR-023 | **Teknik belirsizlik.** Sistem, uygulanabilir kural, gerekli bağlam veya lisans kanıtı eksik ya da çelişkiliyse teknik sonucu `UNKNOWN` olarak bildirmelidir. | Aday-04, Aday-05, RSK-007 | Eksik kanıt güvenli sonuç üretmemelidir. | MVP zorunlu | Bağlamsız ve desteklenmeyen lisans örneklerinde `UNKNOWN` ve nedeni bekle. |
| FR-024 | **Yükümlülük tetikleyicisi.** Sistem, uygulanabilir kuralın belirlediği yükümlülüğü tetikleyici eylem ve dayanak maddesiyle raporlamalıdır. | Aday-06, RES-004 | Yükümlülük kullanım durumuna göre anlaşılmalıdır. | MVP zorunlu | Bağlama göre yükümlülük tetiklenen ve tetiklenmeyen referans örneklerini karşılaştır. |
| FR-025 | **Yerine getirme kanıtı.** Sistem, bir yükümlülük tespit edildiğinde yerine getirme kanıtı yoksa bu durumu doğrulanmadı olarak göstermelidir. | Aday-02, Aday-06, RSK-002 | Yükümlülük tespiti teslim veya ifa kanıtı değildir. | MVP zorunlu | Tetiklenmiş yükümlülük ve eksik teslim kanıtında doğrulanmadı sonucunu denetle. |
| FR-026 | **Kurum politikası.** Sistem, sürümlü temsili kurum politikasıyla `ALLOW`, `DENY` veya `REVIEW` sonucunu ayrı bir kayıt olarak üretmelidir. | Aday-08, RES-006, BEN-001 | Aynı teknik sonuç farklı kurum koşullarına tabi olabilir. | MVP zorunlu | Aynı teknik bulguya iki temsili politika uygula. Teknik kayıt eşit kalmalı. |
| FR-027 | **İncelemeye yönlendirme.** Sistem, güvenli karar için gerekli kanıt veya politika dayanağı eksikse ve doğrulanmış bir yasak uygulanmıyorsa `REVIEW` üretmelidir. | Aday-04, Aday-08, RSK-007 | Eksik kanıtta yanlış güvenli karar riski vardır. | MVP zorunlu | Eksik kanıt vakasında `REVIEW`, bağımsız ve uygulanabilir açık yasak varsa `DENY` bekle. İki durumda da `ALLOW` oluşmamalı. |
| FR-028 | **Karar kökeni.** Sistem, ürettiği teknik ve politika sonuçlarının her birini kendi kural/politika sürümü, gerekçesi ve dayanağıyla ilişkilendirmelidir. | Aday-09, Aday-11, BEN-002 | Sonuçlar ve dayanakları ayrı incelenebilmelidir. | MVP zorunlu | Aynı analizin karar alanlarında sürüm, gerekçe ve kaynak bağlantılarını ayrı doğrula. |

### AI açıklaması

| Kimlik | Gereksinim | Kaynak | Gerekçe | Öncelik | Doğrulama yaklaşımı |
|---|---|---|---|---|---|
| FR-029 | **Madde erişimi.** Sistem, AI açıklaması için resmî pasajı SPDX kimliği, lisans sürümü ve madde kimliğiyle getirmelidir. | ADR-003, Aday-09, Aday-11 | Benzer isim veya başka sürüm hukuki dayanak yerine geçmez. | MVP zorunlu | Doğru ve yanlış sürümlü kayıtları birlikte ver. Sadece eşleşen maddeyi bekle. |
| FR-030 | **Canlı açıklama entegrasyonu.** Sistem, canlı kullanım koşulları doğrulandığında etkin AI sağlayıcısına yalnız onaylı asgari teknik özet ve doğrulanabilir kaynak pasajlarıyla Türkçe açıklama isteği göndermelidir. | CR-001, ADR-003, RSK-005, RSK-010, AI-R-001, AI-R-002 | Canlı yetenek teslim hedefidir. Sağlayıcının erişim, maliyet ve model koşulları doğrulanmadan veri aktarımı açılmaz. | MVP zorunlu, çağrı koşullu | Sahte sağlayıcıyla koşul ve izinli alanları denetle. Teslimde koşulları doğrulanmış sağlayıcı üzerinden canlı uçtan uca açıklamayı ayrıca göster. |
| FR-031 | **Yayın doğrulaması.** Sistem, yalnız çıktı şeması ve getirilen kanıtla atıf/iddia desteği doğrulanmış AI açıklamalarını yayımlamalıdır. | ADR-003, Aday-11, RSK-006 | Biçimsel geçerlilik, kaynak doğruluğunu tek başına göstermez. | MVP zorunlu | Bozuk şema, yanlış madde ve desteklenmeyen iddia için yayın reddi gözle. |
| FR-032 | **Karar bütünlüğü.** Sistem, AI çıktısının kayıtlı teknik uyumluluk veya kurum politikası sonucunu değiştirmesini engellemelidir. | CR-001, ADR-003, Aday-08, RSK-007 | Karar yetkisi kural ve politika katmanlarındadır. | MVP zorunlu | Yapay model cevabına farklı karar etiketi ekle. Önceki iki deterministik kararın değişmediğini doğrula. |
| FR-033 | **AI kesintisi.** Sistem, AI erişimi, kaynak veya doğrulama yetersiz olduğunda deterministik raporu erişilebilir tutup açıklamanın oluşmama gerekçesini göstermelidir. | ADR-003, RSK-004, RSK-006 | Açıklamanın yokluğu temel analiz sonucunu kaybettirmemelidir. | MVP zorunlu | Sahte kesinti, erişim kapalı ve kanıt hatası vakalarında raporun korunduğunu ve başka sağlayıcıya geçilmediğini denetle. |

### Arayüz, rapor ve geçmiş

| Kimlik | Gereksinim | Kaynak | Gerekçe | Öncelik | Doğrulama yaklaşımı |
|---|---|---|---|---|---|
| FR-034 | **Türkçe girdi akışı.** Sistem, desteklenen npm dosyalarının gönderilmesi ve dosya durumunun okunması için Türkçe bir web görünümü sağlamalıdır. | SCP-006, REQ-001, BEN-006 | Birincil kullanıcı analiz kapsamı ve girdi hatasını anlamalıdır. | MVP zorunlu | Geçerli ve hatalı dosyayı gönder. Ekranda Türkçe sonuç veya dosya nedeni görünmeli. |
| FR-035 | **Ayrı bulgu görünümü.** Sistem, paket kapsamı, teknik sonuç, kurum kararı, varsa AI açıklaması ve inceleme durumunu Türkçe arayüzde ayrı göstermelidir. | Aday-07, Aday-08, Aday-11, BEN-006 | Belirsizlik ve sonuç türleri kullanıcı tarafından ayırt edilmelidir. | MVP zorunlu | Bir `UNKNOWN` / `REVIEW` ve AI kesintisi vakasında her sonucu kendi alanında bul. |
| FR-036 | **Analiz raporu.** Sistem, analiz kimliği, girdi kapsamı, paket ve lisans kanıtı, ayrı kararlar, kural/veri sürümleri ve eksik veri gerekçesini okunabilir bir raporda göstermelidir. | SCP-006, Aday-09, Aday-11 | Gerekçenin inceleme ve akademik gösterimde yeniden takip edilebilmesi gerekir. | MVP zorunlu | Kısmi bir analiz raporunun alanlarını alttaki kayıtlarla karşılaştır. |
| FR-037 | **Geçmiş kaydı.** Sistem, üretilen analizi benzersiz kimliği, zamanı ve o sıradaki sonuçlarıyla geçmişe kaydetmelidir. | SCP-006, Aday-09, ADR-002 | Eski kararın bağlamı ve kanıtı izlenebilmelidir. | MVP zorunlu | İki analiz için ayrı kimlik ve zamanla sonuçların kaydedildiğini doğrula. |
| FR-038 | **Geçmiş listesi.** Sistem, geçmiş analiz kayıtlarının kimlik ve zamanını Türkçe listede göstermelidir. | SCP-006, REQ-001 | Kullanıcı önceki analizi bulabilmelidir. | MVP zorunlu | Kaydedilmiş iki analizin listede ayrı tanınabildiğini denetle. |
| FR-039 | **Kaydı yeniden açma.** Sistem, kullanıcı geçmişten bir analiz seçtiğinde kayıtlı kanıt ve karar sürümleriyle ilgili raporu açmalıdır. | SCP-006, Aday-09, Aday-11 | Güncel politika eski analizin dayanağını değiştirmemelidir. | MVP zorunlu | Politika sürümü değiştikten sonra eski kaydı aç. Önceki dayanak ve etiketler korunmalı. |

Teknik uyumluluk, kurum politikası ve AI açıklaması birbirinden bağımsız alanlar olarak raporlanır. Canlı sağlayıcı erişimi ve maliyet doğrulaması gelene kadar AI davranışlarının planlanan kontrolleri sabit veri veya sahte sağlayıcıyla yürütülebilir. Bu belgede bu kontroller yürütülmedi.

## Çıktılar

Beş işlev grubunda 39 FR. Canlı AI entegrasyonu zorunlu teslim davranışıdır. FR-030 çağrıyı ADR-003 koşullarına bağlar. [REQ-005](ai-requirements.md).

## İlgili gereksinimler ve kararlar

Aday-01–Aday-11 ve araştırma bağlantıları [REQ-002](requirements-derivation.md) belgesindedir. ADR-001 ve ADR-002 onaylandı. ADR-003 koşullu onaylandı.

## Doğrulama kriterleri

Her FR kimliği benzersiz, açıklaması gözlenebilir, kaynağı, gerekçesi ve önceliği açık olmalı. Eksik/veri hatası, lisans belirsizliği ve AI kesintisi doğrulama yaklaşımlarında yer almalı.

## Sınırlılıklar

Gereksinimler incelemeye hazırdır. Testler, model deneyi ve çalışma zamanı doğrulamaları henüz yürütülmedi. İlk lisans/politika kümesi, arayüz ayrıntıları ve kabul eşikleri ilgili sonraki görevlerde tanımlanacaktır.

## Kaynakça

| Kimlik | Kaynak | Kapsam |
|---|---|---|
| SCP-009 | [Onaylı taban çizgisi](scope-and-technology-baseline.md) | MVP sınırı ve karar durumları |
| SCP-006 | [MVP kapsamı](mvp-scope-definition.md) | İşlevler ve öncelik |
| REQ-001 | [Paydaş ve kullanıcı analizi](stakeholder-and-user-analysis.md) | Birincil kullanım akışı |
| REQ-002 | [Gereksinim türetme](requirements-derivation.md) | Bulgular, aday ve riskler |
| RES-004 | [Teknik ve politika kural kavramı](../01-domain-research/compatibility-rules-concept.md) | Karar ve belirsizlik |
| RES-005 | [Lisans normalizasyonu](../01-domain-research/license-normalization-concept.md) | SPDX ve kanıt |
| RES-006 | [Yönetişim akışı](../01-domain-research/governance-workflow-concept.md) | Politika ve inceleme |
| RES-007 | [Bağımlılık analizi](../01-domain-research/dependency-analysis-concept.md) | Envanter kapsamı |
| ADR | [Mimari karar kayıtları](../adr/README.md) | ADR-001–ADR-003 |
| BEN-006 | [Benchmark değerlendirmesi](../02-benchmark/benchmark-analysis-report.md) | Araç bulguları ve proje etkisi |
| SCP-007 | [Risk kaydı](risk-register.md) | RSK-001–RSK-013 |
| CR-001 | [Akademik AI beklentisi](../00-project-management/change-requests/CR-001-ai-integration.md) | Açıklama ve karar sınırı |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Yazar / görev |
|---|---|---|---|
| 0.1 | 2026-12-15 | İlk belge incelemeye sunuldu. | REQ-003 |
| 0.2 | 2026-12-15 | FR-030’da zorunlu teslim yeteneği ve koşullu çağrı açıklandı. FR kimlikleri korundu. | REQ-005 |
