# ScanCode Toolkit analizi

| Alan | Değer |
|---|---|
| Doküman kimliği | BEN-003 |
| Başlık | ScanCode Toolkit analizi |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-14 |
| Güncellenme tarihi | 2026-12-14 |

## Amaç

ScanCode Toolkit’in kaynak dosyalarındaki lisans kanıtını ve paket verisini nasıl çıkardığını, kanıtın raporda nasıl izlenebildiğini incelemek.

## Kapsam

Lisans metni ve bildirim eşleştirmesi, arama indeksi, statik dosya taraması, paket ve manifest analizi, rapor biçimleri ve projeye aktarılabilecek yöntemler incelendi.

## Girdiler

ScanCode Toolkit v33.0.0 yayını (kısa commit `f86a744`), resmî depo ve kararlı doküman kanalı ile projenin [lisans normalizasyonu](../01-domain-research/license-normalization-concept.md) ve [bağımlılık analizi](../01-domain-research/dependency-analysis-concept.md). [SRC-132]–[SRC-134].

## Yöntem

Sürüm ve kısa commit resmî yayın sayfasından, lisans ayrımı resmî deponun lisans bölümünden, eşleştirme ve çıktı alanları docs üzerinden kontrol edildi. BEN-006 için [ortak ölçütler](README.md#ortak-ölçütler) kullanıldı. [SRC-132]–[SRC-139].

## Bulgular veya teknik açıklama

### Sürüm, lisans ve mimari

Toolkit genel olarak Apache-2.0 lisanslıdır. Referans veri setlerine CC-BY-4.0, bazı üçüncü taraf ve test bileşenlerine kendi lisansları uygulanır. Python tabanlı araç CLI ve kütüphane olarak kullanılabilir. Eklentiler, dosya hazırlama, tarama ve çıktı aşamalarını genişletir. Lisans eşleştirme, paket ayrıştırma ve çıktı üretimi ayrı işlevlerdir. v33.0.0 notları, lisans verisi/indeksinin ayrı Python paketleri hâlinde dağıtımını ve SPDX License List 3.29 güncellemesini kaydeder. [SRC-132]–[SRC-135].

### Yöntemler, girdiler ve çıktılar

| İşlev | Girdi | Yöntem ve çıktı | Sınırlılık | Kaynak |
|---|---|---|---|---|
| Kaynak taraması | Dosya veya dizin, gerektiğinde çıkarılmış arşiv | Dosya envanteri çıkarma, tür ve metin tanıma, lisans ve telif taraması. Arşiv hazırlamada 7zip ve libarchive/bsdtar kullanımı belgelenir. | Kapsam girdi olarak sağlanan veya çıkarılabilen dosyalara bağlıdır. | [SRC-134], [SRC-135] |
| Lisans eşleştirme | Dosyadan çıkarılmış metin, lisans metinleri ve eşleştirme kuralları | Referans ve kurallardan derlenen arama indeksi sorgulanır. Sonuçta lisans ifadesi, dosya/satır aralığı ve rapor seçeneklerine bağlı eşleşme ayrıntıları görülebilir. | Kısmi ve bağlamı belirsiz eşleşmeler incelenmelidir. Eşleşme skoru hukuki güven olasılığı olarak yorumlanamaz. | [SRC-135], [SRC-137] |
| Paket analizi | Desteklenen manifest, kilit dosyası ve paket veri dosyaları | Biçime özgü ayrıştırıcılar paket kimliği, metadata ve bağımlılık bildirimi çıkarır. Örnekler npm `package.json` ve `package-lock.json`, Python `pyproject.toml` türleri ve Dart `pubspec.yaml` / `pubspec.lock` dosyalarıdır. | Ayrıştırıcı kapsamı ve girdi dosyalarının içeriği, envanterin kapsamını belirler. | [SRC-136] |
| Çıktı üretimi | Tarama bulguları ve seçilen çıktı eklentisi | JSON, HTML ve Jinja2 şablonuyla özel çıktı belgelenir. CLI başvurusunda SPDX Tag/Value, SPDX RDF ve CycloneDX 1.3 JSON/XML seçenekleri listelenir. | Ayrıntı kaybı ve şema uyumu biçim ve sürüm bazında ayrıca sınanmalıdır. | [SRC-138], [SRC-139] |

İndeks, her sorguda referans koleksiyonunu yeniden hazırlamak yerine lisans metinleri ve kuralların derlenmiş bir arama yapısını kullanır. Bulguların satır aralığı, ham içeriğe geri dönmeyi sağlar. Sürümlenen kural/veri seti ve taranan dosya kapsamı kayıt altına alındığında aynı eşleştirmeyi yeniden incelemek kolaylaşır. [SRC-132], [SRC-135], [SRC-137].

### BEN-006 için araç profili

| Ölçüt | Belgelenen durum |
|---|---|
| Girdi ve çözümleme | Dosya/dizin taraması ve npm, Python, Dart örneklerini içeren paket dosyası ayrıştırma belgelenir. Paket yöneticisiyle yeniden sürüm çözümleme ve eksiksiz geçişli graf bu incelemede doğrulanmadı. [SRC-135], [SRC-136] |
| Lisans kanıtı | Metin, bildirim ve kural eşleştirmeleri dosya/satır konumuyla ilişkilendirilebilir. Paket bildiriminin kökeni, dosya içi lisans tespitinden ayrı tutulabilir. [SRC-135], [SRC-136] |
| İnceleme ve politika | CLI, `--license-policy` ile politika dosyasını taranan kaynak düzeyinde uygulamayı ve `--todo` ile belirsiz bulguları incelemeye sunmayı belgeler. Kalıcı operatör kararı ve bağlama göre uyumluluk değerlendirmesi doğrulanmadı. [SRC-134], [SRC-135], [SRC-139] |
| Çıktı ve SBOM | JSON, HTML ve özel şablon; CLI başvurusunda SPDX ve CycloneDX seçenekleri. Üretilen çıktının lisans alanı ve ilişki kapsaması çalıştırılarak doğrulanmadı. [SRC-138], [SRC-139] |
| Çalıştırma ve ölçüm | CLI ve Python kütüphanesi belgelenir. Tarama, eşleşme doğruluğu, süre ve kaynak tüketimi ölçülmedi. [SRC-133], [SRC-134] |

Güçlü yönler, kaynak satırına kadar izlenebilir lisans bulguları, genişletilebilir kural indeksi ve pakete özgü ayrıştırıcıların ayrı ele alınmasıdır. [SRC-135]–[SRC-137].

## Çıktılar

Projeye aktarılabilecek yöntemler, lisans kanıtında dosya konumu ile eşleştirme yöntemini saklamak, lisans kural setinin sürümünü izlemek ve manifest ayrıştırmasını metin eşleştirmesinden ayrı sonuçlandırmaktır.

## İlgili gereksinimler ve kararlar

Aday-01 bileşen sürümüne bağlı kanıt, Aday-04 belirsiz kanıtın incelemeye aktarılması, Aday-09 ham ifade ve veri sürümü, Aday-11 kaynak konumundan karara izlenebilirlik ile ilişkilidir. [Gereksinim adayları](../01-domain-research/domain-research-report.md).

## Doğrulama kriterleri

Sürüm ve lisans katmanları resmî kaynakla gösterilmeli. Arama indeksi ile paket ayrıştırma ayrı açıklanmalı. Öncelikli üç ekosistem için örnek dosyalar ve çıktı biçimleri resmî referansa bağlanmalı.

## Sınırlılıklar

Etiketli kaynak ağacı ve `licensedcode/index.py` görünümü web aracında açılamadı. Algoritmanın uygulama sırası için satır düzeyinde doğrulama yapılmadı. Kararlı doküman kanalının v33.0.0 ile birebir eşliği gösterilmedi. Performans ve çıktı şema uyumu ölçülmedi.

## Kaynakça

| Kimlik | Resmî kaynak | Sürüm veya kapsam | Erişim |
|---|---|---|---|
| SRC-132 | [ScanCode Toolkit v33.0.0 yayın notları](https://github.com/aboutcode-org/scancode-toolkit/releases/tag/v33.0.0) | v33.0.0 | 2026-12-14 |
| SRC-133 | [ScanCode Toolkit resmî deposu](https://github.com/aboutcode-org/scancode-toolkit) | Yaşayan depo | 2026-12-14 |
| SRC-134 | [ScanCode Toolkit belgeleri](https://scancode-toolkit.readthedocs.io/en/stable/) | Kararlı kanal | 2026-12-14 |
| SRC-135 | [ScanCode license detection](https://scancode-toolkit.readthedocs.io/en/stable/explanation/scancode-license-detection.html) | Kararlı kanal | 2026-12-14 |
| SRC-136 | [Supported package manifests](https://scancode-toolkit.readthedocs.io/en/stable/reference/scancode-supported-packages.html) | Kararlı kanal | 2026-12-14 |
| SRC-137 | [ScanCode reindex licenses CLI](https://scancode-toolkit.readthedocs.io/en/stable/reference/scancode-cli/cli-scancode-reindex-licenses.html) | Kararlı kanal | 2026-12-14 |
| SRC-138 | [Configuring scan output formats](https://scancode-toolkit.readthedocs.io/en/stable/tutorials/configuring-scan-output-formats.html) | Kararlı kanal | 2026-12-14 |
| SRC-139 | [ScanCode CLI](https://scancode-toolkit.readthedocs.io/en/stable/reference/scancode-cli/index.html) | Kararlı kanal | 2026-12-14 |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Yazar / görev |
|---|---|---|---|
| 0.1 | 2026-12-14 | İlk belge incelemeye hazırlandı. | BEN-003 |
