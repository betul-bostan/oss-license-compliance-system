# Backend

Backend, statik npm analizi, isteğe bağlı sürüme özgü Registry erişimi, SPDX normalizasyonu ve kaynaklı uyumluluk değerlendirmesi sunar. [Modül sözleşmeleri](../docs/04-architecture/modular-layered-architecture.md) ve [npm algoritması](../docs/05-design/manifest-dependency-analysis-design.md).

## Yerel çalıştırma

Python yama sürümü [.python-version](.python-version) dosyasındadır. macOS ARM64 ve CPython 3.13 için derleme gerektirmeyen wheel kilitleri tutulur. Diğer ortamların uyumluluğu ayrıca doğrulanmalıdır. Sistem Python’u yerine aynı sürümden bir yerel yorumlayıcı kullanın. Bu depo için yorumlayıcı proje içindeki `.tools/cpython-3.13.18` dizinine kuruldu. [Doğrulanan ARM64 Python yayını](https://github.com/astral-sh/python-build-standalone/releases/tag/20261211).

```sh
cd backend
python3.13 -m venv .venv
.venv/bin/python -m pip install --only-binary=:all: --require-hashes -r requirements-dev.txt
.venv/bin/python -m pytest
.venv/bin/python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Çalışma ortamı için `requirements.txt`, test için tüm paketleri içeren `requirements-dev.txt` kullanılır. Kurulumdan sonra testler ağsız çalışır.

Uvicorn açıkken başka bir terminalde `curl -fsS http://127.0.0.1:8000/health` çalıştırın. Beklenen HTTP 200 ve `{"status":"ok"}`. `/health` teknik çalışma kontrolüdür ve sekiz analiz endpoint’inin OpenAPI sözleşmesinden ayrıdır.

## Statik analiz ve sınırlar

`app.application.analyze_npm.analyze_npm` dosya içeriğini bayt olarak alır. Varsayılan olarak `input_limits_from_env()` ile `OSS_MAX_JSON_BYTES` ve `OSS_MAX_JSON_DEPTH` kullanılır. [Örnek yapılandırma](.env.example).

- Dosya başına 8 MiB, JSON derinliği 64 yerel varsayılandır. Bayt sınırı UTF-8 çözümlemesinden önce, derinlik sınırı JSON ayrıştırmasından önce denetlenir. Bu varsayılanlar büyük girdinin bellek ve yığın etkisini sınırlamak içindir. Nihai kabul eşikleri açıktır.
- `package.json` ve kök `package-lock.json` v2/v3 desteklenir. Manifest-only analizde çözülmüş sürüm ve konum boştur. Kilitli paketler analiz içi konum anahtarlarıyla ayrılır. Kalıcı DD-02 UUID eşlemesi saklama aşamasında yapılacaktır.
- npm aralığı için sabitlenmiş `node-semver` Python portu kullanılır. Doğrulama, en yakın paket konumundaki mevcut kilit sürümüyle sınırlıdır. Etiket, alias, link ve çözülemeyen aralık kesin sürüm ilişkisi üretmez. Genel npm kökeni ayrı bir kanıttır. Hassas URL ve yol içerebilecek belirteçler çıktıdan çıkarılır.
- Örnekleri çalıştırmak için `.venv/bin/python -m pytest tests/test_manifest.py tests/test_npm_analysis.py tests/test_npm_semver.py` kullanılabilir. Fikstürler yereldir. Analiz HTTP uçları ve analiz sonuçlarının kalıcı saklanması sonraki kapsamdadır.

## Registry ve SPDX

- Registry zenginleştirmesini uygulama girişinde `analyze_npm(manifest, lockfile, registry=client)` ile açın. `client` için `with NpmRegistryClient() as client` kullanın. Yalnız genel npm kökeni doğrulanmış kilitli ad/sürüm çiftleri sorgulanır. Tek analizde aynı çift bir kez sorgulanır. Ağ sonucundan bağımsız olarak statik bulgular korunur. Çelişen lisans bildirimi ayrı kanıt ve tanı olarak gösterilir. [npm Registry sürüm endpoint’i](https://github.com/npm/registry/blob/main/docs/REGISTRY-API.md#get-packageversion).
- Registry için yerel varsayılanlar analiz başına 24 istek, istek başına 5 saniye ve 256 KiB yanıt sınırıdır. `OSS_MAX_REGISTRY_REQUESTS`, `OSS_REGISTRY_TIMEOUT_SECONDS` ve `OSS_MAX_REGISTRY_RESPONSE_BYTES` ile yapılandırılır. İstek sayısının 0 olması dış istekleri engeller.
- SPDX 3.0.1 ifadeleri sınırlandırılmış özyinelemeli inişle ayrıştırılır. Varsayılan 4.096 karakter, 256 token ve 32 parantez derinliğidir. `OSS_MAX_SPDX_LENGTH`, `OSS_MAX_SPDX_TOKENS` ve `OSS_MAX_SPDX_DEPTH` değerleri değiştirilebilir. Bu değerler ayrıştırma belleğini ve çağrı yığınını sınırlar. [SPDX 3.0.1 Ek B](https://spdx.github.io/spdx-spec/v3.0.1/annexes/spdx-license-expressions/).
- SPDX License List v3.29.0, commit `31ba1a50e5397e00a304dbadc76531740e89ee48`, 740 lisans ve 86 istisna kaydı içerir. İki dosyanın kaynağı manifestte kayıtlıdır. Katalog yüklenirken SHA-256 değerleri denetlenir. Katalog eşleşmesi, aktif bilgi tabanı veya izin kararı anlamına gelmez. Tam metin eşleştirmesi ve özel referans metninin doğrulanması açıktır. [Kaynak manifesti](app/domain/spdx_data/sources.json), [resmî yayın](https://github.com/spdx/license-list-data/releases/tag/v3.29.0).

```sh
.venv/bin/python -m pytest -q -W error tests/test_npm_registry.py tests/test_spdx_catalog.py tests/test_spdx_normalization.py
.venv/bin/python -c 'from app.domain.spdx_normalization import normalize_license; print(normalize_license("(MIT OR BSD-3-Clause) AND Apache-2.0").expression_tree)'
```

## Bilgi tabanı ve karar değerlendirmesi

- `kb-1.0.0`, 12 lisans, bir ayrı Linux istisnası ve seçilen 50 madde pasajını içerir. Her kaynak için resmî adres, SPDX yayım commit’ine sabitlenen metin adresi ve kaynak SHA-256 değeri bulunur. Pasaj özetleri ve küratörlü izin/koşul/yükümlülük kayıtları ayrı alanlardır. [Bilgi tabanı verisi](app/infrastructure/knowledge_data/seed.json).
- `install_knowledge(connection)`, DES-004’teki iki tabloya tek işlemde veri yükler. Aynı sürüm üzerine yazılmaz. `SqliteKnowledgeReader`, bilgi sürümü, SPDX kimliği, belge sürümü ve madde anahtarıyla tam eşleşme arar. Kaynak özeti, pasaj özeti ve çapraz bağlar uyuşmazsa madde geçerli dayanak sayılmaz.
- `CompatibilityEngine`, `compatibility-1.0.0` kural paketiyle SPDX dallarını ve yönlü kuralları değerlendirir. AND yollarında ortak şartlar, WITH yolunda doğrulanmış istisna ve OR yolunda seçilen dal ile alternatif gerekçeleri izlenir. Yerel sınır 64 alternatif yoldur. Kural seti kayıtlı CMP senaryolarına bağlıdır ve bilinmeyen kapsamda teknik sonuç UNKNOWN kalır.
- `assess_analysis`, teknik bulgu ve kurum kararını ayrı döndürür. `POL-EX-001@0.1` temsili politikadır. İç kullanım olguları, özel hedef lisans ve ifa kayıtları yalnız doğrulanmış kanıtla girilir. Gerçek kurum politikası, ek madde ve istisnalar ile analiz sonuçlarının kalıcı saklanması sonraki kapsamda doğrulanacaktır.

Çevrimdışı kontrol için çalıştırın.

```sh
.venv/bin/python -m pytest -q -W error tests/test_knowledge.py tests/test_compatibility.py
.venv/bin/python -m pytest -q -W error
```
