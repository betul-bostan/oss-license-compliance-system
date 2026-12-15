# Backend

DEV-001–DEV-003, katmanlı FastAPI iskeletini ve npm girdilerinin ağsız, statik analizini kapsar. [Modül sözleşmeleri](../docs/04-architecture/modular-layered-architecture.md) ve [npm algoritması](../docs/05-design/manifest-dependency-analysis-design.md).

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
- Örnekleri çalıştırmak için `.venv/bin/python -m pytest tests/test_manifest.py tests/test_npm_analysis.py tests/test_npm_semver.py` kullanılabilir. Fikstürler yereldir. Analiz HTTP uçları, SQLite saklama ve sürüme özgü registry erişimi sonraki görevlere aittir.
