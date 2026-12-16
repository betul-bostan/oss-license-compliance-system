# Test ve doğrulama

## DEV-015 — 16 Aralık 2026

Başlangıçta 202 test geçti. Son koşuda 202 regresyon ve 16 yeni testin tamamı geçti. Atlanan test yok. İlk yerel soket denemesi ortam izniyle engellendi. İzinli koşuda Uvicorn yalnız `127.0.0.1` üzerinde geçici port kullandı.

| İz | Gerçekleştirilen kontrol |
|---|---|
| TP-01–04 | [SPDX](../../backend/tests/test_spdx_normalization.py) ve [uyumluluk](../../backend/tests/test_compatibility.py) için pytest toplamasında NRM-001–NRM-026 ve CMP-001–CMP-013 kimliklerinin her biri bir kez bulundu. Çelişkili kanıt ve yanlış ALLOW regresyonları geçti. |
| TP-05–06 | [Yayın testleri](../../backend/tests/test_ai_publication.py) ilgisiz mevcut madde, eksik kaynak, bozuk JSON, fazladan alan, prompt injection, gizli değer izolasyonu ve çağrı sırasında değişen pasajı sınadı. [Sağlayıcı testleri](../../backend/tests/test_explanations.py) bağlam, kota, kesinti ve geç yanıtı kapsadı. |
| TP-07 | API-201–208 gerçek yerel HTTP üzerinden çalıştı. Manifest ve kilit dosyası, lisans kararı, politika, sahte Türkçe açıklama, geçmiş, rapor ve yeniden açma doğrulandı. [SQLite testleri](../../backend/tests/test_analysis_api.py) ile analiz rollback, yayın testleriyle atıf yazma hatasında PENDING ve belirsiz maliyetin korunması doğrulandı. |
| TP-08 / SUC-007 | Önceden belirlenen çekirdek `backend/app/domain` altındaki tüm Python kaynaklarıdır. 162 çekirdek testi 1.254 çalıştırılabilir satırın 1.187’sini yürüttü. 67 satır çalışmadı. %94,66 ile %80 hedefi aşıldı. |

Depo kökünden aşağıdaki komutları çalıştırın. Kapsam ölçümü için Python 3.13.18 ve coverage.py 7.10.7 kullanıldı.

```sh
cd backend
.venv/bin/python -m pytest -q -W error
mkdir -p .tools
.venv/bin/python -m coverage run --data-file=.tools/core.coverage --source=app/domain -m pytest -q -W error tests/test_manifest.py tests/test_npm_analysis.py tests/test_npm_semver.py tests/test_spdx_catalog.py tests/test_spdx_normalization.py tests/test_knowledge.py tests/test_compatibility.py
.venv/bin/python -m coverage report --data-file=.tools/core.coverage --precision=2
```

## Aşama 06 kapanış değerlendirmesi

DEV-001–DEV-015 backend teslimi incelemeye hazır. Kesin kabul açık. AC-021 için hesap erişimi, doğrulanmış bütçe ve canlı Türkçe yanıt gerekiyor. ADR-003 koşullu. RES-014 üç kollu deney, bağımsız kaynak doğruluğu ve kaynağa dayalılık ölçümü, tüm zorunlu kabul vakaları, performans ve temiz ortam kabulü bekliyor. Yerel test oranı bu ölçümlerin sonucunu göstermez.

[Test stratejisi](test-strategy.md), [tasarım taban çizgisi](../05-design/system-design-baseline.md) ve [kabul kriterleri](../03-requirements/acceptance-criteria.md).
