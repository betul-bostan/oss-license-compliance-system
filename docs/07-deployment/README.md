# Yerel kurulum ve teslim kontrolü

FIN-001 · DIR-DEP-001 · 1.0 · 19 Aralık 2026 · Sonuç raporu üzerinden kabul edildi

[İlk analiz](../08-user-guide/README.md) · [Teknik rehber](../04-architecture/technical-guide.md) · [Test kanıtları](../06-testing/final-test-evaluation.md)

## 1. Ön koşullar ve temiz kurulum

Komutlar macOS ARM64 üzerinde depo kökünden çalışır. Mevcut kullanıcı ortamını korumak için temiz bir kopya kullanın. Git ile alınan kopya geçmiş analizleri, anahtarları ve yorumlayıcıları içermez. [Python](../../backend/.python-version) 3.13.18 ve [Node.js](../../frontend/.node-version) 26.15.0 Lithium (npm 11.21.3) kurulu olmalı. Sistem Python'unu değiştirmeyin. Bu makinede python3.13 PATH üzerinde bulunmadığından ilk blok proje içindeki yerel yorumlayıcıyı da arar. Yeni makinede [backend kurulum notundaki](../../backend/README.md#yerel-çalıştırma) sürümü PATH üzerinden sağlayın.

```sh
(
  set -e
  cd backend
  py=python3.13
  if test -x .tools/cpython-3.13.18/bin/python3.13; then py=.tools/cpython-3.13.18/bin/python3.13; fi
  "$py" -c 'import platform; assert platform.python_version() == "3.13.18"'
  "$py" -m venv .venv
  .venv/bin/python -m pip install --only-binary=:all: --require-hashes -r requirements-dev.txt
  .venv/bin/python -m pip check
)
(
  set -e
  cd frontend
  node -p 'process.version + " " + process.release.lts'
  test "$(node -p process.versions.node)" = "$(cat .node-version)"
  npm ci --no-audit --no-fund
)
```

Standart kurulum paket depolarına erişebilir. Teslim kontrolünde yerel önbellek kullanıldı. Aynı çevrimdışı kurulum için pip install komutuna `--no-index --find-links=/tam/yol/wheels` ekleyin. Klasör coverage dahil kilitteki tüm wheel dosyalarını içermeli. npm tarafında `npm ci --offline --no-audit --no-fund` kullanın. Eksik paket veya hash uyuşmazlığında kurulumu durdurun. [Geliştirme kilidi](../../backend/requirements-dev.txt) test araçlarını da kapsar. Yalnız çalıştırmak için [üretim kilidi](../../backend/requirements.txt) yeterlidir. [npm kilidi](../../frontend/package-lock.json) ile npm ci, node_modules klasörünü yeniden kurar.

**Kilit denetimi.** Python çalışma kilidindeki 19 ve geliştirme kilidindeki 25 kaydın tümü sürüm ve SHA-256 içerir. npm v3 kilidindeki 82 kaydın 76’sı ayrı bütünlük özeti taşır. Diğer altısı isteğe bağlı @tailwindcss/oxide-wasm32-wasi paketinin içinde dağıtılan inBundle kayıtlarıdır. Üst arşivin SHA-512 özeti vardır. Platforma göre seçilen kurulumda 40 paket eklendi. Statik analizdeki 82 kayıt makinede kurulu paket sayısı olarak yorumlanmamalıdır.

## 2. Güvenli başlatma

İki ayrı terminali depo kökünde açın. İlkinde sunucuyu çalıştırın.

```sh
cd backend
unset GEMINI_API_KEY OPENAI_API_KEY PILOT_ENABLED OSS_DATABASE_PATH
OSS_AI_PROVIDER=disabled OSS_MAX_REGISTRY_REQUESTS=0 .venv/bin/python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

İkincisinde sağlık kontrolünü ve web arayüzünü başlatın.

```sh
cd frontend
unset GEMINI_API_KEY OPENAI_API_KEY
curl -fsS http://127.0.0.1:8000/health && npm run dev
```

Beklenen yanıt `{"status":"ok"}`. [Kontrol panelini](http://127.0.0.1:5173/) açın. [Vite](../../frontend/vite.config.ts) aynı kökenden gelen /health ve /api/v1/ isteklerini 8000'e iletir. Portlar doluysa mevcut süreçleri kapatmadan önce hangi uygulamanın çalıştığını kontrol edin. Tarayıcıya anahtar tanımlamayın. Her iki terminali Ctrl+C ile durdurun. Bu yerel geliştirme düzeni internete açık dağıtım için değerlendirilmedi.

## 3. Ayarlar ve kayıtlar

Temel akış için zorunlu ortam değişkeni yoktur. [Örnek dosya](../../backend/.env.example) otomatik okunmaz. Sunucu ortamındaki ayarlar başlangıçtan önce verilmelidir.

| Değişken | Varsayılan ve etkisi |
|---|---|
| OSS_DATABASE_PATH | backend/.data/analyses.sqlite3. Alternatif için yazılabilir mutlak dosya yolu verin. Başlatma örneğindeki unset satırından sonra ayarlayın. |
| OSS_MAX_JSON_BYTES, OSS_MAX_JSON_DEPTH | Dosya başına 8.388.608 bayt, derinlik 64 |
| OSS_MAX_SPDX_LENGTH, OSS_MAX_SPDX_TOKENS, OSS_MAX_SPDX_DEPTH | 4.096 karakter, 256 token, 32 düzey |
| OSS_MAX_REGISTRY_REQUESTS, OSS_REGISTRY_TIMEOUT_SECONDS, OSS_MAX_REGISTRY_RESPONSE_BYTES | İsteğe bağlı kayıt servisi için 24 istek, 5 saniye ve 262.144 bayt. Yukarıdaki güvenli başlatmada istek sınırı 0. |
| OSS_AI_PROVIDER, OSS_AI_MODEL | Sağlayıcı kapalı. Koşullu Gemini seçimi aşağıdadır. |
| OSS_AI_TIMEOUT_SECONDS, OSS_AI_CONTEXT_LIMIT, OSS_AI_OUTPUT_TOKENS | Web profili 20 saniye, 24.000 toplam bütçe, en çok 4.096 çıktı. Akademik süre ayarı web profiline taşınmaz. |

İlk veritabanı erişiminde [bağlantı katmanı](../../backend/app/infrastructure/analysis_database.py) dizini ve tabloları oluşturur, eksik bilgi tabanı sürümlerini kurar ve yabancı anahtarları etkinleştirir. Sağlık kontrolü tek başına bu adımı sınamaz. Geçmiş ekranını açın, bir analiz oluşturun, iki servisi yeniden başlatın ve aynı kaydı açın. Proje adları, paket konumları, kararlar ve açıklamalar yerel dosyada bulunabilir. Dosyayı paylaşmayın. Sunucu kapalıyken backend dizininde özel bir yedek alın.

```sh
umask 077
backup_dir=$(mktemp -d) &&
sqlite3 -readonly .data/analyses.sqlite3 ".backup '$backup_dir/analyses.sqlite3'" &&
sqlite3 -readonly "$backup_dir/analyses.sqlite3" 'PRAGMA integrity_check; PRAGMA foreign_key_check;'
```

Sağlıklı kopyada ok ve sıfır yabancı anahtar ihlali beklenir. Geçici klasör kalıcı arşiv değildir. Geri dönüşte özgün kaydın üzerine yazmadan OSS_DATABASE_PATH ile doğrulanmış kopyayı seçin.

## 4. Kayıtlı Gemini örneğini çağrı yapmadan açma

Bu adım sadece INT-006 kaydının bulunduğu bilgisayarda uygulanır. Normal backend'i durdurup depo kökünden aşağıdaki bloğu çalıştırın. İstemci açık kalabilir.

```sh
(
  set -e
  cd backend
  unset GEMINI_API_KEY OPENAI_API_KEY PILOT_ENABLED
  test -s .data/gemini-check.sqlite3
  review_dir=$(mktemp -d)
  sqlite3 -readonly .data/gemini-check.sqlite3 ".backup '$review_dir/review.sqlite3'"
  OSS_AI_PROVIDER=disabled OSS_MAX_REGISTRY_REQUESTS=0 OSS_DATABASE_PATH="$review_dir/review.sqlite3" .venv/bin/python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
)
```

[Kayıtlı açıklamayı](http://127.0.0.1:5173/analiz/591daaf7-baa6-4737-9889-53fcbb04a06a#aciklama) açın. Dört atfı inceleyin, **Yeni açıklama iste** düğmesine basmayın. Kopya yoksa [kılavuzdaki gerçek kayıt görüntüsünü](../08-user-guide/screens/recorded-explanation.png) kullanın. Normal geçmişe dönmek için sunucuyu durdurup 2. adıma dönün.

## 5. Koşullu sağlayıcı ayarı

Bu teslimde etkinleştirilmedi. [ADR-003](../adr/ADR-003-ai-and-rag-approach.md) koşulludur. Yeni canlı kullanım ayrıca onaylanırsa aşağıdaki sırayı izleyin.

1. Proje sahibi doğru Google AI Studio projesinde model erişimini, ücretsiz katmanı, ücret doğmayacağını ve kullanılabilir kotayı tekrar kontrol eder. Tarihî kullanım göstergesine dayanarak kalan kota varsaymayın. Belirsizlikte kapalı bırakın.
2. GEMINI_API_KEY değerini yalnız backend sürecinin güvenli ortamına verin. Komut satırına, örnek dosyaya, Vite ortamına veya loga yazmayın. Bu işlem için istemciyi anahtarın tanımlı olduğu kabuktan çalıştırmayın.
3. Yalnız doğrulanan koşullarda OSS_GEMINI_FREE_VERIFIED ve OSS_GEMINI_QUOTA_VERIFIED değerleri 1 olabilir. OSS_AI_PROVIDER için gemini, OSS_AI_MODEL için gemini-3.5-flash-lite, OSS_AI_BUDGET_MICROS için 0 kullanılır. Güvenli başlatmadaki anahtar silme ve disabled ayarını bu ayrı profil ile karıştırmayın. Sunucuyu aynı yetkili veri dosyasıyla başlatın.
4. [Yerel koruma](../../backend/app/infrastructure/provider_configuration.py) 24 saatlik pencerede bir denemeyi sınırlar. Harici faturalandırmayı doğrulamaz. Sınırı aşmak için dosya değiştirmeyin. Otomatik sağlayıcı geçişi yoktur. Kullanım sonrasında kapalı profile dönün. Akademik pilot ayrı ve durdurulmuş kalır.

## 6. Teslim kanıtı ve sınırlar

19 Aralık 2026 tarihinde e27cb82 arşivinden temiz geçici kopya, yeni sanal ortam ve çevrimdışı npm ci ile sınandı. pip check temiz, backend 348/348, frontend 29/29, tip kontrolü ve üretim derlemesi başarılı. npm fsevents 2.3.3 kurulum betiği için uyarı verdi. Ek izin verilmedi. [Regresyon komutları](../06-testing/README.md#aşama-09-grup-4).

Varsayılan portlar doluydu. Geçici Vite yapılandırmasında yalnız port ve vekil hedefi 5196/8026 olarak değiştirildi. npm run dev ve Uvicorn ile sağlık kontrolü geçti. Chrome'da 82 bağımlılık, bir rapor, sıfır AI denemesi ve SQLite bütünlüğü ok gözlendi. Önceki dört atıf ayrı kopyadan okundu. Bu kanıt [açık kabul koşullarını](../06-testing/final-test-evaluation.md) veya AC-039 hedef ortam onayını değiştirmez. Başka platformlar ve sıfır önbellekle ağdan kurulum sınanmadı.
