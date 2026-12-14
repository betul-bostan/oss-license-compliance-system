# Manifest ekosistemi seçimi

| Alan | Değer |
|---|---|
| Doküman kimliği | SCP-003 |
| Başlık | Manifest ekosistemi seçimi |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-14 |
| Güncellenme tarihi | 2026-12-14 |

## Amaç

MVP için npm, Python ve Flutter/Dart pub ekosistemlerini karşılaştırmak ve statik analizle tek bir ekosistemden başlamanın gerekçesini kaydetmek.

## Kapsam

Manifest biçimi, lockfile, sürüm doğruluğu, dolaylı bağımlılıklar, lisans kanıtı, API erişimi, ayrıştırma karmaşıklığı ve geliştirme süresi incelendi. Nihai kapsam onayı SCP-009’a aittir.

## Girdiler

RES-007, BEN-001/BEN-003/BEN-004, ortam gözlemleri, SCP-001 ve SCP-002. npm CLI v11, npm registry metadata, PyPA pylock.toml ve Dart/pub resmî dokümantasyonu kontrol edildi.

## Yöntem

Adaylar, yüklenen dosyaları statik okuyabilme, elde edilen kanıtın ayrıntısı ve ilk entegrasyonun öngörülen yükü açısından nitel olarak değerlendirildi. Ayrıştırma karmaşıklığı ve geliştirme süresi çalışma tahminidir. Araç çalıştırmalı çözümleme, uygulama prototipi ve ağ üzerinden paket sorgusu yapılmadı.

## Bulgular veya teknik açıklama

### Ekosistem karşılaştırması

| Ölçüt | npm | Python | Flutter/Dart pub |
|---|---|---|---|
| Manifest biçimi | JSON `package.json`. Bağımlılık grupları, aralık, etiket veya farklı kaynak belirtebilir. SRC-063. | TOML `pyproject.toml`; `requirements.txt` ve araca özgü dosyalar ayrı yorumlanır. SRC-064, RES-007. | YAML `pubspec.yaml`. SDK, hosted, Git ve path kaynakları. SRC-056, SRC-165. |
| Lockfile | Kök `package-lock.json` v2 ve v3’te ortak `packages` nesnesi. Lokasyon ve paket bilgisi. SRC-059. | PyPA `pylock.toml` 1.0. Araçlara özgü kilit dosyaları ayrı biçimlerdir. SRC-060, RES-007. | `pubspec.lock` doğrudan ve geçişli seçilmiş sürümleri kaydeder. SRC-165. |
| Sürüm doğruluğu | Kayıtlı tam sürüm ve kaynak, kilitli ağaç için güçlü kanıt. Girdi bir kurulumu ispatlamaz. SRC-059. | Hedef ortam, extras, Python sürümü ve marker sonucu etkiler. Bazı kaynak türlerinde sürüm alanı eksik olabilir. SRC-060. | Kilitli sürüm, çözümleme bağlamına bağlı. SDK ve pubspec değişikliği kilidi geçersiz kılabilir. SRC-165. |
| Dolaylı bağımlılıklar | `packages` konumları ve bildirilen ilişki alanlarından görülebilen envanter. Çözülemeyen kenarlar ayrı kalır. SRC-059. | Kilitli paket listesi kullanılabilir. `packages.dependencies` isteğe bağlıdır. Uygulanabilir grafik hedef ortama bağlıdır. SRC-060. | Kilit dosyası geçişli paketleri listeler. Tüm ebeveyn-çocuk ilişkileri ve yerel platform grafı için ek kanıt gerekebilir. SRC-065, SRC-165, RES-007. |
| Lisans kanıtları | Lockfile veya tam sürüm metadata kaydında `license` bildirimi olabilir. Dağıtım metni ayrı kanıt. SRC-059, SRC-063, SRC-164. | Dağıtım bazında Core Metadata `License-Expression`/`License-File` ve wheel/sdist dosyaları. SRC-061, SRC-070. | Sürüme ait yayın arşivindeki `LICENSE` ve dosya bildirimleri. Hosted API yanıtı lisans metninin yerine geçmez. SRC-069, SRC-166. |
| API erişimi | Genel npm registry’de paket metadata JSON; tam sürüm kaydı seçilebilir. Özel kaynakların erişimi ayrı. SRC-164. | PyPI proje/sürüm JSON API’si; metadata yükleyici tarafından verilir ve artefaktla birebir eşleşmeyebilir. SRC-070. | pub.dev ve diğer hosted depoların sürüm metadata protokolü. Git/path/SDK kaynakları ayrı ele alınır. SRC-165, SRC-166. |
| Ayrıştırma karmaşıklığı | Sınırlı MVP için düşük–orta. İki JSON girdi ve tek `packages` şeması. Yerleşim, peer/optional, alias ve workspace kenarları sınır ister. | Orta–yüksek. Birden fazla giriş biçimi, ortam koşulları, sürüm/artefakt çeşitliliği. | Orta. YAML, kaynak türleri ve SDK bağlamı. Flutter’ın yerel platform bağımlılıkları için ayrı kapsam gerekir. |
| Geliştirme süresi | İncelenen sınırlar içinde daha kısa öngörü. Ayrıştırma için tek biçim ailesi ve doğrudan metadata yolu. | Yalnız `pylock.toml` ile sınırlandırılırsa düşebilir. Yaygın alternatifleri ve marker davranışını eklemek süreyi büyütür. | Yalnız pub hosted girdileriyle daraltılabilir. Yerel kaynak ve platform entegrasyonu ek test gerektirir. |

### Önerilen npm girdi sözleşmesi

**Tercih edilen girdi**, aynı kök projeye ve revizyona ait `package.json` ile `package-lock.json`. **Asgari girdi** `package.json`. Lockfile tek başına sunulursa kök kaydı ve `packages` nesnesi okunabiliyorsa sınırlı kilit envanteri verilebilir. Manifest uyumu kontrol edilmedi olarak işaretlenir. Kök proje adı/sürümü mevcutsa ve bağımlılık beyanlarıyla karşılaştırma yapılabiliyorsa uyuşmazlık raporlanır. Uyuşmazlıkta iki dosya tek bir çözülmüş grafik olarak birleştirilmez.

| Girdi durumu | Önerilen davranış |
|---|---|
| `package.json` tek başına | Doğrudan bağımlılıkları ve ham belirteçleri kaydet. Aralık, etiket ve kesin görünümlü sürüm ifadesi bir beyan olarak kalır. Çözümlenmiş sürüm ve dolaylı envanter doğrulanamıyor olarak gösterilir. |
| `lockfileVersion` 2 ve 3 | Kökteki `packages` nesnesini aynı konum temelli yöntemle işle. V2’deki eski `dependencies` ağacını ikinci bir envanter olarak toplama. V2, npm 7–8; v3, npm 9 ve sonrası lockfile biçimidir. SRC-059. |
| v1, eksik/bilinmeyen sürüm veya geçersiz lockfile | Desteklenmeyen sürüm ya da geçersiz girdi gerekçesi ver. Geçerli manifest varsa manifest-only analize düş. Geçerli manifest de yoksa girdiyi reddet. Kök dışı gizli `node_modules/.package-lock.json` ve `npm-shrinkwrap.json` ilk kapsam önerisinin dışında. |
| Çoklu sürüm, peer, optional, dev, link veya alias | Ad, paket kimliği, sürüm, konum ve rolü elde edilebildiği ölçüde ayrı tut. Aynı ada sahip farklı sürümleri birleştirme. Sürümü eksik veya eşlemesi belirsiz kaydı kurulu kabul etme. Link/workspace, Git, yerel yol ve alternatif kaynakları tanı ve kapsam dışı veya çözümlenmemiş olarak göster. |
| Bağımlılık kaydı var, kenar eksik | Envanter kaydını koru. Yalnız dosyalardan ilişkisi doğrulanabilen kenarları göster. Tam geçişli grafik veya dağıtım içeriği iddiasında bulunma. |
| Sürüm metadata’sı yok, çelişkili ya da ağ erişimi yok | Dosya kanıtını koru. Eksik, erişilemedi ve çelişkili durumlarına ayrı gerekçe yaz. Her durumda kısmi sonuç üret ve gerekiyorsa incelemeye gönder. |

### Metadata ve güvenli statik analiz

1. JSON belgesini veri olarak oku ve boyut, şema ile alan tiplerini kontrol et. Yüklenen girdilerden komut, kurulum betiği veya bağımlılık çalıştırma. Arşiv indirme ve kaynak taraması bu öneriye dahil değildir.
2. Yalnızca genel npm registry’ye ait olduğu doğrulanabilen paketlerde isteğe bağlı, salt okunur metadata sorgusu yap. Paket adı ve doğrulanmış tam sürüm ile eşleşen sürüm nesnesini seç. Üst düzey `license` alanı son yayımlanan sürümü gösterebilir. `latest`, sürüm aralığı, farklı bir registry veya kullanıcı dosyasından gelen URL ile ikame yapma. Özel adları üçüncü tarafa gönderme. SRC-164.
3. Yarn/pnpm kilit dosyaları, özel registry, yerel paket, Git ve workspace çözümlemesi ilk öneride yok. Bu kaynakları tespit edip rapora yansıt. Sürüm/kanıt yoksa `bilinmiyor` durumu ver. Salt okunur ağ isteği yapılsa dahi dosyadaki URL, konum veya betik çalıştırma kaynağı olarak kullanılmaz.
4. Lisans bildirimini ham değer, kaynak, paket, sürüm ve gözlem tarihiyle sakla. Geçerliyse SPDX ifadesini ayrıca sun. Lockfile ve registry beyanı çelişirse iki kanıtı da göster. Kayıt servisi beyanı dağıtım lisans metnini veya teknik uyumluluğu tek başına doğrulamaz. [RES-005](../01-domain-research/license-normalization-concept.md).

### Önerilen karar

npm, ortak JSON girdileri, v2 ve v3’te aynı konum temelli veri oluşu ve sürüme özgü metadata yolu nedeniyle MVP başlangıcı için önerilir. Python veya Dart desteğini sonraya bırakmak, geliştiriciye sürüm ve kanıt belirsizliğini doğru gösteren tek bir akışa odaklanmayı sağlar. Karar [ADR-001](../adr/ADR-001-manifest-ecosystem.md) ile öneri olarak kaydedildi. SCP-009 nihai kapsam onayını verir.

## Çıktılar

Sekiz ölçütlü üç aday karşılaştırması, npm giriş ve hata davranışı, metadata sınırları ve ADR-001.

## İlgili gereksinimler ve kararlar

Aday-01 tam sürüm kanıtı, Aday-04 eksik/çelişkili kanıt, Aday-07 kapsam açıklığı, Aday-09 ham bildirim ve kaynak, Aday-11 izlenebilir gerekçe. Aday gereksinimler [RES-009](../01-domain-research/domain-research-report.md) kaydındadır.

## Doğrulama kriterleri

Sekiz ölçüt tamamlanmalı. V2/v3, v1 veya bilinmeyen sürüm, manifest-only, uyuşmazlık ve erişilemeyen metadata davranışları gelecekte temsili girdilerle sınanmalı. Aralık kesin kurulu sürüm olarak gösterilmemeli ve kullanıcı girdisinden komut çalıştırılmamalı.

## Sınırlılıklar

Kaynaklar şema ve davranış dokümanıdır. Ayrıştırıcı, metadata istemcisi ve paket grafı örnek girdilerle sınanmadı. Takvim ve karmaşıklık tahminleri ölçülmedi.

## Kaynakça

| Kimlik | Kaynak | Sürüm veya kapsam | Kontrol tarihi |
|---|---|---|---|
| RES-007 | [SCA ve SBOM](../01-domain-research/sca-and-sbom.md) | Önceki ekosistem analizi | 2026-12-14 |
| BEN-006 | [Benchmark karşılaştırması](../02-benchmark/benchmark-comparison-matrix.md) | Araç kapsamı | 2026-12-14 |
| SRC-056 | [Dart pub bağımlılıkları](https://dart.dev/tools/pub/dependencies) | Yaşayan kaynak | 2026-12-14 |
| SRC-059 | [npm CLI v11 — package-lock.json](https://docs.npmjs.com/cli/v11/configuring-npm/package-lock-json/) | v11, File Format | 2026-12-14 |
| SRC-060 | [PyPA — pylock.toml](https://packaging.python.org/en/latest/specifications/pylock-toml/) | Biçim 1.0 | 2026-12-14 |
| SRC-061 | [PyPA — Core Metadata](https://packaging.python.org/en/latest/specifications/core-metadata/) | License-Expression ve License-File | 2026-12-14 |
| SRC-063 | [npm CLI v11 — package.json](https://docs.npmjs.com/cli/v11/configuring-npm/package-json/) | v11 | 2026-12-14 |
| SRC-064 | [PyPA — pyproject.toml](https://packaging.python.org/en/latest/specifications/pyproject-toml/) | Yaşayan spesifikasyon | 2026-12-14 |
| SRC-065 | [Dart pub deps](https://dart.dev/tools/pub/cmd/pub-deps) | Yaşayan kaynak | 2026-12-14 |
| SRC-069 | [Dart pub — Paket yayımlama](https://dart.dev/tools/pub/publishing) | LICENSE dosyası | 2026-12-14 |
| SRC-070 | [PyPI — JSON API](https://docs.pypi.org/api/json/) | Proje ve tam sürüm metadata | 2026-12-14 |
| SRC-164 | [npm registry metadata](https://github.com/npm/registry/blob/main/docs/responses/package-metadata.md) | main, tam ve özet alanlar | 2026-12-14 |
| SRC-165 | [Dart — How to use packages](https://dart.dev/tools/pub/packages) | Kilitli sürüm ve içerik özeti | 2026-12-14 |
| SRC-166 | [Dart pub hosted repository protocol](https://github.com/dart-lang/pub/blob/master/doc/repository-spec-v2.md) | Repository Spec v2 | 2026-12-14 |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Yazar / görev |
|---|---|---|---|
| 0.1 | 2026-12-14 | İlk belge incelemeye hazırlandı. | SCP-003 |
