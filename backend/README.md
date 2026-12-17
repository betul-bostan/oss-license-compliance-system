# Backend

Backend, statik npm analizi, isteğe bağlı sürüme özgü Registry erişimi, SPDX normalizasyonu, kaynaklı uyumluluk değerlendirmesi, SQLite geçmişi, raporlama ve doğrulanmış AI alıntıları sunar. [Modül sözleşmeleri](../docs/04-architecture/modular-layered-architecture.md) ve [npm algoritması](../docs/05-design/manifest-dependency-analysis-design.md).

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
- `package.json` ve kök `package-lock.json` v2/v3 desteklenir. Manifest-only analizde çözülmüş sürüm ve konum boştur. Kilitli paketler analiz içi konum anahtarlarıyla ayrılır. Kalıcı kayıt sırasında DD-02 kurallarına göre analiz içi UUID atanır.
- npm aralığı için sabitlenmiş `node-semver` Python portu kullanılır. Doğrulama, en yakın paket konumundaki mevcut kilit sürümüyle sınırlıdır. Etiket, alias, link ve çözülemeyen aralık kesin sürüm ilişkisi üretmez. Genel npm kökeni ayrı bir kanıttır. Hassas URL ve yol içerebilecek belirteçler çıktıdan çıkarılır.
- Örnekleri çalıştırmak için `.venv/bin/python -m pytest tests/test_manifest.py tests/test_npm_analysis.py tests/test_npm_semver.py` kullanılabilir. Fikstürler yereldir.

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
- `assess_analysis`, teknik bulgu ve kurum kararını ayrı döndürür. `POL-EX-001@0.1` temsili politikadır. İç kullanım olguları, özel hedef lisans ve ifa kayıtları yalnız doğrulanmış kanıtla girilir. Gerçek kurum politikası ile ek madde ve istisnalar sonraki doğrulama kapsamındadır.

Çevrimdışı kontrol için çalıştırın.

```sh
.venv/bin/python -m pytest -q -W error tests/test_knowledge.py tests/test_compatibility.py
.venv/bin/python -m pytest -q -W error
```

## Analiz, geçmiş ve rapor

Varsayılan kayıt yolu `backend/.data/analyses.sqlite3` dizinindedir. `OSS_DATABASE_PATH` ile farklı yerel bir dosya seçilebilir. `POST /api/v1/analyses` isteği `manifest` ve/veya `lockfile` dosyasını, isteğe bağlı `options` JSON alanını kabul eder. Ağsız analiz varsayılandır. Registry erişimi `registryEnrichment: true` ayarıyla istenir. Multipart ayrıştırması için Starlette ile uyumlu `python-multipart 0.0.34` wheel’i iki bağımlılık kilidinde SHA-256 ile sabitlenmiştir.

```sh
fixture_dir=$(mktemp -d)
printf '%s\n' '{"name":"demo","dependencies":{"example":"1.0.0"}}' > "$fixture_dir/package.json"
curl -fsS -i -F "manifest=@$fixture_dir/package.json" http://127.0.0.1:8000/api/v1/analyses
curl -fsS http://127.0.0.1:8000/api/v1/analyses
```

Oluşturma yanıtı HTTP 201 ve `Location` başlığı döndürür. Başlıktaki yola `/report` ekleyerek raporu, `/dependencies` ve `/policy` ekleyerek sayfalı ayrıntıları alın. `GET /api/v1/analyses` analiz geçmişini döndürür. Analiz, bağımlılıklar, ilişkiler, lisans kanıtı, teknik ve kurum kararları ile rapor tek SQLite işlemiyle saklanır. Kaydetme başarısız olursa işlem geri alınır. Her analiz SPDX, bilgi tabanı, kural ve politika sürümünü korur. Teknik sonuç ile kurum kararı ayrı alanlardadır. AI durumu raporun erişilebilirliğini etkilemez. [REST sözleşmesi](../docs/05-design/api-design.md), [SQLite şeması](app/infrastructure/analysis_schema.sql).

## Sağlayıcı ve kaynaklı açıklama

Güncel aday için [Gemini denemesine](#gemini-ücretsiz-denemesi) bakın. OpenAI adaptörü korunuyor. 15 Aralık 2026’da `gpt-6-luna` kimliği, Responses API ve JSON Schema desteği doğrulandı. Standart kısa bağlam tarifesi 272 bin tokena kadar bir milyon metin tokenı başına 0,10 USD girdi ve 0,50 USD çıktı. Önbellek okuma 0,01 USD, 30 dakika yazma 0,125 USD, 12 saat yazma 0,25 USD. Yerel rezervasyon üst sınırları girdide en az 250.000 ve çıktıda 500.000 mikro USD/1 milyon tokendır. Bu değerler harcama kaydı değildir. Hesap yetkisi, bütçe ve gerçek yanıt doğrulaması açık olduğundan ADR-003 koşullu ve canlı sağlayıcı varsayılan olarak kapalıdır. [Model](https://developers.openai.com/api/docs/models/gpt-6-luna), [tarife](https://developers.openai.com/api/docs/pricing), [yapılandırılmış çıktı](https://developers.openai.com/api/docs/guides/structured-outputs), [Responses API](https://developers.openai.com/api/reference/resources/responses/methods/create).

- `POST /api/v1/analyses/{analysisId}/explanations` gövdesiz açıklama denemesi açar. `GET /api/v1/analyses/{analysisId}/explanations/latest` son durumu döndürür. Sağlayıcı, anahtar ve bütçe yalnız sunucudan yapılandırılır. İsteğe yalnız doğrulanmış açık lisans pasajları ve teknik durum sayıları eklenir. [Yapılandırma alanları](.env.example).
- Yeni analizlerde `kb-1.1.0` ve `compatibility-1.0.1` kullanılır. Yeni kural sürümünde birleşik ve dağıtılan MIT/Apache → GPLv3 örneklerinde dağıtım biçimi eksikse kaynak ve nesne kodu yolları koşullu kalır. Kurum değerlendirmesi bağımsızdır. Önceki bilgi tabanı sürümü tarihî kayıtlar için korunur.
- 50 pasajın SPDX yayım kopyasındaki satır aralıkları ve SHA-256 değerleri doğrulandı. SPDX kimliği, belge sürümü ve madde anahtarı kullanılır. Gerekli çapraz referanslar eklenir. Kararlı madde kimliği ve metnin SHA-256 özeti denetlenir. Atıf kimliği geçerli olsa bile pasaj iddiayı desteklemiyorsa açıklama reddedilir. Türkçe açıklamalar kaynak maddelerine bağlı kontrollü ifadelerle sınırlıdır. Bağımsız kalite ölçümü açık. [Güncel lisans verisi](app/infrastructure/knowledge_data/seed-rag.json), [önceki sürüm](app/infrastructure/knowledge_data/seed.json).
- Geçerli bağlam ve bütçe olduğunda istekten önce rezervasyon alınır. Kesinti veya doğrulama hatasında temel rapor korunur. Yarım kalan deneme, ilgili çalışan sürecin durduğu doğrulandıktan sonra `retire_abandoned` ile sonlandırılabilir. Kesinleşmemiş masraf bütçe hesabında tutulur. Bağlam ve çıktı varsayılanları sırasıyla 24.000 ve 4.096 tokendır. Nihai kabul eşikleri açıktır. [Rezervasyon işlemleri](app/infrastructure/explanation_attempts.py).

```sh
.venv/bin/python -m pytest -q -W error tests/test_analysis_api.py tests/test_explanations.py
.venv/bin/python -m pytest -q -W error
```

## Türkçe açıklama ve yayın doğrulaması

`tr-1.1` istemi teknik durum sayılarını, doğrulanmış resmî pasajları ve her maddeye özel Türkçe ifade seçeneklerini taşır. Model sıralamayı ve ifadeyi seçer. Sunucu yükümlülük kodunu maddeyle karşılaştırır, ifa durumunu korur ve kurum kararını yerel kayıttan özetler. Teknik ve politika sayıları analiz genelindedir. Bilinmeyen kayıtlar için madde yorumu üretilmez. [İstem](app/application/llm_port.py), [doğrulayıcı](app/application/rag_context.py).

Pydantic 2 kapalı şemayı denetler. Her kaynak tam bir kez işlenir. Önceki sağlayıcı biçimindeki eksiksiz alıntı aynı maddeye bağlı Türkçe ifadeye dönüştürülür. Kaynak sürümü, pasaj özeti ve karar verileri model çağrısından sonra yeniden okunur. Eksik veya ilgisiz atıf, ek talimat, desteklenmeyen iddia ve özet uyuşmazlığı yayını durdurur. Deneme, açıklama ve atıflar birlikte sonuçlandırılır. Yerel sınır 16 maddedir.

Çekirdek ölçümü için yalnız geliştirme ortamına Apache-2.0 lisanslı coverage.py 7.10.7 eklendi. ARM64 wheel özeti geliştirme kilidindedir. Yerel HTTP testi geçici bir geri döngü portu ve geçici SQLite dosyası kullanır. [Ölçüm komutları ve sonuçlar](../docs/06-testing/README.md).

## INT-003 — Canlı bağlantıya hazırlık

Bu bölüm önceki OpenAI seçiminin tarihçesidir. INT-004 sonrasında bu adımları uygulamayın. 17 Aralık 2026 için [model kartı](https://developers.openai.com/api/docs/models/gpt-6-luna) ve [standart tarife](https://developers.openai.com/api/docs/pricing) kontrol edildi. Ücretsiz katman desteklenmiyor. Projenizin ücretli API erişimini ve model iznini ayrıca kontrol edin. ChatGPT aboneliği bu erişimin kanıtı değildir. Birincil adayın hesap veya bütçe açısından elendiğine dair kanıt yok. Alternatif sağlayıcıya geçilmedi.

1. [OpenAI API anahtarları](https://platform.openai.com/api-keys) ekranında proje seçin. Yalnız gereken Responses yazma yetkisini vererek kişisel bir proje anahtarı oluşturun. Anahtarı parola yöneticisine kaydedin. Sohbete, Git'e, ekran görüntüsüne, istemciye veya VITE_ değişkenlerine koymayın.
2. Ayrı bir backend terminalinde zsh ile aşağıdaki komutları tek tek girin. Gizli istemde anahtarı yapıştırın. Anahtar komut geçmişine yazılmaz. İzleme kapalı olmalı.

```zsh
unsetopt xtrace
export OSS_AI_PROVIDER=disabled
read -rs 'OPENAI_API_KEY?API anahtarını girin: '
echo
export OPENAI_API_KEY
[[ -n "$OPENAI_API_KEY" ]] && echo 'Anahtar tanımlandı'
```

3. Bu kontrol yalnız değişkenin dolu olduğunu gösterir. Uygulama ayarları aynı süreç ortamından okunur. [.env.example](.env.example) otomatik yüklenmez. İş bitince `unset OPENAI_API_KEY` çalıştırın ve ilgili sunucuyu kapatın. Sızıntıda anahtarı iptal edin. [Anahtar güvenliği](https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety).
4. **Bu aşamada durun.** [ADR-003](../docs/adr/ADR-003-ai-and-rag-approach.md) koşulları, veri paylaşımı ve harcama onayı olmadan sağlayıcıyı açmayın. Sunucuda OSS_AI_ACCESS_VERIFIED, OSS_AI_MODEL_VERIFIED ve OSS_AI_COST_VERIFIED varsayılan olarak kapalı kalır. Onaylı koşuda ayrıca saat dilimli dönem başlangıcı ve bitişi, mikro USD bütçe, tarife referansı ve bir milyon token için girdi/çıktı üst ücretleri gerekir. [Yapılandırma denetimleri](app/infrastructure/provider_configuration.py).

[Adaptör](app/infrastructure/openai_provider.py) gpt-6-luna için Responses API, Bearer, standart hizmet, reasoning effort none, store=false ve katı JSON şeması kullanır. Model kartı bu akıl yürütme seçeneğini ve yapılandırılmış çıktıyı destekliyor. Adaptör dönen model kimliğini birebir denetler. Hesap izni, gerçek kimlik ve Türkçe yanıt canlı doğrulama bekler.

### Maliyet varsayımı

Kısa bağlamda önbelleksiz tahmin (USD) = (0,10 × girdi tokenı + 0,50 × çıktı tokenı) / 1.000.000. 4.000 girdi ve 1.000 çıktı için **0,0009 USD**. [RES-014](../docs/01-domain-research/ai-evaluation-plan.md) vaka ve tekrar sayısını henüz sabitlemedi. Örnek 30 vaka × 3 tekrar × 2 model kolu = 180 istek, **0,162 USD**. Kural kolu model çağrısı yapmaz. Aynı ortalama varsayıldı. Vergi, tekrar denemesi, önbellek ve hesap yükleme koşulları hariçtir.

24.000 bağlam sınırı, 4.096 çıktı ve 19.904 girdi üst tahmininde 0,25 ve 0,50 USD/milyon ile yerel rezervasyon en çok 7.024 mikro USD/istek, aynı sınırlarla 180 istekte 1,26432 USD olur. Bu tutar fatura veya bütçe onayı değildir. Kesin tüketim bilinmezse rezervasyon mutabakat bekler.

## Gemini ücretsiz denemesi

INT-004–006 için aday `gemini-3.5-flash-lite`. OpenAI ayarlarını kullanmayın. [Google model kartında](https://ai.google.dev/gemini-api/docs/models/gemini-3.5-flash-lite) standart metin girdisi ve çıktısı ücretsiz katmanda ücretsiz listelenir. Bu bilgi belirli bir projenin katmanını kanıtlamaz.

1. Anahtarın bağlı olduğu projeyi [AI Studio](https://aistudio.google.com/api-keys) üzerinde seçin. [Faturalandırma](https://ai.google.dev/gemini-api/docs/billing) durumunun Free Tier olduğunu, ücretli hesaba bağlı olmadığını ve isteniyorsa proje doğrulamasının tamamlandığını kontrol edin. Faturalandırma açmayın.
2. [Etkin limitlerde](https://aistudio.google.com/rate-limit) bu modelin erişimini, dakika ve gün başına en az bir kullanılabilir isteği ve yeterli girdi tokenını kontrol edin. [Kota proje genelindedir](https://ai.google.dev/gemini-api/docs/rate-limits). Emin değilseniz durun. Ücretsiz hizmette içerik ürün iyileştirmede kullanılabilir. Yalnız küçük, herkese açık örneği kullanın.
3. Anahtarın dışa aktarıldığı terminalde depo kökünden aşağıdaki komutları uygulayın. Anahtarı yazdırmayın veya paylaşmayın. Son komut yalnız yukarıdaki iki kontrol olumluysa çalıştırılmalıdır. Bayraklar sizin teyidinizdir. Sağlayıcı hesabını sorgulamaz, ücretli anahtarı teknik olarak ayırt edemez.

```sh
cd backend
.venv/bin/python -c 'import os,sys; sys.exit(0 if os.getenv("GEMINI_API_KEY") else "Anahtar erişilemiyor")'
OSS_AI_PROVIDER=gemini OSS_AI_MODEL=gemini-3.5-flash-lite OSS_GEMINI_FREE_VERIFIED=1 OSS_GEMINI_QUOTA_VERIFIED=1 .venv/bin/python -m app.gemini_check
```

[Deneme](app/gemini_check.py) Registry kapalı tek MIT bağımlılığını GPL-3.0-only hedefiyle yerel API üzerinden analiz eder. Ayrı `.data/gemini-check.sqlite3` dosyasında kararları önce ve sonra karşılaştırır. Kalıcı sunucuyu etkinleştirmez. Yalnız komut süresince en fazla bir üretim isteği yapılabilir. Yerel sınır veritabanı başına son 24 saatte bir denemedir. Başarısız gönderimler de sayılır. Farklı veritabanlarında ortak Google kotası ölçülemez. Otomatik yeniden deneme ve sağlayıcı değişimi yoktur.

- SUCCEEDED durumunda analiz kimliğini, Türkçe iddiaları ve kaynak maddelerini kontrol edin. Bağımsız kalite ölçümü ayrıca gereklidir.
- BLOCKED yerel engeldir. LOCAL_REQUEST_LIMIT Google yanıtı değildir. UNAVAILABLE ve PROVIDER_QUOTA HTTP 429'u gösterir. Yeniden göndermeden önce kotayı kontrol edin. REJECTED doğrulanamayan içeriği yayımlamaz.
- [Gemini adaptörü](app/infrastructure/gemini_provider.py) yalnız sabit HTTPS adresine x-goog-api-key başlığıyla gider. Anahtar URL'ye, kullanıcı arayüzüne ve veritabanına taşınmaz. [generateContent](https://ai.google.dev/api/generate-content) için generationConfig.responseFormat.text içinde APPLICATION_JSON ve kapalı şema gönderilir. Tek tamamlanmış model yanıtı ile iddia şeması ayrı Pydantic kontrollerinden geçer.

## Gemini kaydını web arayüzünde kontrol etme

Yeni istek göndermeden önceki terminal denemesini görmek için 8000 ve 5173 portlarının boş olduğu ortamda depo kökünden iki ayrı terminal kullanın. İlk komutlar özgün kaydı korumak için özel bir geçici klasöre kopyalar. Terminali kapattıktan sonra kopyayı saklamayın.

```sh
cd backend
review_dir=$(mktemp -d) &&
sqlite3 -readonly .data/gemini-check.sqlite3 ".backup '$review_dir/review.sqlite3'" &&
OSS_AI_PROVIDER=disabled OSS_DATABASE_PATH="$review_dir/review.sqlite3" .venv/bin/python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

```sh
cd frontend
unset GEMINI_API_KEY OPENAI_API_KEY
npm run dev
```

[Geçmiş](http://127.0.0.1:5173/gecmis) üzerinden 591daaf7 ile başlayan analizi açın. AI Açıklaması ve Rapor ekranlarında dört maddeyi, Koşullu ve İnceleme gerekli sonuçlarını karşılaştırın. Yeni açıklama istemeyin.

**İsteğe bağlı canlı web kontrolü.** Önceki sunucuyu durdurun. Yalnız [ücretsiz katman ve kota kontrolleri](#gemini-ücretsiz-denemesi) yenilendiyse ve son gönderimden 24 saat geçtiyse anahtarın tanımlı olduğu backend terminalinde aşağıdaki komutu çalıştırın. Denemeyle aynı veritabanını kullanın. Anahtarı Vite ortamına, komut satırına veya günlük dosyasına koymayın.

```sh
OSS_DATABASE_PATH="$PWD/.data/gemini-check.sqlite3" OSS_AI_PROVIDER=gemini OSS_AI_MODEL=gemini-3.5-flash-lite OSS_AI_BUDGET_MICROS=0 OSS_GEMINI_FREE_VERIFIED=1 OSS_GEMINI_QUOTA_VERIFIED=1 .venv/bin/python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Yeni, küçük ve herkese açık bir MIT örneğinde hedef GPL-3.0-only, birleşik çalışma ve dağıtım seçin. Registry kapalıyken AI Açıklaması ekranında bir kez istek gönderin. Kararları raporla karşılaştırın. Hata halinde tekrar göndermeyin ve sunucuyu durdurun. Bu adım gerçek kota tüketir. Ücret veya erişim belirsizse yalnız kayıtlı sonucu inceleyin.
