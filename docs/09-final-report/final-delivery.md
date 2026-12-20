# Nihai geliştirme kapanışı ve teslim rehberi

FIN-010 · 1.0 · Kullanıcı incelemesine sunuldu

## Üç teslim çıktısı

| Çıktı | Sonuç | Kanıt |
|---|---|---|
| Çalışan yazılım | Yerel geliştirme teslimi doğrulandı. Manifest ve kilit dosyası analizi, SPDX, teknik uyumluluk, kurum politikası, rapor ve SQLite geçmişi mevcut. Kurulum ve hata yönetimi belgeli. | [Depo](https://github.com/betul-bostan/oss-license-compliance-system), [kurulum](../07-deployment/README.md), [teknik rehber](../04-architecture/technical-guide.md), [kullanıcı kılavuzu](../08-user-guide/README.md) |
| Proje raporu | Kullanıcı 17 sayfalık siyah-beyaz 1.1 sürümünü kabul etti. Tanıtım, gereksinimler, tasarım, geliştirme, test, değerlendirme ve kaynakça yer alıyor. | [Word](course-final-report.docx), [PDF](course-final-report.pdf), [yönerge](course-requirements-checklist.md), [kapsamlı akademik rapor](academic-report.md) |
| Sunum | FIN-007–009 çıktıları kullanıcı tarafından kabul edildi. Canva sunumunu kullanıcı hazırlıyor. Tamamlanma ve süreli prova kanıtı açık. | [Sunum](presentation/project.pptx), [sunum PDF](presentation/project.pdf), [konuşma](presentation/speaker-script.md), [teknik hazırlık](presentation/technical-preparation.md), [demo](presentation/demo.md) |

Teknoloji yığını Python, FastAPI, Pydantic, Uvicorn, SQLite, React, TypeScript, Vite, Tailwind CSS, Node.js ve npm’den oluşur. HTTP sözleşmesi REST/OpenAPI, lisans gösterimi SPDX, sürüm denetimi npm SemVer kullanır. Gemini 3.5 Flash-Lite, metadata tabanlı RAG ile kaynaklı açıklama üretir. Teknik ve kurum kararları deterministik motora aittir. Test ve sürüm takibinde Pytest, coverage.py ve Git kullanıldı.

## FIN-010 doğrulaması

| Kontrol | Sonuç |
|---|---|
| Backend | 348/348 geçti. İlk koşuda sıfır Registry sınırı iki sahte Registry testini, sandbox port izni bir loopback testini etkiledi. Test ortamı düzeltildikten sonra tam koşu geçti. |
| Frontend | 29/29 geçti. Node.js 26.4.0, npm 11.17.0. TypeScript kontrolü ve Vite 8.4.4 üretim derlemesi geçti. |
| Toplam | 377/377. Önceki FIN-001 sayısıyla aynı, yeni bağımsız koşu. |
| SQLite | Geçici doğrulama kopyasında bütünlük `ok`, yabancı anahtar ihlali 0. |
| Gerçek uygulama ve REST | Uvicorn ve Vite ayrı yerel portlarda açıldı. Chrome ile gerçek frontend dosyaları yüklendi. 82 bağımlılık, rapor ve geçmiş görüldü. Sekiz REST işlemi başarılı HTTP yanıtı verdi. Devre dışı sağlayıcıda açıklama durumu BLOCKED kaldı ve rapor erişildi. |
| Kayıtlı Gemini | INT-006 analiz kaydı `SUCCEEDED`. Tarayıcıda önceki Türkçe açıklama ve dört atıf görüntülendi. |

Önceki TST-010 çekirdek kapsamı %95,14 ve kabul sonucu 29/39 (%74,36). Bu kapanışta kapsam ve kabul ölçümleri yeniden yapılmadı. [Test raporu](../06-testing/final-test-evaluation.md) · [Kabul tablosu](../06-testing/acceptance-status.csv) · [RTM](../03-requirements/requirements-traceability-matrix.md)

| Açık durum | Kriterler |
|---|---|
| Kısmi | AC-015, AC-027, AC-028, AC-036 |
| Engelli | AC-008, AC-024, AC-039 |
| Ölçülmedi | AC-025, AC-031 |
| Karşılanmadı | AC-037 |

RES-014 tamamlanamamış keşifsel pilottur. Dört kullanılmış rezervasyon ve 26 bekleyen gönderim korunuyor. Yayımlanmış pilot açıklaması ve karşılaştırılabilir çift sayısı sıfır. Bağımsız insan değerlendirmesi yapılmadı. SUC-004–006 açık, hibrit üstünlük kanıtlanmadı. INT-006 tekil bağlantı kanıtıdır. ADR-003 koşullu. Geliştirme kapanışı kaydedildi ve tam sistem kabulü açık. [Pilot](../06-testing/academic-pilot.md) · [ADR-003](../adr/ADR-003-ai-and-rag-approach.md)

## Aşama durumları

| Aşama | Kapanış durumu |
|---|---|
| 00 | Tamamlandı. ENV-000–006 çalışma ortamı ve Git altyapısı doğrulandı. |
| 01 | Tamamlandı. RES-001–014 araştırma belgeleri teslim edildi. RES-014 uygulama pilotunun sınırları Aşama 09’da kayıtlı. |
| 02 | Tamamlandı. BEN-001–006 belge temelli karşılaştırması kabul edildi. |
| 03 | Tamamlandı. SCP-001–009 kapsamı ve teknoloji taban çizgisi onaylandı. ADR-003 koşullu. |
| 04 | Tamamlandı. REQ-001–009 belge düzeyinde kabul edildi. 68 gereksinim ve 39 kabul kriteri izlenebilir. |
| 05 | Tamamlandı. DES-001–013 tasarım taban çizgisi belge düzeyinde onaylandı. |
| 06 | Geliştirme teslimi koşullu kabul edildi. DEV-001–015 tamamlandı. Tam ürün kabulü Aşama 09 kanıtlarında açık. |
| 07 | Geliştirme ve yerel doğrulama kabul edildi. UI-001–010 tamamlandı. |
| 08 | Entegrasyon teslimi kabul edildi. INT-001–009, kayıtlı INT-006 bağlantı kanıtı ve sekiz REST işlemi doğrulandı. |
| 09 | Test aşaması teslimi kabul edildi. TST-001–012 değerlendirildi. TST-008–009 kısmi, RES-014 tamamlanamadı. Kabul 29/39. |
| 10 | FIN-001–010 geliştirme teslimi kapatıldı. Rapor ve FIN-007–009 kullanıcı tarafından kabul edildi. Canva ve süreli prova açık. Nihai teslim kullanıcı incelemesinde. |

## Teslim ve demo

1. GitHub bağlantısını ve ders raporunu paylaşın. PDF kapağını öğrenci numarası, ders sorumlusu ve teslim tarihiyle tamamlayın.
2. İlk kurulum için kurulum rehberini kullanın. İki terminali depo kökünde açın. Aşağıdaki komutlar çalışma paketleri kurulu olduğunda yerel demo başlatır.
3. Kontrol panelinden yeni analize geçin. `frontend/package.json` ve `frontend/package-lock.json` yükleyin. Hedef `GPL-3.0-only`, birleşik çalışma, dağıtım ve Registry seçeneği kapalı. Bağımlılıklar, lisans kanıtları, kurum kararı, rapor ve geçmişi açın.
4. Ayrı sekmede önceki Gemini kaydını ve dört atfı gösterin. Ekranda bunun kayıtlı yanıt olduğunu söyleyin. Kayıt yoksa ya da yerel demo açılamazsa demo rehberindeki gerçek ekran görüntülerini sırayla gösterin.
5. Sunum günü PDF kapağı, Canva dosyası, iki yerel port, örnek dosya çifti, kayıtlı yanıt ve ekran görüntülerini kontrol edin. Ayrılan 2–3 dakikalık demo akışının provasını yapın. [Ayrıntılı demo ve yedek plan](presentation/demo.md)

**Terminal 1**

```sh
cd backend
unset GEMINI_API_KEY OPENAI_API_KEY PILOT_ENABLED
demo_dir=$(mktemp -d)
if test -s .data/gemini-check.sqlite3; then
  sqlite3 -readonly .data/gemini-check.sqlite3 ".backup '$demo_dir/demo.sqlite3'" || exit 1
fi
OSS_AI_PROVIDER=disabled OSS_MAX_REGISTRY_REQUESTS=0 OSS_DATABASE_PATH="$demo_dir/demo.sqlite3" .venv/bin/python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

**Terminal 2**

```sh
cd frontend
npm run dev -- --strictPort
```

[Kontrol paneli](http://127.0.0.1:5173/) · [Önceki Gemini kaydı](http://127.0.0.1:5173/analiz/591daaf7-baa6-4737-9889-53fcbb04a06a#aciklama) · [Yedek açıklama görseli](../08-user-guide/screens/recorded-explanation.png)

**Manuel doğrulama** (depo kökünden)

```sh
curl -fsS http://127.0.0.1:8000/health
curl -fsS http://127.0.0.1:5173/api/v1/analyses
(cd backend && unset GEMINI_API_KEY OPENAI_API_KEY PILOT_ENABLED OSS_AI_PROVIDER OSS_MAX_REGISTRY_REQUESTS && .venv/bin/python -m pytest -q)
(cd frontend && npm test && npm run build)
```
