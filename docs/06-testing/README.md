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

## UI-010 — 16 Aralık 2026

**Ortam.** macOS, Node.js 26.4.0, npm 11.17.0. Başlangıçta 218 backend ve 25 frontend testi geçti. Ayrı dizinde aynı kilitle `npm ci --offline --no-audit --no-fund` 40 paket kurdu. npm, fsevents 2.3.3 kurulum betiği için izin uyarısı verdi. İzin değiştirilmedi. Son kaynaklarla temiz dizinde ve çalışma kopyasında 28 frontend testi, TypeScript ve üretim derlemesi geçti. [Form testi](../../frontend/tests/api.test.ts) ile [imleç ve 404 testleri](../../frontend/tests/screens.test.ts) eklendi.

**Tekrar düzeni.** Geçici SQLite ile gerçek FastAPI ve Vite kullanıldı. Registry kapalıydı. [Test sağlayıcısı ve v3 kilidi](../../backend/tests/test_explanations.py) kullanıldı. Boş geçmiş görüldükten sonra API-201 üzerinden test-0…test-10 adlı 11 manifest oluşturuldu. Her birinde pkg-0…pkg-20 için ^1.0.0 beyanı vardı. Tarayıcıda on ikinci kayıt için kilidin kök bağımlılıklarıyla aynı manifest, v3 kilidi, GPL-3.0-only, birleşik çalışma ve dağıtım seçildi. Canlı çağrı yapılmadı.

| İz | Gerçek tarayıcı gözlemi | Kapsam |
|---|---|---|
| UI-001–003 | Panel ve geçmişte yükleniyor ve boş durumları görüldü. Boş gönderim ve bozuk JSON ilk dosya alanına odaklandı. Hatalı dosya kaldırıldığında kalan uyarı ve odak kaybı düzeltildi, tekrar denendi. Geçerli çift özeti açtı. | AC-001, AC-032 |
| UI-004–006 | Kısmi nedenler, sürümler, MIT ve GPL maddeleri açıldı. Yalnız manifestte kilitli sürüm doğrulanmadı, teknik sonuç belirsiz ve politika inceleme gerektiriyor. Paketler ve politika 20+1 satırla ileri ve geri gezildi. | AC-006/019 için örnek, AC-032 |
| UI-007–008 | İlk istekte yükleniyor ve PROVIDER_TIMEOUT görüldü. Raporda kesinti, kapsam, sürümler ve karar bölümleri erişilebildi. Sonraki iki sahte yanıt sırasıyla kaynaklı metin ve INVALID_CITATION üretti. Ret sonrasında yayımlanan madde bağlantısı sayısı sıfırdı. Kısmi raporda MANIFEST_SCOPE_ONLY ve ayrı kararlar görüldü. | AC-025/030/032/033, TP-06/07 |
| UI-009 | Panelde beş kayıt, geçmişte 10+2 benzersiz kimlik. Önceki sayfa aynı sırayla döndü. İkinci sayfadan kayıt açıldı. Olmayan UUID için 404 ve geçmişe dönüş doğrulandı. | AC-034, AC-035 kısmi |
| UI-010 | 320, 390 ve 1280 CSS piksel genişliklerinde örnek görünümlerde sayfa genişliği ekranı aşmadı. Mobil panel ve masaüstü geçmiş görsel olarak okundu. Enter ile eylemler ve açılır bölümler çalıştı. Sayfa değişiminde geçmiş, bağımlılık ve politika başlıklarına odak dönüşü doğrulandı. | TV-009 arayüz bölümü |

**Kapanış değerlendirmesi.** UI-001–UI-010 geliştirme ve yerel doğrulama teslimi incelemeye hazır. Tam kabul açık. AC-003 ve AC-006 tüm varyantları, AC-019 bağımsız yanlış izin ölçümü, AC-030 tüm hata türleri ve AC-035 politika değişimi tarayıcıda tamamlanmadı. AC-021 canlı erişim, ADR-003, AC-031 bağımsız kalite, AC-036 performans, LTS ortam koşusu, fiziksel cihaz ve ekran okuyucu doğrulaması açık. Aşama 08 başlatılmadı.

## Aşama 08 Grup 1

16–17 Aralık 2026, macOS ARM64. UI-010 raporu ve yukarıdaki kayıtlar incelendi. Aşama 07 geliştirme ve yerel doğrulama kabulü alındı. Tam kabul açık.

| Görev | Deney ve gözlem |
|---|---|
| INT-001 | Başlangıçta 218 backend ve 28 frontend testi geçti. Ayrı sanal ortamda Python 3.13.18, SQLite 3.55.0, FastAPI 0.168.1 ve Pydantic 2.14.4 kullanıldı. İlk çevrimdışı kurulum coverage wheel dosyasını bulamadı. Her iki yerel wheel dizini verilince hash denetimli kurulum geçti. Node 26.15.0 Lithium ve npm 11.21.3 ile temiz npm ci, 28 test, tip kontrolü ve Vite derlemesi geçti. fsevents betik izin uyarısı alındı, izin değişmedi. İstemci kaynaklarında ve derlemede sağlayıcı adresi veya anahtar değişkeni bulunmadı. |
| INT-002 | Geçici SQLite, FastAPI 8018, geliştirme 5188 ve derleme önizlemesi 4188 yalnız yerel arayüzde çalıştı. İki proxy üzerinden sağlık ve geçmiş okundu. İlk tarayıcı yüklemesi kesildi, sıfır kayıt doğrulandı. Gerçek istemci fonksiyonlarıyla yükleme ve API-201–208 veri akışı, ardından önizleme tarayıcısında yeni yükleme, rapor ve iki ayrı geçmiş kaydı doğrulandı. Üretim dağıtımı yapılmadı. |
| INT-002 | frontend npm dosyaları, v3, GPL-3.0-only, birleşik dağıtım, Registry kapalı. OPTIONAL_PEER_ABSENT nedeniyle kısmi sonuç. 82 bağımlılık ve politika kaydı sayfa sayfa raporla eşleşti. React 19.2.9 doğrudan, MIT, CONDITIONAL ve REVIEW arayüzde doğrulandı. SPDX 3.29.0, kb-1.1.0, compatibility-1.0.1 ve POL-EX-001@0.1 korundu. FastAPI süreci yeniden başlatılınca ilk rapor bayt düzeyinde aynı kaldı. SHA-256 değeri 87e24aec0ca884a178076dd74596573e9fe8d9b9cacf4e2b466f1c68fe27e8fb. |
| INT-003 | Gerçek proje açıklaması CONTEXT_LIMIT ile sağlayıcı öncesinde engellendi. Koruma gevşetilmedi. Küçük v3 test girdisiyle sahte başarı, kesinti ve geçersiz atıf ayrı sınandı. Ücretli çağrı yok. [Koşullar ve tahminler](../../backend/README.md#int-003--canlı-bağlantıya-hazırlık). |

[Entegrasyon testleri](../../backend/tests/test_system_integration.py) gerçek kilit, değişen test politikası ve yeniden açılan SQLite üzerinden eski raporu denetler. İlk koşuda üç vaka değişmesi gereken aiStatus alanını sabit bekledi. DES-005 doğrultusunda beklenen geçiş açıkça sınandı, diğer alanların eşitliği korundu. Dört yeni test ve toplam 222 backend testi geçti. [Sekiz uç testi](../../backend/tests/test_ai_publication.py) dahil. Backend dizininde `.venv/bin/python -m pytest -q -W error tests/test_system_integration.py` ile tekrarlanır. Tam kabul, canlı hesap yetkisi, bağımsız ölçümler ve büyük bağlamda açıklama açık.

## Aşama 08 Grup 2

17 Aralık 2026. Başlangıçta 222 backend ve 28 frontend testi geçti. Son koşuda 239 backend ve 28 frontend testi, tip kontrolü ve üretim derlemesi geçti. [17 yeni test](../../backend/tests/test_gemini_integration.py) backend dizininde `.venv/bin/python -m pytest -q -W error tests/test_gemini_integration.py` ile ağsız çalışır.

| İz | Kanıt ve sınır |
|---|---|
| INT-004 | MockTransport ile URL, istek başlığı, kapalı JSON şeması, yönlendirme engeli, erişim, ücret ve kota kapıları sınandı. OpenAI regresyonları korundu. |
| INT-005 | Gerçek 82 paketli dosya çiftinde 66 koşullu, 16 belirsiz sonuç. 204 kaynak kaydı zaten erişimde tekilleşiyordu. Şimdi girişte 7 benzersiz kök ve çapraz referansla toplam 8 madde, 200 yükümlülükten 5 farklı madde/eylem/ifa üçlüsü elde edildi. Önceki 20.864 + 4.096 = 24.960 üst tahmini 24.000 sınırını aşıyordu. tr-1.1 kısa yönerge ve gerektiğinde tek Türkçe ifade seçeneğiyle 19.858 + 4.096 = 23.954 oldu. Bunlar gerçek sağlayıcı token sayımları değildir. |
| INT-005 | Tek sahte çağrıda 8 pasajın içeriği, kimliği ve atıf kümesi doğrulandı. Bölme gerekmedi. Zorunlu çapraz referanslar ve istisnalar elenmez. Daha dar sınırda çağrı yapılmadan CONTEXT_LIMIT oluştu. Bu dosya çifti her olası istisnayı kapsamaz. |
| INT-006 sahte başarı | Küçük MIT denemesi ve gerçek dosyalarla sahte Gemini JSON yanıtı doğrulandı. Türkçe izinli metin, atıf kapsamı, değişmeyen teknik ve kurum kararları kontrol edildi. |
| INT-006 kota ve ret | Sahte 429 → UNAVAILABLE / PROVIDER_QUOTA. İkinci deneme yerelde engellendi. Eksik çıktı, sahte madde, karar dayatması ve fazladan politika alanı REJECTED oldu. Temel rapor korundu. |
| INT-006 gerçek erişim | Bu süreçte anahtar yok. Yerel erişim kontrolü BLOCKED döndü. Google isteği, gerçek 429, canlı başarılı veya reddedilmiş yanıt yok. [Kullanıcı terminali adımları](../../backend/README.md#gemini-ücretsiz-denemesi). AC-021, AC-031 ve ADR-003 açık. |

## Aşama 08 Grup 3

17 Aralık 2026 · INT-006 canlı bağlantı kanıtı ve INT-007–009 incelemesi

**Gerçek çağrı.** Kullanıcı kendi terminalinde Google Gemini `gemini-3.5-flash-lite` ile `591daaf7-baa6-4737-9889-53fcbb04a06a` analizini çalıştırdı. Sonuç SUCCEEDED, Türkçe yapılandırılmış JSON, teknik CONDITIONAL ve kurum REVIEW. Dört iddianın kaynakları MIT permission-notice ile GPL-3.0-only madde 4, 5 ve 6. Bu grupta yeni canlı çağrı yapılmadı. Hesap kotası ve fatura bilgisi gözlemlenmedi.

**INT-007.** Yerel SQLite kaydının geçici kopyasında API-207 ve API-208 açıklamaları eşitti. Dört atfın madde kimliği, SPDX kimliği, belge sürümü, madde anahtarı ve resmî adresi KnowledgeReader üzerinden getirilen kayıtlarla eşleşti. Üretim derlemesinde geçmişten açılan açıklama ile raporda Türkçe metin ve dört bağlantı görüldü. Saklanan sürümler SPDX 3.29.0, kb-1.1.0, compatibility-1.0.1 ve POL-EX-001@0.1 idi. Bu kontrol, iddiaların bağımsız hukuki değerlendirmesini kapsamaz.

Ayrı analizde frontend manifesti ve kilidi API-201 ile yüklendi. Tarayıcıda geçmiş, ayrıntılar, bağımlılıklar, politika, açıklama isteme ve rapor kontrol edildi. Gerçek Gemini adaptörünün HTTP taşıması sahtedir. 82 bağımlılıkta 66 CONDITIONAL, 16 UNKNOWN, 82 REVIEW ve 8 kaynak görüldü. OPTIONAL_PEER_ABSENT nedeniyle analiz kısmi kaldı. [Grup 2 bağlam hesabı](#aşama-08-grup-2) için zorunlu pasajların tamamı korundu. 4.200 sınırında çağrı yapılmadan BLOCKED / CONTEXT_LIMIT döndü, rapor ile kararlar korundu.

**INT-008.** [Gemini testleri](../../backend/tests/test_gemini_integration.py) 21/21 geçti. HTTP 429, zaman aşımı ve 503 için UNAVAILABLE, bozuk dış JSON, geçersiz model JSON'u ve sahte atıf için REJECTED doğrulandı. Yanıt yayımlanmadı, rapor erişilebilir kaldı. Her vakada tek gönderim ve yerel tekrar engeli sınandı. Bunlar Google kesintisi gözlemi değildir. Yeni uygulama örneğinde sağlayıcı kapalıyken geçmiş açıklama ve sürümler okundu, yeniden etkinleştirmede yerel kota korundu. İlk test taslağı değişmesi gereken aiStatus alanını sabit bekledi. Düzeltilen test NOT_REQUESTED → SUCCEEDED geçişini ve kalan analiz alanlarının eşitliğini ayrı doğrular.

**INT-009.** Depo kökünde `backend/.venv/bin/python -m pytest -q -W error backend/tests` ile 239 regresyon ve 4 yeni test geçti. Frontend dizininde Node.js 26.15.0 ile `npm test` 28/28, `npm run typecheck` ve `npm run build` başarılı. OpenAPI altında sekiz analiz işlemi korundu. Frontend kaynaklarında ve üretim çıktısında sağlayıcı anahtar değişkenleri ve Gemini servis adresi bulunmadı.

AC-021 için gerçek küçük örnek ve rapor kanıtı mevcut. Tarayıcıdan Google'a yeni istek ve büyük örnekle canlı üretim sınanmadı. AC-031 için bağımsız kaynak doğruluğu ve kaynağa dayalılık ölçümleri, RES-014 üç kollu deney ve tam kabul açık.
