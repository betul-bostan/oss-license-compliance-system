# Yazılım Bileşimi Analizi ve SBOM

| Alan | Değer |
|---|---|
| Doküman kimliği | RES-007 |
| Başlık | Yazılım Bileşimi Analizi ve SBOM |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-14 |
| Güncellenme tarihi | 2026-12-14 |

## Amaç

Paket bildiriminden bileşen kimliği, bağımlılık ilişkisi ve lisans kanıtına ulaşmanın hangi girdilere bağlı olduğunu incelemek.

## Kapsam

npm, Python ve Flutter/Dart pub ile SPDX ve CycloneDX karşılaştırılır. MVP ekosistemi ve SBOM dışa aktarım biçimi ileride değerlendirilecek.

## Girdiler

[RES-005 normalizasyonu](license-normalization-concept.md), [RES-006 yönetişim eşleştirmesi](openchain-requirements-mapping.md), paket aracı belgeleri ve SBOM belirtimleri.

## Yöntem

Manifest, lockfile, paket meta verisi ve SBOM modelindeki alanlar resmî belgelerden karşılaştırıldı. İndirilen paketler taranmadı. Örnekler kavramsal tasarım girdisidir.

## Bulgular ve teknik açıklama

SCA, yazılımın içerdiği bileşenleri belirleyip bunlara ilişkin lisans veya güvenlik gibi nitelikleri analiz eder. Bu projede odak lisans ve kaynağıdır. SBOM, belirli bir yazılım bağlamındaki bileşenlerin ve elde edilebilen ilişkilerin kaydıdır. Bir tarayıcı SBOM üretebilir ve SBOM sonraki incelemede girdi olabilir. Kayıt kapsamı analizin dayandığı artefakt ve yöntemle sınırlıdır (SRC-057, SRC-058, SRC-071).

**Manifest**, kökün talep ettiği bağımlılıkları ve sürüm kısıtlarını bildirir. **Lockfile**, çözücü sonucunu kurulum bağlamıyla birlikte yeniden kullanmaya yarar. Çözümleme, sürüm aralıkları, transitif kısıtlar, kaynak, platform veya SDK gibi koşullara göre uygulanabilir sürümleri seçer. Doğrudan bağımlılık kökten istenir. Dolaylı bağımlılık başka bir paketin gereksiniminden gelir. İkisi birden kapsanabilir. Bağımlılık grafında aynı adlı farklı sürümler ve ayrı kaynaklar korunur. Aynı paket belgede birden çok defa görülebilir. Bir paylaşım veya döngü görünümü grafik dolaşımında güvenli biçimde ele alınmalıdır (SRC-056, SRC-059, SRC-060, SRC-065).

| Ekosistem | Manifest ve kilit verisi | Kaynak ve bağlam farkı | Lisans kanıtı ve eksiklik |
|---|---|---|---|
| npm | `package.json` bağımlılık aralıkları ve grupları bildirir. `package-lock.json` çözülen ağaç ve paket konumları için veri içerir. | Varsayılan kayıt servisi yanında farklı registry ve kaynaklar olabilir. Workspace, optional, development ve peer kayıtlarının anlamı korunur. Bir kurulumda aynı adın birden çok sürümü olabilir. | `package.json` içindeki `license` bildirimi adaydır. Çözülen sürüme ait paket metni ve ilgili dosya kapsamı ayrıca incelenir. npm CLI v11, lockfile odaklı SBOM çıktısında bazı meta verilerin eksik kalabileceğini açıklar (SRC-053, SRC-054, SRC-059, SRC-063). |
| Python | `pyproject.toml` içindeki `[project].dependencies` ve `optional-dependencies` istekleri bildirebilir. PyPA `pylock.toml` 1.0’ı tanımlar. Araç biçimleri ve `requirements.txt` içeriği ayrıca tanınmalı. | PyPI veya başka bir indeks, wheel/sdist, extras, environment markers ve Python sürümü bağlamı etkiler. pylock birden çok hedef ortamı kapsayabilir. | Dağıtımın Core Metadata içindeki `License-Expression` ve `License-File` alanları ile wheel/sdist dosyaları incelenir. PyPI JSON meta verisi paket dosyasının içeriğiyle her zaman eşdeğer olmayabilir (SRC-055, SRC-060, SRC-061, SRC-064, SRC-070). |
| Flutter / Dart pub | `pubspec.yaml` kısıt ve kaynakları bildirir. `pubspec.lock` seçilmiş sürümleri sabitler. `pub deps` doğrudan ve dolaylı ilişkilerin görünümlerini sunar. | SDK, hosted (genellikle pub.dev), Git ve path kaynakları ayırt edilir. Bir Flutter eklentisinin yerel platformdaki ek bileşenleri Dart grafının dışında kalabilir. | Paket sürümüyle gelen `LICENSE` ve dosya bildirimleri incelenir. Git veya path bağımlılığında registry bilgisi bulunmayabilir (SRC-056, SRC-062, SRC-065, SRC-069). |

**Statik analiz**, manifesti, kilidi, mevcut paket dosyalarını ve lisans başlıklarını çalıştırmadan inceleyebilir. Derleme sırasında eklenen, elle kopyalanan veya dinamik yüklenen bileşenleri yalnız manifestten saptamak mümkün olmayabilir. Paket kayıt servisi sürüm, kaynak adresi ve yayımlayıcı bildirimi için bir kanıt sağlar. Artefaktın gerçek dosyaları ve konumu, hangi içeriğin dağıtıldığını değerlendirmede ayrıca incelenir. Çelişki halinde iki ham kayıt saklanır ve inceleme açılır (SRC-059, SRC-061, SRC-066 §7.13 ve §7.15, RES-005).

## Çıktılar

- [Bağımlılık analizi, graf ve hata senaryoları](dependency-analysis-concept.md)
- [SPDX ve CycloneDX biçim karşılaştırması](sbom-format-comparison.md)

## İlgili gereksinimler ve kararlar

| Bulgu | Projeye etkisi | Dayanak | Mevcut aday |
|---|---|---|---|
| FND-057 | Manifest talebi ile çözülen paket ayrıdır. Sürüm kısıtı ve doğrulanmış sürüm ayrı tutulur. | SRC-059, SRC-060, SRC-062 | Aday-01, Aday-09 |
| FND-058 | Graf, seçili ortam ile eldeki girdi ve kenar kanıtıyla sınırlıdır. Bilinmeyen kenar açık bırakılır. | SRC-056, SRC-060, SRC-065 | Aday-04, Aday-05 |
| FND-059 | Registry bildirimi, artefakt lisans kanıtı ve teknik sonuç farklı veri kayıtlarıdır. | SRC-061, SRC-066 §§7.13–7.16, SRC-070 | Aday-01, Aday-04, Aday-11 |
| FND-060 | SBOM biçimleri bileşen ve lisansları taşıyabilir. Profil ve kapsam bilinmeden dönüştürülen sonuç tamlık kanıtı sağlamaz. | SRC-066, SRC-067, SRC-068 | Aday-07, Aday-09, Aday-11 |

## Doğrulama kriterleri

Üç ekosistemin veri ve kapsam farkları, doğrudan/dolaylı ilişkiler ve farklı lisans kanıtları izlenebilir olmalı. Örneklerde çözülmemiş ve çelişkili veriler görünür kalmalı.

## Sınırlılıklar

Belge incelemesi yapıldı. Uygulama veya paket tarama testi yürütülmedi. Çıktı seçimi ve ekosistem kapsamı açıktır.

## Kaynakça

14 Aralık 2026 erişim kontrolü. Genel npm SBOM URL’si okunabilir içerik vermedi, resmî v11 sayfası erişildi. PyPA ana adresi `en/latest` sayfasına, OWASP adresi topluluk sayfasına yönlendi. SPDX 2.3 adreslerinin yönlendiği 2.3.1 metinleri okundu.

- SRC-053 [npm Docs](https://docs.npmjs.com/).
- SRC-054 [npm CLI v11 — npm sbom](https://docs.npmjs.com/cli/v11/commands/npm-sbom/).
- SRC-055 [Python Packaging User Guide](https://packaging.python.org/).
- SRC-056 [Dart pub bağımlılıkları](https://dart.dev/tools/pub/dependencies).
- SRC-057 [SPDX projesi](https://spdx.dev/).
- SRC-058 [CycloneDX — Specification Overview](https://cyclonedx.org/specification/overview/).
- SRC-059 [npm CLI v11 — package-lock.json](https://docs.npmjs.com/cli/v11/configuring-npm/package-lock-json/).
- SRC-060 [PyPA — pylock.toml](https://packaging.python.org/en/latest/specifications/pylock-toml/).
- SRC-061 [PyPA — Core Metadata](https://packaging.python.org/en/latest/specifications/core-metadata/).
- SRC-062 [Dart pub get](https://dart.dev/tools/pub/cmd/pub-get).
- SRC-063 [npm CLI v11 — package.json](https://docs.npmjs.com/cli/v11/configuring-npm/package-json/).
- SRC-064 [PyPA — pyproject.toml](https://packaging.python.org/en/latest/specifications/pyproject-toml/).
- SRC-065 [Dart pub deps](https://dart.dev/tools/pub/cmd/pub-deps).
- SRC-066 [SPDX 2.3.1 — Paket bilgisi](https://spdx.github.io/spdx-spec/v2.3.1/package-information/).
- SRC-067 [SPDX 2.3.1 — İlişkiler](https://spdx.github.io/spdx-spec/v2.3.1/relationships-between-SPDX-elements/).
- SRC-068 [CycloneDX 1.6 — JSON referansı](https://cyclonedx.org/docs/1.6/json/).
- SRC-069 [Dart pub — Paket yayımlama](https://dart.dev/tools/pub/publishing).
- SRC-070 [PyPI — JSON API](https://docs.pypi.org/api/json/).
- SRC-071 [OWASP — Component Analysis](https://community.owasp.org/Component_Analysis).

## Değişiklik geçmişi

| Sürüm | Tarih | Açıklama | Görev |
|---|---|---|---|
| 0.1 | 2026-12-14 | İlk araştırma çıktısı incelemeye sunuldu. | RES-007 |
