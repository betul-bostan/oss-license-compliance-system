# İlk lisans analiziniz

FIN-003 · DIR-USR-001 · 1.0 · 19 Aralık 2026 · Sonuç raporu üzerinden kabul edildi

Bir projeyi paylaşmadan önce hangi paketlerin hangi koşullarla geldiğini ve hangi konuların inceleme istediğini bu kılavuzla kontrol edebilirsiniz. İlk denemede uygulamayla birlikte gelen örnek dosyaları kullanın. **API anahtarı gerekmez.**

[Açılış](#1-uygulamayı-açın) · [Dosyalar](#2-dosyaları-ve-kullanım-biçimini-seçin) · [Kararlar](#5-kurum-kararını-ayrı-okuyun) · [Sorun giderme](#8-sık-karşılaşılan-durumlar)

## 1. Uygulamayı açın

İlk kurulum yapılmadıysa bilgisayarınızda [kurulum adımlarının](../07-deployment/README.md) tamamlanmasını sağlayın. Kurulumdan sonraki açılışlarda proje klasöründe iki Terminal penceresi açın. İlkine şu komutları yapıştırın.

```sh
cd backend
unset GEMINI_API_KEY OPENAI_API_KEY OSS_DATABASE_PATH
OSS_AI_PROVIDER=disabled OSS_MAX_REGISTRY_REQUESTS=0 .venv/bin/python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

İlk pencereyi açık bırakın. İkinci pencerede web arayüzünü başlatın.

```sh
cd frontend
unset GEMINI_API_KEY OPENAI_API_KEY
npm run dev
```

[Kontrol Paneli](http://127.0.0.1:5173/) sayfasını açın. Sağ üstte **API bağlı** yazması uygulamanın yerel sunucuya ulaştığını gösterir. AI bağlantısı hakkında bilgi vermez. İlk açılışta **Henüz analiz yok** normaldir. **Yeni analiz başlat** düğmesine basın.

![Kontrol panelinde yeni analiz düğmesi ve henüz boş olan son analizler](screens/dashboard.png)

## 2. Dosyaları ve kullanım biçimini seçin

1. Sol kutuya projenin paket listesini içeren **package.json** dosyasını seçin.
2. Sağ kutuya aynı projenin aynı sürümüne ait **package-lock.json** dosyasını seçin. Örnek için bu deponun frontend klasöründeki iki dosyayı kullanın. Dosya adlarını değiştirmeyin.
3. **Hedef lisans (SPDX)** alanı kendi çalışmanızı hangi lisansla dağıtmayı düşündüğünüzü sorar. Örnekte `GPL-3.0-only` yazın.
4. **Birleşim türü** için örnekte **Birleşik çalışma**, **Dağıtım biçimi** için **Dağıtım** seçin. Kendi projenizde bağımsız dağıtım, kurum içi kullanım veya ağ üzerinden erişim gibi gerçek durumu belirtin. Bağımlılığın değiştirilip değiştirilmediğini bilmiyorsanız **Belirtilmedi** olarak bırakın.
5. **Genel npm Registry üzerinden zenginleştir** kutusunu boş bırakın. Bu seçenek etkin bir sunucuda uygun paketlerin adını ve kilitli sürümünü dış hizmete iletebilir. Yukarıdaki açılışta dış sorgular kapalıdır.
6. Yanlış seçim yaptıysanız **Seçimi kaldır** ile düzeltin. **Analizi başlat** düğmesine basın.

![Örnekte kullanılan dosyalar ve GPL-3.0-only hedefiyle doldurulmuş form](screens/upload.png)

Tek dosya ile de başlayabilirsiniz. Yalnız paket listesi varsa belirtilen sürüm aralığı gerçekten kurulan sürümü göstermez. Yalnız kilit dosyası varsa proje beyanıyla uyuşması doğrulanamaz.

## 3. Önce analizin kapsamına bakın

**Özet** bölümünde proje adını, dosya durumlarını ve hedef lisansı kontrol edin. Analiz kimliğini kaydedin. Aynı adla farklı tarihlerde yapılan analizleri bu kimlikle ayırt edebilirsiniz.

**Kısmi** sonucu, bazı bilgilerin doğrulanamadığını gösterir. Sarı kutuda nedenini okuyun. Aşağıdaki 82 paketli örnekte isteğe bağlı bir eş bağımlılık bulunamadı. Bu uyarı tek başına lisans ihlali anlamına gelmez. **Dosyalar uyuşmuyor** görürseniz aynı proje sürümüne ait dosyaları bulmadan sonuçları birlikte yorumlamayın.

![Kısmi analiz nedeni, geçerli dosyalar, kullanım bağlamı ve analiz sürümleri](screens/summary.png)

## 4. Paketin lisansını ve teknik sonucu inceleyin

**Bağımlılıklar ve Lisanslar** sekmesinden bir satır seçip açın. **Doğrudan** paket proje tarafından istenir. **Dolaylı** paket başka bir paket üzerinden gelir. Aynı ad birden fazla kez görünüyorsa konumları ve kilitli sürümleri karşılaştırın. Sonraki sayfalar için **Sonraki** düğmesini kullanın.

**Lisans kanıtı** bölümünde beyanın hangi dosyadan veya kayıttan geldiğine bakın. Standartlaştırılmış ad ile ilk beyanı karşılaştırın. Çelişki varsa iki kaynağı da inceleyin. **Teknik dayanaklar** altındaki bağlantılar resmî lisans metinlerini açar ve internet gerektirebilir.

| Teknik sonuç | Nasıl yorumlanır? |
|---|---|
| Uyumlu | İncelenen yönde uygulanabilir bir yol bulundu. Kaynaklarını kontrol edin. |
| Koşullu | Belirtilen yükümlülükleri inceleyin. Örneğin MIT bildirimini korumanız gerekebilir. |
| Uyumsuz | Girilen kullanım biçimi ve hedef için çatışmanın dayanağını inceleyin. |
| Belirsiz | Kanıt veya kullanım bilgisi yetersiz. Otomatik izin varsaymayın. |

**İfa** bir yükümlülüğün gerçekten yerine getirilmesidir. **Doğrulanmadı** yazması bu konuda kanıt bulunmadığını gösterir.

![Dolaylı paketin MIT kanıtı, koşullu teknik sonuç ve yükümlülükleri](screens/dependencies.png)

## 5. Kurum kararını ayrı okuyun

**Kurum Politikası** sekmesinde teknik sonuç ile kurum kararı yan yana görünür. Aynı paketin **Koşullu** ve **İnceleme gerekli** olması tutarlıdır. Örnekte yükümlülüklerin yerine getirildiği doğrulanmamıştır.

| Karar | Sonraki adım |
|---|---|
| Kurum politikası izin verdi (ALLOW) | Gerekçeyi ve varsa uyguladığınız koşulların kayıtlarını saklayın. |
| Kurum politikası reddetti (DENY) | İlgili yasağı ve kullanım biçimini sorumlu ekiple inceleyin. |
| İnceleme gerekli (REVIEW) | Eksik kanıtı tamamlayın veya değerlendirme için yetkili kişiye iletin. |

![Teknik durum ile inceleme gerektiren kurum kararının ayrı gösterimi](screens/policy.png)

## 6. AI açıklamasını ve kaynaklarını okuyun

**AI Açıklaması** sekmesini açmak kayıtlı son durumu getirir. **Açıklama iste** veya **Yeni açıklama iste** ayrı bir işlem başlatır. Bu kılavuzdaki denemede ikisine de basmayın.

- **Henüz açıklama istenmedi** ise doğrudan rapora geçebilirsiniz.
- **Açıklama hazırlanıyor** ise bekleyin. Tekrar göndermeyin.
- **Kaynaklı açıklama hazır** ise her iddiayı altındaki lisans adı, sürüm ve madde bağlantısıyla karşılaştırın.
- **Açıklama isteği başlatılamadı**, **AI hizmetine ulaşılamadı** veya **Açıklama doğrulamadan geçemedi** görünürse gerekçeyi okuyun ve **Rapora git** seçeneğini kullanın. Temel kararlar korunur.

**Aşağıdaki görüntü farklı bir analize aittir.** Kullanıcının daha önce Gemini ile oluşturduğu küçük örnek, kayıtlı kopyadan açıldı. MIT bildirimi ve GPLv3 madde 4, 5 ve 6 olmak üzere dört atfı vardır. [Kayıtlı örneği açma](../07-deployment/README.md#4-kayıtlı-gemini-örneğini-çağrı-yapmadan-açma) adımları yalnız özgün dosyanın bulunduğu bilgisayarda geçerlidir.

![Önceden kaydedilen gerçek Türkçe Gemini açıklaması ve dört kaynak bağlantısı](screens/recorded-explanation.png)

## 7. Raporu ve geçmişi açın

82 paketli örnekte **Rapor** sekmesini seçin. **Çözümlenemeyen bağımlılık ilişkileri**, **Lisans kanıtları**, **Teknik uyumluluk** ve **Kurum kararları** başlıklarını açarak detaylara ulaşın. Açıklama istenmemiş olsa bile bu bölümler kullanılabilir.

![AI açıklaması istenmeden oluşturulan temel raporun bölümleri](screens/report.png)

Üst menüden **Analiz Geçmişi** sayfasına geçin. Tarih ve kimliği karşılaştırın, **Aç** düğmesine basın. Kayıt sayısı arttıkça **Önceki** ve **Sonraki** düğmeleri görünür. Eski analiz kendi sürümleriyle açılır. Değişen dosyaları incelemek için yeni analiz başlatın.

![Kayıtlı analiz satırında ad, tarih, kapsam, kimlik ve Aç bağlantısı](screens/history.png)

İşiniz bitince iki terminalde de Ctrl+C tuşlarına basın. Normal yerel geçmiş aynı veri dosyasıyla sonraki açılışta korunur.

## 8. Sık karşılaşılan durumlar

| Mesaj veya gözlem | Ne yapmalısınız? |
|---|---|
| API çevrimdışı | İlk terminalin açık olduğunu ve [sağlık sayfasında](http://127.0.0.1:8000/health) ok göründüğünü kontrol edin. Ardından Yenile'yi seçin. |
| En az bir npm dosyası seçin / Seçilen dosya boş | Proje klasöründeki dolu dosyayı seçin. |
| JSON biçimini ve alanları kontrol edin | Özgün dosyayı yeniden alın. Uzantıyı değiştirerek düzeltmeye çalışmayın. |
| Kilit dosyası sürümü 2 veya 3 olmalıdır | Uyumlu kilidi proje sahibinden isteyin. Yoksa yalnız manifestle sınırlı analiz yapın. |
| Dosya boyutu sunucu sınırını aşıyor | Dosyayı kesmeyin. Mevcut boyutu kurulum sorumlusuna bildirin. |
| Kayıt doğrulanamadı | Tekrar göndermeden önce geçmişi kontrol edin. |
| Analiz kaydı bulunamadı | Kullanılan veri dosyasını ve analiz kimliğini kontrol edin. Yeni kurulum eski geçmişi içermez. |

**Karar sınırı.** Uygulama hukuki danışmanlık vermez. Bulgular seçilen kullanım bağlamına, mevcut kanıtlara ve örnek kurum politikasına bağlıdır. Kendi kurumunuzun onay sürecini izleyin.
