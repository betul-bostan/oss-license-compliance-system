# Gereksinimlerin türetilmesi

| Alan | Değer |
|---|---|
| Doküman kimliği | REQ-002 |
| Başlık | Gereksinimlerin türetilmesi |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

## Amaç

İlk fonksiyonel gereksinimlerin araştırma, benchmark, onay ve MVP kaynaklarını izlenebilir biçimde kaydetmek.

## Kapsam

FND-001–FND-073, Aday-01–Aday-11, BEN-001–BEN-006, ADR-001–ADR-003, RSK-001–RSK-013 ve onaylanan MVP. Ayrıntılı NFR, AI gereksinimleri, kullanım senaryoları ve nihai kabul kriterleri sonraki görevlerin girdisidir.

## Girdiler

RES-009 ters dizini ve bulgu aileleri, BEN-006 sentezi, SCP-006, SCP-007, onaylı SCP-009 ve REQ-001.

## Yöntem

Araştırmadaki kimlik ve aday ilişkileri aynen yeniden kullanıldı. Bir ürün davranışı yalnızca onaylı MVP’ye karşılık geliyorsa FR’ye dönüştürüldü. Örtüşen adaylar aynı FR’ye bağlanabilir. Kanıt türü veya çıkış farklıysa ayrı kabul gözlemi korunur.

## Bulgular veya teknik açıklama

### Araştırmadan ilk fonksiyonel gereksinimlere

Aşağıdaki araştırma kimlikleri, RES-009’un aday ters dizininden taşınmıştır. Bulgu metni ve asıl kaynaklar ilgili araştırma dosyalarında kalır. Şekil ve deney gibi bağlam kanıtları ayrı ürün gereksinimine zorlanmadı.

| Aday | Mevcut bulgu izi | Fonksiyonel karşılık | Türetme gerekçesi |
|---|---|---|---|
| Aday-01 | FND-001, FND-009, FND-035, FND-037, FND-043, FND-045, FND-048, FND-050, FND-057, FND-059, FND-061, FND-069 | FR-002, FR-006, FR-008, FR-012, FR-015 | Kilitlenmiş sürüm ve aynı sürüme ait lisans beyanı ayrı doğrulanır. |
| Aday-02 | FND-002, FND-018, FND-020, FND-025, FND-027, FND-031, FND-039, FND-041, FND-052, FND-062 | FR-019, FR-025 | Hak, şart ve yükümlülük ayrı alanlarda tutulur. Bir yükümlülüğün uygulandığı varsayılmaz. |
| Aday-03 | FND-003 | FR-020 | Lisans sınıflandırması, ücret olgusundan bağımsız kalır. Fiyat izleme talebi türetilmedi. |
| Aday-04 | FND-004, FND-016, FND-023, FND-032, FND-035, FND-042–FND-044, FND-050, FND-053, FND-058–FND-059, FND-061, FND-063–FND-064, FND-067–FND-068, FND-071 | FR-001, FR-003–FR-004, FR-010, FR-013–FR-014, FR-018, FR-023, FR-027 | Eksiklik nedenleri girdi, lisans, kural ve politika sınırında ayrı işlenir. |
| Aday-05 | FND-005, FND-013, FND-019, FND-023, FND-028–FND-029, FND-035, FND-039, FND-044, FND-047–FND-048, FND-051, FND-058 | FR-021–FR-023 | Yön ve kullanım/dağıtım olguları teknik kararın girdisidir. |
| Aday-06 | FND-006, FND-010, FND-014, FND-018, FND-020–FND-023, FND-025, FND-028–FND-029, FND-031, FND-036, FND-039–FND-041, FND-047, FND-052 | FR-024–FR-025 | Tetikleyici eylem ve yerine getirme ayrı kanıtlardır. |
| Aday-07 | FND-007, FND-017, FND-034, FND-038, FND-055–FND-056, FND-060, FND-070 | FR-005–FR-006, FR-009, FR-016, FR-018, FR-035–FR-036 | Beyan, sınıf ve analiz kapsamı kullanıcıya görünür olmalıdır. |
| Aday-08 | FND-008, FND-024, FND-027, FND-033, FND-038–FND-039, FND-044, FND-049, FND-051, FND-055, FND-063, FND-065, FND-068, FND-071 | FR-022, FR-026–FR-028, FR-032, FR-035 | Teknik ve kurumsal sonuçlar ayrı değerlendirilir. Açıklama karar alanlarına yazamaz. |
| Aday-09 | FND-011–FND-012, FND-025, FND-030, FND-032, FND-035, FND-037, FND-042, FND-045–FND-046, FND-050, FND-054, FND-057, FND-060, FND-062, FND-066, FND-069–FND-070, FND-073 | FR-014–FR-016, FR-019, FR-028–FR-029, FR-036–FR-039 | Ham ifade, kaynak ve sürüm analizin tekrar incelenmesini sağlar. |
| Aday-10 | FND-015, FND-022, FND-030, FND-035, FND-040, FND-042, FND-053, FND-064, FND-067 | FR-017, FR-022 | İstisna ilgili lisans terimine bağlı kalır ve yalnız uygulanabilir bağlamda kullanılır. |
| Aday-11 | FND-026, FND-034, FND-036, FND-043, FND-045–FND-046, FND-051, FND-054, FND-056, FND-059–FND-060, FND-062–FND-070, FND-072–FND-073 | FR-019, FR-028–FR-029, FR-031, FR-035–FR-036, FR-039 | Bulgu ile lisans maddesi arasındaki kaynak zinciri doğrulanır. |

### Bulguların kapsam denetimi

| Araştırma kümesi | Bulgu aralığı | Kullanım |
|---|---|---|
| RES-001–RES-003 | FND-001–FND-026 | Lisans niteliği, kapsam ve sınıflandırma. Bilgi tabanı ve rapor dili. |
| RES-004–RES-006 | FND-027–FND-056 | Yönlü teknik kural, SPDX, lisans kanıtı, politika ve inceleme. Kurumsal sertifikasyon kapsam dışı. |
| RES-007 | FND-057–FND-060 | Envanter ve girdi kanıtı. SBOM biçim karşılaştırması sonraki öncelik. |
| RES-010–RES-013 | FND-061–FND-070 | Kaynaklı açıklama, yapı ve veri sürümü. Model ve dizin seçenekleri ADR-003’e girdi. |
| RES-014 | FND-071–FND-073 | Karar bütünlüğü ve AI riskleri. Nicel ölçüm hedefleri SCP-007’de gelecekteki doğrulamadır. |

### Örtüşme ve olası çakışma

| Adaylar | Çözüm |
|---|---|
| Aday-01 ve Aday-09 | Kesin sürüm koşulu ile kanıtın ham değeri/kökeni birlikte görünür. Birincisi eşlemeyi, ikincisi kaydın tekrar incelenebilmesini belirler. |
| Aday-02 ve Aday-06 | Bilgi tabanındaki lisans öğeleri ile senaryoda tetiklenen yükümlülüğü ayır. Tespit ve yerine getirme kanıtı farklıdır. |
| Aday-04, Aday-05 ve Aday-08 | Eksik bağlam teknik `UNKNOWN` üretebilir. Otomatik `ALLOW` için yeterli politika kanıtı gerekir. Doğrulanmış açık yasak uygulanabiliyorsa politika `DENY` olabilir. |
| Aday-04 ve Aday-11 | Eksik kanıt inceleme kararını tetikler. Kaynak bağlantısı, eksikliğin veya doğrulamanın gerekçesini izlenebilir kılar. |
| Aday-07 ve Aday-10 | SPDX ifadesinin geçerliliği, ilgili lisans ailesi veya istisnanın bağlamsal etkisini otomatik belirlemez. |

### Benchmark, karar ve risk izi

| Dayanak | Fonksiyonel etki |
|---|---|
| BEN-001, BEN-003, BEN-004 ve ADR-001 | Envanter kapsamı, açık sürüm kökeni, registry kanıtı ve statik işleme. FR-001–FR-018. |
| BEN-001, BEN-002 ve ADR-002 | Teknik bulgu ile kurum kararı ayrı tutulur. FR-021–FR-028. Katmanlı teknoloji kararı kendiliğinden yeni kullanıcı özelliği oluşturmaz. |
| BEN-005, BEN-006, CR-001 ve ADR-003 | Kaynak pasajına bağlı açıklama, doğrulama, değişmez teknik karar ve kesinti. FR-029–FR-033. Canlı model, koşullar doğrulandığında etkinleşir. |
| REQ-001, SCP-006 ve BEN-006 | Türkçe akış, kapsam görünümü, rapor ve geçmiş. FR-034–FR-039. |
| RSK-001, RSK-002, RSK-007 | Çelişkili kanıt, hukuki yorum sınırı ve yanlış güvenli karar. FR-014, FR-018, FR-023–FR-028. |
| RSK-004–RSK-006, RSK-009–RSK-012 | Dış servis, veri aktarımı, yanlış AI açıklaması ve sürüm/girdi sınırı. FR-001–FR-003, FR-007, FR-011–FR-013, FR-029–FR-033. Bütçe, performans ve kapasite eşikleri açıktır. |
| RSK-003, RSK-008, RSK-013 | Kapsam, zaman ve öğrenme yükü. Proje yönetimi ve sunum kanıtında izlenir, kullanıcı işlevi olarak çoğaltılmaz. |

### Ayrılan talepler

SBOM, etkileşimli grafik, CI/CD/PR, gelişmiş politika ve embedding SCP-009’daki sonraki önceliklerdir. Diğer ekosistem, v1 ve özel registry/Git/path/workspace çözümlemesi, paket çalıştırma, depo/binary ve zafiyet taraması, sertifikasyon ve kesin hukuki karar kapsam dışıdır. Desteklenmeyen girdinin gerekçesini göstermek MVP davranışıdır.

## Çıktılar

73 bulgu ve 11 aday için kaynak izi, örtüşme kararları ve [39 fonksiyonel gereksinim](functional-requirements.md) için türetme dayanakları.

## İlgili gereksinimler ve kararlar

SCP-009, ADR-001–ADR-003 ve REQ-001–REQ-003. Mevcut kimlikler korunur.

## Doğrulama kriterleri

Aday ve bulgu ilişkileri RES-009 ile eşleşmeli. Her kapsam ailesi kanıta ve FR’ye bağlanmalı. Kapsam dışı ve sonraki öncelikler FR listesine ürün özelliği olarak girmemeli.

## Sınırlılıklar

Kaynaklar önceki araştırma ve doküman temelli benchmark kayıtlarıdır. Çalışma zamanı bulgusu veya yeni kullanıcı görüşmesi elde edilmedi.

## Kaynakça

| Kimlik | Kaynak | Kapsam |
|---|---|---|
| RES-009 | [Bütünleşik araştırma ve ters dizin](../01-domain-research/domain-research-report.md#çıktılar-ve-ilgili-gereksinimler-ve-kararlar) | 73 bulgu ve 11 aday |
| BEN-006 | [Benchmark değerlendirmesi](../02-benchmark/benchmark-analysis-report.md) | BEN-001–BEN-005 sentezi |
| ADR | [Karar kayıtları](../adr/README.md) | Onay ve koşullu onay |
| SCP-006 | [MVP kapsamı](mvp-scope-definition.md) | Ürün özellikleri |
| SCP-009 | [Onaylı taban çizgisi](scope-and-technology-baseline.md) | Kapsam kararı |
| SCP-007 | [Risk kaydı](risk-register.md) | 13 risk |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Yazar / görev |
|---|---|---|---|
| 0.1 | 2026-12-15 | İlk belge incelemeye sunuldu. | REQ-002 |
