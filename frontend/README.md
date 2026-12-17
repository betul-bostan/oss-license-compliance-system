# Lisans Analizi web istemcisi

UI-GDE-001 · 0.5 · 17 Aralık 2026

## Yerel çalıştırma

[Backend ortamını](../backend/README.md) hazırlayın. Depo kökünden iki terminal kullanın.

```sh
cd backend
.venv/bin/python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

```sh
cd frontend
node -p "process.version + ' ' + process.release.lts"
npm ci
npm test
npm run build
npm run dev
```

[Kontrol paneli](http://127.0.0.1:5173/) ve [yeni analiz](http://127.0.0.1:5173/analiz/yeni) Vite üzerinden açılır. Geliştirme sunucusu API ve sağlık isteklerini 127.0.0.1:8000 adresine iletir. Sağlayıcı anahtarları sunucuda kalır.

## Bileşenler ve veri akışı

- UI-001 ortak başlık, sayfa bağlantıları, bağlantı durumu, simgeler ve metinli kapsam etiketlerini sağlar. Sayfalar tarayıcının yerleşik gezinmesini kullanır. Dar ekranda alanlar alt alta görünür.
- UI-002 API-202 ile en yakın beş kaydı ister. Yenileme, yükleniyor, boş ve hata durumları ayrıdır. Proje adı, kimlik, yerel tarih ve veri kapsamı gösterilir.
- UI-003 dosya alanları adı ve boş içeriği denetler. Manifest veya kilit dosyası tek başına gönderilebilir. Bilinmeyen bağlam değerleri null kalır. Registry erişimi isteğe bağlıdır. İzinli alanlar FormData üzerinden API-201’e gider. JSON ve SPDX geçerliliğini backend denetler. Gönderim sırasında form kilitlenir. Başarıda kaydedilen analiz kimliğiyle özet açılır. Hata halinde alan odağı veya genel uyarı sağlanır.

[Uygulama planı](../docs/00-project-management/progress-log.md#aşama-07-uygulama-planı) ve [REST sözleşmesi](../docs/05-design/api-design.md).

## Araçlar ve lisanslar

ADR-002 için [Node.js 26 LTS](https://nodejs.org/en/about/previous-releases) kullanın. İlk 26.4.0 ortamı yerine ayrı kabukta [.node-version](.node-version) ile belirtilen 26.15.0 Lithium ve npm 11.21.3 sınandı. [Resmî arşiv](https://nodejs.org/dist/v26.15.0/) içindeki darwin-arm64.tar.gz SHA-256 değeri 6de622de10ad1bd66a25d6d5d9cef09aafc9b9985a79e83dfa0d52f0c93be406 ile eşleşti. Sistem Node kurulumu değişmedi. Sürüm yöneticisi kullanmıyorsanız doğrulanmış arşivin bin dizinini o kabukta PATH başına ekleyin. Doğrudan sürümler ve geçişli bağımlılıkların bütünlük kayıtları [kilit dosyasında](package-lock.json).

| Paket | Sürüm | Lisans | Gerekçe |
|---|---|---|---|
| react, react-dom | 19.2.9 | MIT | Bileşen durumu ve tarayıcı görünümü |
| @types/react, @types/react-dom | 19.3.4, 19.3.0 | MIT | JSX ve DOM tipleri |
| typescript | 5.9.3 | Apache-2.0 | API alanlarının ve formun statik denetimi |
| vite, @vitejs/plugin-react | 8.4.4, 6.3.1 | MIT | Geliştirme sunucusu, React yenileme ve üretim derlemesi |
| tailwindcss, @tailwindcss/vite | 4.3.5 | MIT | Yerleşim, odak ve durum stillerinin derlenmesi |

## Doğrulama

```sh
npm test
npm run typecheck
npm run build
```

16 Aralık 2026’da Node test çalıştırıcısıyla altı test geçti. Dosya alanları, eksik değerler, izinli istek alanları, sürüm ve bağlantı hataları sınandı. Tip kontrolü ve üretim derlemesi geçti. npm kurulum taraması bilinen açık bildirmedi.

Yerel tarayıcıda boş panel ve yeni analiz bağlantısı denendi. Enter ile boş gönderimde odak ilk dosya alanına geçti. Bu istemcinin gerçek manifesti önce kilit dosyasıyla, sonra tek başına Registry kapalıyken gönderildi. İki kısmi kayıt panel yenilendiğinde ayrı kimliklerle göründü. 390 piksel genişlikte iki ekranın da yatay taşma yapmadığı doğrulandı. Fiziksel mobil cihaz, ekran okuyucu ve canlı Registry zenginleştirmesi sınanmadı.

## Analiz ayrıntıları

Panelde **Aç** bağlantısı veya başarılı yükleme `/analiz/{analysisId}` görünümüne götürür. API-203 kayıtlı dosya durumlarını, kullanım bağlamını ve sürümleri sağlar. Kısmi kayıtların tanıları kodlarına göre tekilleştirilir. Bilinmeyen kodun API mesajı korunur. Analiz içi bağlantılar tarayıcı geçmişiyle çalışır.

**Bağımlılıklar ve Lisanslar** bölümünde paketi Enter ile açın. API-204 üzerinden gelen beyanlar, kilitli sürüm, kanıt, yükümlülük ve ifa bilgileri ayrı gösterilir. **Kurum Politikası** API-205 kararlarını API-204 paketleriyle bağımlılık kimliği üzerinden eşleştirir. İki listenin sırası bağımlılık kimliğine dayanır. Her uç kendi imlecini kullanır. Eşleşme yoksa hata gösterilir. Kaynak bağlantıları kayıtlı HTTPS adreslerinden gelir.

16 Aralık 2026’da 218 backend ve 15 frontend testi, TypeScript kontrolü ve üretim derlemesi geçti. Tarayıcıda istemcinin gerçek npm dosyalarıyla GPL-3.0-only hedefli birleşik dağıtım senaryosu denendi. Yükleme sonrası yönlendirme, OPTIONAL_PEER_ABSENT gerekçesi, ikinci sayfa, klavye odağı, MIT ve GPL maddeleri, koşullu teknik sonuç ve REVIEW kararı doğrulandı. Sayfa başında 320, 390 ve 1280 pikselde üst menüde kırpılma gözlenmedi. ALLOW ve DENY etiketleri birim testinde doğrulandı. Tarayıcıda bu iki karar ve çelişkili kanıt örneği görülmedi. Canlı AI çağrısı yapılmadı.

## Açıklama, rapor ve geçmiş

1. [Analiz geçmişinde](http://127.0.0.1:5173/gecmis) proje, tarih, kimlik ve kapsamı kontrol edin. UI-009, API-202’den onar kayıt ister. Sonraki sayfa sunucunun imlecini kullanır. Önceki sayfa için imleçler bellekte tutulur. Boş liste, bağlantı hatası ve açılan kaydın bulunamaması ayrı gösterilir.
2. **Aç** ile bir kayda girin. UI-007, **AI Açıklaması** açıldığında API-207’den son denemeyi okur. Yalnız kullanıcı isteği API-206’ya gövdesiz POST gönderir. Bekleyen denemede üç saniyede bir durum okunur. Çakışma veya bağlantı kaybında POST tekrarlanmaz. Önceki deneme yeni sonuç sayılmaz. Sunucunun doğruladığı başarılı açıklama için analiz kimliği, iddia ve atıf alanları ile izinli HTTPS kaynak adresleri denetlenir. İddianın maddeyle uyumunu backend doğrular.
3. **Rapora git** ile UI-008’i açın. API-208 kayıtlı kapsamı, eksikleri, sürümleri ve AI durumunu sağlar. Lisans kanıtları, teknik uyumluluk ve kurum kararları ayrı başlıklarda Enter ile açılır. Rapor yeni bir AI isteği oluşturmaz.

16 Aralık 2026’da 218 backend ve 25 frontend testi geçti. [On yeni test](tests/screens.test.ts) yayın denetimini, kesinti sırasında rapor okumayı, istek tekrarını, imleci ve hata ayrımını kapsar. Tip kontrolü ve üretim derlemesi geçti. Yerel tarayıcıda üç kayıtla geçmiş, klavye ile açma, sağlayıcı kapalıyken NOT_REQUESTED → BLOCKED geçişi, rapor ve 404 sonrası dönüş doğrulandı. 390 pikselde üç rapor bölümü açıldığında yatay taşma görülmedi. Geçmiş imlecinin iletimi ve UNAVAILABLE durumu test yanıtlarıyla sınandı. Canlı model, fiziksel mobil cihaz ve ekran okuyucu sınanmadı.

## UI-010 kontrolü

Temiz kopyada önce npm ci, ardından doğrulama komutlarını çalıştırın. Bozuk manifesti kaldırınca uyarının kalktığını ve odağın aynı seçiciye döndüğünü kontrol edin. On kaydı aşan geçmişte veya yirmi paketi aşan sonuçlarda Sonraki ve Önceki ile başlık odağını doğrulayın. [Test düzeni, sonuçlar ve açık konular](../docs/06-testing/README.md#ui-010--16-aralık-2026).

## Derleme önizlemesi

Backend çalışırken frontend dizininde npm run build ardından `npm exec --offline -- vite preview --host 127.0.0.1 --port 4173 --strictPort` çalıştırın. Geliştirme ve önizlemede /health ve /api/v1/ aynı köken üzerinden FastAPI 8000'e yönlenir. Statik dist klasörü tek başına API sağlamaz. Dağıtımda aynı yollar için ters vekil, /analiz ve /gecmis istemci yollarında index.html dönüşü gerekir. Gizli ayarları yalnız backend terminalinde tutun.
