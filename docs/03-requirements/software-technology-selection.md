# Yazılım teknolojisi seçimi

| Alan | Değer |
|---|---|
| Doküman kimliği | SCP-004 |
| Başlık | Yazılım teknolojisi seçimi |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-14 |
| Güncellenme tarihi | 2026-12-14 |

## Amaç

npm bağımlılıklarını inceleyecek, Türkçe rapor üretecek ve AI açıklamasını destekleyecek düşük işletim yüküne sahip teknoloji kombinasyonunu belirlemek.

## Kapsam

Arka uç, web istemcisi, veri saklama, API sözleşmesi, test ve uygulama mimarisi. Teknoloji ailesi önerisi ADR-002’dedir. Kurulum, birebir paket kilitleme ve uygulamalı uyumluluk testi yapılmadı.

## Girdiler

SCP-001–SCP-003, RES-012–RES-014, BEN-006, CR-001, yerel araç kontrolü ve resmî yayın metadata’sı.

## Yöntem

Alternatifler geliştirme süresi, öğrenme yükü, AI entegrasyonu, test edilebilirlik, bakım, donanım ve maliyet üzerinden nitel değerlendirildi. Uyumluluk, yayımlanmış sürüm aralıklarının kesişimi ve üreticilerin kılavuzuyla kontrol edildi.

## Bulgular veya teknik açıklama

### Önerilen sürüm ailesi ve lisanslar

| Teknoloji | Önerilen taban çizgisi ve bağımlılık | Lisans veya statü | Kaynak |
|---|---|---|---|
| Python | CPython 3.13.x. Uygulama ve test çalışma zamanı. Resmî sürüm çizelgesinde güvenlik bakımı Ekim 2029’a kadar listeleniyor. | PSF License Agreement ve dağıtımdaki bileşen bildirimleri. | SRC-167, SRC-168 |
| FastAPI | 0.x, 0.128.0 veya üstü. Referans 0.128.0 Python ≥3.9 ve Pydantic ≥2.7.0 ister. | MIT | SRC-169 |
| Pydantic | 2.x, başlangıç uyumluluk örneği 2.12.5. Bu sürüm Python ≥3.9 ister. | MIT | SRC-170 |
| React | React ve React DOM 19.2.x, aynı yama sürümü. | MIT | SRC-171, SRC-172 |
| TypeScript | 5.9.x, referans 5.9.3. İstemci tip kontrolü ayrı yürütülür. | Apache-2.0 | SRC-173 |
| Vite | 8.x, Node.js 26 LTS hattı. Vite 8.0.0 metadata’sı Node ^20.19.0 veya ≥22.12.0 kabul eder. Resmî React eklentisinin Vite 8 ile uyumlu 6.x hattı kullanılır. | MIT | SRC-174, SRC-175, SRC-176 |
| Tailwind CSS | 4.x, çekirdek ile aynı sürümde resmî Vite eklentisi. İncelenen 4.3.5 eklentisinin peer aralığı Vite 8’i kapsar. Modern tarayıcı tabanı gerektirir. | MIT | SRC-177, SRC-178, SRC-179 |
| SQLite | Python standart kütüphanesindeki `sqlite3` üzerinden SQLite 3. CPython 3.13 modülü en az 3.15.2 ister. Dağıtıma bağlı gerçek sürüm ayrıca kaydedilir. | SQLite çekirdeği kamu malı. | SRC-180, SRC-181 |
| REST | HTTP/JSON uçları için mimari stil. | Paket sürümü veya yazılım lisansı uygulanamaz. | SRC-182 |
| OpenAPI | FastAPI’nin ürettiği OpenAPI 3.1.0, API sözleşmesi. | OAI spesifikasyon deposu Apache-2.0. | SRC-183, SRC-184, SRC-185 |
| Pytest | 9.x. Referans 9.0.2 Python ≥3.10 ister. | MIT | SRC-186 |

Uygulamayı çalıştırmak için ASGI sunucusu olarak minimal Uvicorn (BSD-3-Clause) önerilir. React DOM ve resmî Vite/Tailwind eklentileri, seçili istemcinin çalışma ve derleme ihtiyaçlarını karşılar. Girdi yollarında JSON gövde tercih edilebilir. Ayrı multipart, ORM, görev kuyruğu ve tarayıcı test çatısı seçilmedi. Kesin yama sürümleri geliştirme ortamı kurulurken güncel güvenlik düzeltmeleri ve bağımlılık çözümlemesi kontrol edilerek sabitlenir. Bu tablodaki referans sürümler çalışan bir kilit dosyası değildir. [SRC-169, SRC-175, SRC-187]

### Alternatifler ve ödünleşimler

| Alternatif | Geliştirme süresi ve öğrenme | AI ve test | Bakım, donanım ve maliyet |
|---|---|---|---|
| FastAPI/Pydantic veya Flask, Django, Node.js/Express | FastAPI istek/yanıt şemasıyla API sözleşmesini aynı geliştirme akışında tutar. Flask veya Express ile şema/doğrulama için ayrıca seçim gerekir. Django’nun hazır yönetim işlevlerinin ilk akışta kullanımı sınırlı. | Python katmanında kural, sağlayıcı adaptörü ve test örnekleri ayrı doğrulanabilir. Express, TypeScript’i ortak dil yapabilir. AI sağlayıcısının HTTP sözleşmesi arka uca bağlı değildir. | Küçük tek servis ve sınırlı paket sayısı bakım yükünü azaltır. Dış AI maliyetini framework belirlemez. |
| React/TypeScript/Vite/Tailwind veya düz HTML/CSS/JS, Vue/Vite | Düz arayüz daha az öğrenme ister. React bileşenleri paket tablosu, kanıt ve analiz geçmişi için tekrar kullanılabilir. Vue uygulanabilir. İlk teslimde iki framework öğrenmeye gerek yok. | TypeScript, API alanları için derleme zamanı kontrolü sağlar. Sunucudaki Pydantic, çalışma zamanı doğrulamasını üstlenir. AI açıklaması bir arayüz çıktısıdır. | Tailwind ayrı bir tarayıcı çalışma zamanı istemez. Modern tarayıcı gereksinimi ve frontend bağımlılık güncellemeleri izlenir. |
| SQLite veya PostgreSQL, düz JSON | SQLite analizin ve geçmişin ilişkisel, işlemsel saklanmasını ayrı servis olmadan sağlar. Düz JSON’da sorgu ve bütünlük ek iş olur. | SQLite dosyası izole test senaryolarına elverişlidir. PostgreSQL yoğun eşzamanlı yazma ve çok kullanıcılı işletim için değerlidir. | Yerel tek düğümde SQLite düşük işletim yüküne sahiptir. Uzaktan erişim veya yoğun eşzamanlı yazma gerekirse PostgreSQL yeniden değerlendirilir. |
| Modüler monolit veya mikroservisler | Tek arka uç dağıtımı iş akışı ve hata senaryolarını azaltır. Ayrı servisler ek dağıtım ve öğrenme yükü doğurur. | Kural motoru ve AI adaptörü arayüz üzerinden ayrı test edilebilir. Model kesintisi uygulama servis katmanında tutulur. | Tek dağıtımda gözlem, veri tutarlılığı ve barındırma daha kolaydır. Ayrı hizmet ihtiyacı gerçek işletim kısıtıyla yeniden değerlendirilir. |

### Katmanlar ve yerel araç kontrolü

Arayüz REST üzerinden uygulama servis katmanına bağlanır. Uygulama katmanı analiz akışını yürütür. Alan katmanı normalizasyon, uyumluluk ve politika kurallarını taşır. SQLite, npm metadata ve AI sağlayıcısı adaptörleri altyapı katmanındadır. Geliştirmede Vite ile API ayrı süreçler olabilir. Dağıtım önerisi, derlenmiş React istemcisi ve tek FastAPI arka ucudur.

Yerel kontrolde Node.js 26.4.0, npm 11.17.0 ve aktif Python 3.9.6 görüldü. Aktif Python’da SQLite çalışma zamanı 3.54.0 olarak okundu. Python 3.13 çalıştırıcısı PATH üzerinde bulunmadı. FastAPI, Pydantic, Pytest, Uvicorn ve HTTPX aktif Python’da kurulu görünmedi. PATH’te ayrı bir `pytest` komutu mevcut olsa da seçilen Python’a aitliği ve sürümü doğrulanmadı. Depoda `node_modules` yoktu. React/React DOM, TypeScript, Vite ve Tailwind CSS proje bağımlılığı olarak kurulmamıştı. `tsc`, `vite` ve `tailwindcss` PATH üzerinde görülmedi. Node 26.4.0 Vite alt sınırını karşılar. Desteklenen LTS yamasına geçiş ve Python 3.13 ortam kurulumu geliştirme aşamasına bırakıldı.

## Çıktılar

Teknoloji ve lisans taban çizgisi, dört alternatif grubu, modüler monolit önerisi ve [ADR-002](../adr/ADR-002-software-technology-stack.md).

## İlgili gereksinimler ve kararlar

ADR-001, ADR-002, CR-001. Aday-04, Aday-08, Aday-09 ve Aday-11 için sınırlar. Kullanılan her teknoloji için [öğrenme şablonuyla](../templates/technology-study-template.md) ayrı çalışma kaydı hazırlanacaktır.

## Doğrulama kriterleri

Runtime alt sınırları, Vite eklentisi aralığı, lisanslar ve yerel eksikler kaynakla eşleşmeli. İleride Python ve Node sürümleri, derleme/tip kontrolü, OpenAPI şeması ve SQLite/Pytest entegrasyonu birlikte sınanmalı.

## Sınırlılıklar

Resmî metadata uyumluluk ön koşullarını gösterir. Paketin bu cihazda çalıştığı, tarayıcı davranışı, geliştirme süresi ve donanım performansı ölçülmedi.

## Kaynakça

| Kimlik | Kaynak | Sürüm veya kapsam | Kontrol tarihi |
|---|---|---|---|
| SRC-167 | [CPython 3.13 lisans belgeleri](https://docs.python.org/3.13/license.html) | 3.13 | 2026-12-14 |
| SRC-168 | [Python sürüm desteği](https://www.python.org/downloads/) | 3.13 hattı | 2026-12-14 |
| SRC-169 | [FastAPI paket metaverisi](https://raw.githubusercontent.com/fastapi/fastapi/0.128.0/pyproject.toml) | 0.128.0 | 2026-12-14 |
| SRC-170 | [Pydantic yayın metaverisi](https://pypi.org/project/pydantic/2.12.5/) | 2.12.5 | 2026-12-14 |
| SRC-171 | [React paket metaverisi](https://raw.githubusercontent.com/facebook/react/v19.2.0/packages/react/package.json) | 19.2.0 | 2026-12-14 |
| SRC-172 | [React DOM paket metaverisi](https://raw.githubusercontent.com/facebook/react/v19.2.0/packages/react-dom/package.json) | 19.2.0 | 2026-12-14 |
| SRC-173 | [TypeScript paket metaverisi](https://raw.githubusercontent.com/microsoft/TypeScript/v5.9.3/package.json) | 5.9.3 | 2026-12-14 |
| SRC-174 | [Vite paket metaverisi](https://raw.githubusercontent.com/vitejs/vite/v8.0.0/packages/vite/package.json) | 8.0.0 | 2026-12-14 |
| SRC-175 | [Vite 8 ve React eklentisi](https://vite.dev/blog/announcing-vite8) | Vite 8 ve plugin-react 6 | 2026-12-14 |
| SRC-176 | [Node.js sürüm durumu](https://nodejs.org/en/about/previous-releases) | 26 LTS | 2026-12-14 |
| SRC-177 | [Tailwind CSS paket metaverisi](https://raw.githubusercontent.com/tailwindlabs/tailwindcss/v4.3.5/packages/tailwindcss/package.json) | 4.3.5 | 2026-12-14 |
| SRC-178 | [Tailwind Vite eklentisi](https://raw.githubusercontent.com/tailwindlabs/tailwindcss/v4.3.5/packages/%40tailwindcss-vite/package.json) | 4.3.5 | 2026-12-14 |
| SRC-179 | [Tailwind tarayıcı uyumluluğu](https://tailwindcss.com/docs/compatibility) | v4 tarayıcı tabanı | 2026-12-14 |
| SRC-180 | [CPython sqlite3 modülü](https://docs.python.org/3.13/library/sqlite3.html) | 3.13 | 2026-12-14 |
| SRC-181 | [SQLite çekirdek telif durumu](https://www.sqlite.org/copyright.html) | Kamu malı beyanı | 2026-12-14 |
| SRC-182 | [Fielding — REST mimari stili](https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm) | Doktora tezi, Bölüm 5 | 2026-12-14 |
| SRC-183 | [OpenAPI spesifikasyonu](https://spec.openapis.org/oas/v3.1.0.html) | 3.1.0 | 2026-12-14 |
| SRC-184 | [OAI depo lisansı](https://github.com/OAI/OpenAPI-Specification/blob/main/LICENSE) | Apache-2.0 | 2026-12-14 |
| SRC-185 | [FastAPI OpenAPI referansı](https://fastapi.tiangolo.com/reference/fastapi/) | Üretilen sürüm 3.1.0 | 2026-12-14 |
| SRC-186 | [Pytest yayın metaverisi](https://pypi.org/project/pytest/9.0.2/) | 9.0.2 | 2026-12-14 |
| SRC-187 | [Uvicorn yayın metaverisi](https://pypi.org/project/uvicorn/) | ASGI ve BSD-3-Clause | 2026-12-14 |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Yazar / görev |
|---|---|---|---|
| 0.1 | 2026-12-14 | İlk belge incelemeye hazırlandı. | SCP-004 |
