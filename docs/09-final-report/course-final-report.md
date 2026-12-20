<p align="center">T.C.<br>KASTAMONU ÜNİVERSİTESİ<br>BİLGİSAYAR MÜHENDİSLİĞİ BÖLÜMÜ</p>

<p align="center"><img src="figures/course-logo.png" alt="Kastamonu Üniversitesi" width="136"></p>

<p align="center"><strong>YAZILIM MÜHENDİSLİĞİ DERSİ<br>PROJE RAPORU</strong></p>

# Yapay Zekâ Destekli Açık Kaynak Lisans Uyumluluk Analiz Sistemi

Hazırlayan: Betül Bostan

Öğrenci No: ................................................

Ders Sorumlusu: ................................................

Akademik Yıl: 2026–2027

Teslim Tarihi: ................................................

<!-- page -->

### Özet

Bir npm paketinin lisans adını bilmek, o paketin belirli bir ürünle hangi koşullarda dağıtılabileceğini belirlemeye yetmez. Bu çalışmada bağımlılığın sürümünü, lisans kanıtını ve kullanım bağlamını birlikte inceleyen Türkçe bir karar destek sistemi geliştirildi. Sistem, manifest ile kilit dosyasını çalıştırmadan okur. SPDX ifadelerini ayrıştırır, yönlü kurallarla teknik uyumluluğu değerlendirir ve örnek kurum politikasını ayrı uygular. İsteğe bağlı dil modeli, doğrulanmış lisans maddelerinden açıklama oluşturur.

Backend testlerinin 348/348’i ve frontend testlerinin 29/29’u geçti. Toplam sonuç 377/377 oldu. Dondurulmuş 15 kural vakasında beklenen kararlar ve dayanaklar eşleşti. İzin verilmemesi beklenen 14 vakada yanlış izin görülmedi. Buna karşılık 39 kabul kriterinin 29’u karşılandı. Tek canlı Gemini örneğinde dört atıflı Türkçe açıklama görüntülendi. Ayrı yürütülen keşifsel pilot, karşılaştırılabilir yanıt çifti üretmeden durdu. Bu sonuçlar sınırlı vaka kümesinde karar izlenebilirliğini destekler. Dil modelinin doğruluğu artırdığını göstermez.

**Anahtar kelimeler** — açık kaynak yönetişimi, npm, SPDX, lisans uyumluluğu, karar desteği, RAG

### İçindekiler

| Bölüm | Sayfa |
|---|---|
| 1. Proje Tanıtımı | 2 |
| 2. Gereksinim Analizi | 4 |
| 3. Yazılım Tasarımı | 5 |
| 4. Uygulama Geliştirme | 9 |
| 5. Yazılım Testleri | 13 |
| 6. Sonuç ve Değerlendirme | 16 |
| 7. Kaynakça | 17 |

## 1. Proje Tanıtımı

### 1.1 Problem ve amaç

Geliştirici, bir paketi projeye eklerken çoğu zaman yalnızca bir ad ve sürüm aralığı görür. Dağıtım sırasında ise hangi sürümün kullanıldığı, paketin başka hangi paketleri getirdiği ve hangi lisans metninin geçerli olduğu önem kazanır. Örneğin bir projenin MIT lisanslı bir bileşeni içermesi, o bileşenin telif ve izin bildirimlerinin ürünle birlikte teslim edildiğini göstermez [2].

Amaç, paket konumundan kaynak maddesine kadar kararın gerekçesini izleyebilmektir. Kullanıcı profilleri proje analizine dayanır. Kullanıcı görüşmesi yapılmadı.

### 1.2 Hedef kullanıcılar ve kapsam

Geliştirici paket kanıtını inceler. Ekip lideri inceleme isteyen kararları ayırır. Yönetişim ekibi sürüm ve maddeyi geçmiş kayıtlardan izler.

İlk sürüm npm ekosistemini, package.json ve kök package-lock.json v2/v3 dosyalarını kapsar. Kullanıcı Türkçe arayüzden kayıtlı analizlere, sürümlü lisans bilgilerine ve isteğe bağlı açıklamalara ulaşabilir. Kaynak kodun tamamını taramaz. Bir manifestteki tüm paketlerin gerçekten kurulduğunu, dağıtıldığını veya yükümlülüklerin eksiksiz yerine getirildiğini kanıtlamaz.

<!-- page -->

### 1.3 Lisans ve yönetişim

Açık Kaynak Tanımı, kaynak koda erişimin yanında yeniden dağıtım ve türetilmiş eserler gibi koşulları da kapsar [1]. Bir lisansın SPDX listesinde kimlik taşıması, OSI onayı veya belirli bir kullanım için izin anlamına gelmez [4, 5]. SPDX, kanıtın ortak bir gösterimle aktarılmasına hizmet eder.

İzin verici lisanslarda dahi bildirim yükümlülükleri bulunabilir. MIT metninde telif ve izin bildiriminin kopyalara veya yazılımın önemli bölümlerine eklenmesi istenir [2]. GPLv3’te değiştirilmeden aktarılan kaynak, değiştirilmiş kaynak ve nesne kodu dağıtımı farklı koşullara bağlanır [3, §§4–6]. Bu nedenle bir bağımlılığın adı ve lisansı aynı kaldığında bile dağıtım biçimi değerlendirmeyi değiştirebilir.

Açık kaynak yönetişimi, bir kurumun bileşenleri nasıl kaydettiğini, lisansları kimin incelediğini ve dağıtım öncesinde hangi kanıtların arandığını belirler. OpenChain ISO/IEC 5230:2020 kapsamındaki politika, sorumluluk, içerik inceleme ve uyumluluk çıktıları bu çalışmanın tasarımına yön verdi [6, §§3.1–3.4].

### 1.4 Literatür taraması ve mevcut sistemler

Karşılaştırmada birim olarak aracın işlediği veri ve ürettiği karar alındı. [BEN-001–006](../02-benchmark/benchmark-analysis-report.md) çalışması belgeler ve yayınlar üzerinden yapıldı. Araçlar ortak bir donanımda çalıştırılmadığı için performans sıralaması yapılmadı.

Tablo 1. Benzer sistemlerden alınan tasarım kararları

| Sistem | Öne çıkan yöntem | Bu projeye etkisi |
|---|---|---|
| ORT [8] | Bağımlılık analizi, tarama ve politika değerlendirmesini aşamalara ayırır. | Kanıt edinme ile politika kararı ayrıldı. |
| FOSSology [9] | Dosya bulgularını insan incelemesiyle ilişkilendirir. | Aday beyan ve kesinleşmemiş durum ayrı saklandı. |
| ScanCode [10] | Lisans metni ve paket verisini tarar. | Kanıt kaynağının gösterimi benimsendi. Tam metin taraması kapsam dışında kaldı. |
| GitHub Dependency Review [11] | Değişiklik isteğinde bağımlılık farkını inceler. | Bu MVP, yüklenen dosyaların belirli bir andaki durumunu inceler. |

### 1.5 Yapay zekâ çalışmalarının karşılaştırma sınırları

Tan ve arkadaşlarının LicenseGPT çalışması veri lisanslarının ticari kullanım yorumuna odaklanır [12]. Xu ve arkadaşlarının LiCoEval çalışması ise dil modelinin ürettiği kodla ilişkili lisans ve telif bilgisini ele alır [13]. İlkinde değerlendirme birimi veri lisansı, ikincisinde üretilen kod ile referans arasındaki ilişkidir. Bu çalışmanın birimi, kullanım bağlamı verilmiş bağımlılık ve hedef lisans çiftidir. Yayınlardaki oranlar proje için başarı eşiği olarak alınmadı.

LARK, bağımlılık uyumluluğu ile kaynak destekli açıklamayı bir araya getirdiği için daha yakın bir örnektir [14]. LARK’ın bilgi grafı yaklaşımına karşılık bu projede belge sürümü ve madde kimliği önceden bilinen sınırlı bir kayıt kümesi kullanıldı. Bu seçim erişim yolunu denetlenebilir tutar. Kapsam dışı lisansları ve özel sözleşmeleri yorumlama gücü sınırlıdır.

**Katkı.** Teknik uyumluluğu, kurumun izin kararını ve açıklamanın yayımlanabilirliğini aynı analizde ayrı ayrı görünür kılmak projenin temel tasarım katkısıdır. Böylece modelin yanıt veremediği durumda da geliştirici kanıtı inceleyebilir. Katkı, bu bileşenlerin akademik bir npm uygulamasında birlikte sınanmasıyla sınırlıdır. Alanın ilk örneği veya benzer araçlardan üstün olduğu ileri sürülmemektedir.

<!-- page -->

## 2. Gereksinim Analizi

Araştırma bulguları ve benzer sistem incelemeleri önce gereksinim adaylarına, sonra yazılım gereksinimlerine dönüştürüldü. Öğretim elemanının AI entegrasyonu beklentisi [CR-001](../00-project-management/change-requests/CR-001-ai-integration.md) ile kayda alındı. Tek ekosistem seçimi, teknoloji yığını ve sağlayıcı koşulları ayrı mimari kararlarda tutuldu. Bu sıra, açıklama bileşeninin karar motoruna yeni yetki kazandırmasını önledi.

[SRS](../03-requirements/software-requirements-specification.md) kapsamında 39 fonksiyonel, 15 fonksiyonel olmayan ve 14 AI gereksinimi tanımlandı. [İzlenebilirlik matrisi](../03-requirements/requirements-traceability-matrix.md) 68 gereksinim için 39 kabul kriterine giden 87 bağlantı içerir. Örneğin FR-027 ve NFR-004, AC-019 üzerinden olumsuz vakalarda yanlış izin kontrolüne bağlanır. Bir bağlantının varlığı, ilgili kriterin geçtiğini göstermez.

### 2.1 Gereksinimlerin kapsamı

Tablo 2. Gereksinim aileleri ve doğrulama örnekleri

| Kimlik | Beklenen davranış | Doğrulama örneği |
|---|---|---|
| FR-001–015 | Dosyayı doğrula, envanteri çıkar ve kanıtları koru. | Kilitsiz sürüm tahmin edilmez. |
| FR-016–028 | SPDX ifadesini çöz, yükümlülükleri ve politikayı değerlendir. | Çelişkili kanıt gerekçesiz izne dönüşmez. |
| FR-029–039 | Açıklama iste, ayrı sonuçları Türkçe göster, rapor ve geçmişi aç. | AI kesilince rapor okunabilir. |
| NFR-001–010 | Süre, güvenlik, güvenilirlik, kullanılabilirlik, bakım, test ve taşınabilirlik. | Tekrarlı ölçüm ve temiz kurulum kayıtları incelenir. |
| NFR-011–015 | Gizlilik, izlenebilirlik, AI kalitesi ve maliyet sınırı. | Kaynak sürümü ve gönderim kaydı aranır. |
| AI-R-001–007 | Sağlayıcı doğrulaması, tek adaptör, kaynak seçimi ve bağlam sınırı. | Kanıt sığmıyorsa istek engellenir. |
| AI-R-008–014 | Şema, atıf, karar bütünlüğü, hassas veri, bütçe ve kesinti. | Desteksiz açıklama yayımlanmaz. |

### 2.2 MoSCoW önceliklendirmesi

[MVP kapsamı](../03-requirements/mvp-scope-definition.md) aşağıda MoSCoW yöntemiyle geriye dönük sınıflandırıldı. Bu yorum onaylı öncelikleri değiştirmez.

Tablo 3. MoSCoW öncelikleri ve kapsam sınırı

| Öncelik | Kapsam | Gerekçe |
|---|---|---|
| Must • Zorunlu | 39 FR, 15 NFR ve 14 AI-R | Tümü mevcut MVP için zorunludur. Kabul durumu ayrıca ölçülür. |
| Should • Öncelikli | Ayrı kayıt yok | Zorunlu kapsamdan hiçbir kayıt bu gruba indirilmedi. |
| Could • İsteğe bağlı | SBOM çıktısı ve etkileşimli graf | Temel analize ek olarak ileride değerlendirilebilir. |
| Won’t • Bu sürümde yok | Diğer ekosistemler, paket çalıştırma ve kaynak taraması | İnceleme npm dosyalarının statik analiziyle sınırlıdır. |

<!-- page -->

### 2.3 Kullanıcı hikâyeleri ve kabul kriterleri

[Kullanıcı hikâyeleri](../03-requirements/user-stories.md) ile [kabul kriterlerinden](../03-requirements/acceptance-criteria.md) seçilen dört örnekte her durum yalnız adı geçen kriteri kapsar. Bir hikâyenin bağlantılı diğer kriterleri ayrıca incelenir.

**US-001.** Geliştirici olarak hangi sürümü doğrulayabildiğimi görmek için yüklediğim dosyalardan envanter almak istiyorum.

**US-002.** Geliştirici olarak dosyamı düzeltebilmek için hatanın Türkçe gösterilmesini istiyorum.

**US-003.** Yönetişim ekibinde çalışırken eksik dayanağı istemek için ham beyanı ve çelişkiyi görmek istiyorum.

**US-006.** Geliştirici olarak açıklama hizmeti kesildiğinde de dağıtım koşullarını incelemek için raporumu açmak istiyorum.

Tablo 4. Given–When–Then biçiminde sınanan davranışlar

| Hikâye ve kriter | Given ve When | Then ve kayıtlı durum |
|---|---|---|
| US-001 • AC-006 | Given: Yalnız manifest var. When: Geliştirici sürüm aralığıyla envanter çıkarır. | Then: Ham aralık kalır, kesin sürüm boş bırakılır ve registry çağrılmaz. Geçti. |
| US-002 • AC-001 | Given: Tek dosya bozuk JSON. When: Geliştirici analizi başlatır. | Then: Türkçe hata görünür ve analiz başlamaz. Geçti. |
| US-003 • AC-014 | Given: GNU GPL gibi belirsiz bir beyan var. When: Ekip lisansı inceler. | Then: Gerekçe görünür, sürüm uydurulmaz ve teknik sonuç UNKNOWN kalır. Geçti. |
| US-006 • AC-030 | Given: Sağlayıcı zaman aşımına uğrar. When: Açıklama istenir. | Then: Açıklama yayımlanmaz. Kararlar ve rapor korunur, başka sağlayıcı çağrılmaz. Geçti. |

AC-006 FR-006 ve FR-012 ile, AC-014 FR-018 ve FR-023 ile ilişkilidir. AC-030 ise FR-033, NFR-003, AI-R-004 ve AI-R-014 için ortak kesinti kanıtıdır. [Sonuç kayıtları](../06-testing/acceptance-status.csv) her kriterin test dayanağını saklar.

## 3. Yazılım Tasarımı

### 3.1 Katmanlı modüler monolit

Katmanlı modüler monolit, tek bir yerel kurulum içinde 13 sorumluluk alanını ayırır. React dosya seçimi ve durum gösterimini, FastAPI HTTP sınırını üstlenir. Uygulama akışı hangi işlemin yapılacağını belirler. Alan katmanı lisans ve politika kurallarını yürütür. Altyapı, SQLite ile dış hizmetlere erişimi sağlar. [Modül rehberi](../04-architecture/technical-guide.md) her sorumluluğu uygulamadaki karşılığına bağlar.

![Şekil 1. Dört katman ve dış hizmetlere erişim sınırı](figures/course-architecture.png)

<!-- page -->

### 3.2 Teknoloji tercihleri

Tablo 5. Geliştirme ortamında doğrulanan sürümler ve tercih nedenleri

| Bileşen | Doğrulanan sürüm | Seçim gerekçesi |
|---|---|---|
| Python ve FastAPI | 3.13.18 ve 0.168.1 | Kurallar ve HTTP iş akışı aynı dilde sınanabilir. OpenAPI sözleşmesi uygulamadan üretilir. |
| Pydantic ve Uvicorn | 2.14.4 ve 0.57.0 | Veri biçimi denetlenir, ASGI uygulaması yerel olarak sunulur. |
| SQLite | 3.55.0 | Ayrı sunucu gerektirmeden işlem ve yabancı anahtar bütünlüğü sağlar. |
| React ve TypeScript | 19.2.9 ve 5.9.3 | Aynı paket görünümü sonuç ve rapor ekranlarında kullanılabilir. |
| Vite ve Tailwind CSS | 8.4.4 ve 4.3.5 | Yerel vekil, derleme ve tutarlı durum biçimleri sağlar. |
| Node.js ve npm | 26.15.0 ve 11.21.3 | İstemcinin kilitli kurulumu ve testlerini çalıştırır. |
| Pytest ve coverage.py | 9.2.0 ve 7.10.7 | Geçici veri tabanlarıyla hatalar ve yürütülen satırlar ölçülür. |

Ayrı servis kurmadan [13 modülün sorumluluklarını](../04-architecture/technical-guide.md) ayırmak, alan kurallarının HTTP veya canlı model olmadan sınanmasını sağladı.

### 3.3 UML kullanım durumları

Geliştirici dosyaları ve dağıtım bağlamını seçer. Açıklama istemek isteğe bağlıdır. Geçmiş raporları incelemek için yeni yükleme gerekmez.

![Şekil 2. UML Use Case diyagramında geliştiricinin temel işlemleri](figures/course-use-case.png)

<!-- page -->

### 3.4 UML bileşen görünümü

![Şekil 3. UML bileşen diyagramında temel çağrı yönleri](figures/course-components.png)

Oklar çağırandan hizmet sunan bileşene yönelir. Analiz akışı, alan motorunun sonuçlarını kayıt adaptörüne iletir. Ayrı açıklama akışı kayıtlı sonucu okur. Bu görünüm [DES-003](../05-design/uml-and-process-diagrams.md) kapsamındaki modülleri işlevlerine göre gruplar. Sağlayıcı ve ağ sınırı 3.8’de ele alınır.

### 3.5 UML sıralama diyagramı

![Şekil 4. UML sıralama görünümünde temel kayıt işlemi](figures/course-uml-sequence.png)

### 3.6 REST arayüzü

Tablo 6. /api/v1/analyses köküne göre sekiz REST işlemi

| Metot ve yol | İstek | Yanıt |
|---|---|---|
| POST / | Dosyalar ve kullanım bağlamı | 201, kimlik, özet ve Location |
| GET / | Sayfa sınırı ve imleç | Analiz geçmişi ve sonraki imleç |
| GET /{id} | Analiz kimliği | Kapsam, sürümler ve eksikler |
| GET /{id}/dependencies | Kimlik ve sayfalama | Paketler, lisans kanıtı ve teknik sonuç |
| GET /{id}/policy | Kimlik ve sayfalama | Kurum kararı ve gerekçe |
| POST /{id}/explanations | Kimlik, gövde yok | 201, açıklama denemesi ve durumu |
| GET /{id}/explanations/latest | Analiz kimliği | Son durum ve varsa onaylı açıklama |
| GET /{id}/report | Analiz kimliği | Birleşik rapor |

[REST sözleşmesinde](../../backend/README.md) / koleksiyonu, {id} analiz kimliğini gösterir. HTTP 201 açıklama denemesini kaydeder. Yayın için SUCCEEDED gerekir. Sağlık kontrolü ayrıdır.

<!-- page -->

### 3.7 SQLite ilişkisel veri modeli

![Şekil 5. ER diyagramında 12 tablo ve seçilmiş anahtarlar](figures/course-er.png)

Oklar ana kayıttan ilgili alt kayda gider. N çok sayıda kayda, 0..1 en fazla bir kayda izin verir. Kenar tablosunda parent ve target, aynı analizdeki bağımlılıklara verilen kısaltılmış referanslardır. Kök ve bulunamayan hedefler için boş değer mümkündür.

[Analiz şeması](../../backend/app/infrastructure/analysis_schema.sql) bileşik yabancı anahtarlarla analizler arası hatalı bağlantıyı engeller. [Bilgi tabanında](../../backend/app/infrastructure/sqlite_knowledge.py) madde, lisansın belge sürümüne bağlıdır. Atıf, açıklama denemesini ilgili maddeye bağlar.

### 3.8 Yapay zekâ ve RAG mimarisi

LLM, kendisine verilen bağlamdan metin üreten büyük dil modelidir. RAG yaklaşımı üretim öncesinde ilgili belgelerden kanıt getirir [15]. Bu uygulamada aranacak maddeyi teknik motorun dayanağı belirler. Erişim, vektör benzerliği yerine SPDX kimliği, belge sürümü ve madde anahtarıyla gerçekleşir.

![Şekil 6. AI kapalıyken de erişilebilen karar ve rapor akışı](figures/course-decision-rag.png)

Bilgi deposu 12 lisans ve bir istisnayı sürümlü olarak saklar. Aynı maddeler tekilleştirilir. Gerekli istisnalar ve çapraz referanslar korunur. Kaynak bütünlüğü doğrulanamazsa veya zorunlu kanıt bağlama sığmazsa açıklama başlatılmaz. Benzer görünen bir paragraf, eksik sürümün yerine kullanılmaz.

Bu erişim yolunda embedding, FAISS ve ChromaDB kullanılmaz. Kesin anahtarla arama, kapsam dışı lisanslarda benzer bir metne dayanarak açıklama üretilmesini önler.

<!-- page -->

## 4. Uygulama Geliştirme

### 4.1 Geliştirme ortamı ve sürüm yönetimi

[Temiz kopya doğrulaması](../07-deployment/README.md) macOS ARM64 ve önbellekteki paketlerle yapıldı. Bu ortam diğer işletim sistemleri için taşınabilirlik kanıtı sağlamaz.

[Sunucuda](../../backend/README.md) backend/app altında presentation, application, domain ve infrastructure dizinleri bulunur. [İstemci](../../frontend/README.md) frontend/src altında formu, paket sonuçlarını, açıklamayı ve geçmişi ayrı React bileşenlerinde tutar. Git geçmişi değişiklikleri, docs dizini ise karar ve doğrulama kayıtlarını saklar. Git ile sürümlenen değişiklikler, hedefli testlerin ardından GitHub ana dalına aktarıldı. Geçmiş ve bağımlılık ekranları API’den imleçle yeni sayfa ister.

Tablo 7. Uygulama aşamaları ve doğrulama kayıtları

| Aşama | Uygulama çıktısı | Kontrol |
|---|---|---|
| Backend | Manifest, karar motoru ve kayıt | Kural vakaları, SQLite işlemleri |
| Web istemcisi | Form, ayrıntılar, rapor ve geçmiş | Dosya hatası ve klavye odağı |
| Entegrasyon | REST üzerinden ortak analiz kimliği | Yeniden başlatma ve kesinti |
| Değerlendirme | Kabul ve deney kayıtları | Beklenen ve gözlenen sonuçlar |

### 4.2 npm bağımlılık analizi, SemVer ve BFS

SemVer ile sürüm aralıkları denetlenir. Örneğin ^1.2.0 aralığı 1.3.0 sürümünü içerir, 2.0.0 sürümünü dışarıda bırakır. Kilit yoksa uygulama kurulu sürümü tahmin etmez. Kilit dosyası da fiziksel kurulumun birebir kanıtı sayılmaz [7].

v2 ve v3 kilitlerindeki packages alanı konuma göre indekslenir. Aynı adlı paketler farklı konumlarda korunur. Uygun üst dizin aranırken eş bağımlılıklar ve isteğe bağlı beyanlar dikkate alınır. En yakın aday sürümle uyuşmuyorsa daha uzaktaki uygun sürüme sessizce geçilmez. Hazır graf üzerinde genişlik öncelikli arama, kökten erişimi ve dolaylı rolleri belirler. Bu gezinti V düğüm ve E kenar için O(V+E) zaman alır. JSON okuma, konum arama ve sürüm denetimi ek maliyetlerdir.

Kod 1. [npm_inventory.py](../../backend/app/domain/npm_inventory.py) içinde erişilebilir konumların BFS ile bulunması

```python
    direct = set(adjacency[None])
    reachable = set(direct)
    queue = deque(direct)
    while queue:
        for target in adjacency[queue.popleft()]:
            if target not in reachable:
                reachable.add(target)
                queue.append(target)
    return direct, reachable, incoming_flags
```

None anahtarı proje kökünü temsil eder. Kuyruğa önce doğrudan bağımlılıklar girer. Bir hedefi kuyruğa eklemeden önce erişilenler kümesine almak döngüyü keser. Ulaşılan kümeden doğrudan konumlar çıkarıldığında dolaylı paketler kalır. Kullanıcı dosyalarından komut çalıştırılmaz.

<!-- page -->

### 4.3 SPDX normalizasyonu

Normalizasyon ham beyanı, kaynak türünü ve sürümü korur. SPDX License List v3.29.0 sözlüğü kimlikleri doğrular [4]. Sınırlı özyinelemeli ayrıştırıcı ifadeyi sözdizimi ağacına dönüştürür [5]. WITH istisnayı ilgili terime bağlar. AND, OR’dan önce değerlendirilir. Parantez önceliği değiştirir.

Örneğin (MIT OR BSD-3-Clause) AND Apache-2.0 ifadesinde iki alternatifin ikisinde de Apache koşulları incelenir. Belirsiz GNU GPL beyanı için sürüm atanmaz. Çelişen kanıtlar korunur. Kimliğin sözdizimsel geçerliliği yönlü uyumluluk sonucunu belirlemez.

Kod 2. [spdx_normalization.py](../../backend/app/domain/spdx_normalization.py) içinde hassas ve eksik beyan ayrımı

```python
    if redacted or (raw is not None and SENSITIVE.search(raw)):
        return NormalizedLicense(None, "REDACTED", "SENSITIVE_DECLARATION")
    if raw is None:
        return NormalizedLicense(None, "MISSING", "NO_DECLARATION")
```

Hassas içerik gizlenir. Hiç beyan bulunmaması farklı bir durumdur. İki durumda da kimlik tahminiyle izin üretilemez.

### 4.4 Yönlü uyumluluk ve kurum politikası

Kuralın girdisi kaynak lisans, hedef lisans, kullanım biçimi ve kanıttır. Kaynak ile hedefin yerini değiştirmek farklı bir sorudur. MIT koşullarının korunabildiği GPLv3 dağıtımından, GPLv3 kapsamındaki kodun yalnız MIT altında dağıtılabileceği sonucu çıkmaz [2, 3]. [Kural motoru](../05-design/rule-based-policy-engine-design.md) yön ve sürüm eşleşmesini, istisnaları ve ilgili maddeleri kontrol eder.

AND dalında yükümlülükler birlikte ele alınır. OR dalında uygulanabilir alternatifler önce teknik sonuca, eşitlikte ifade sırasına göre seçilir. Seçilen yol gerekçeye kaydedilir. Eş öncelikli kurallar çeliştiğinde veya gerekli madde bulunamadığında otomatik izin oluşturulmaz.

Tablo 8. Aynı bağımlılıkta farklı değerlendirme soruları

| Soru | İncelenen örnekteki yanıt |
|---|---|
| Hangi kanıt var? | Kilit dosyasında MIT beyanı ve sürümlü izin bildirimi |
| Hedef ve kullanım nedir? | GPL-3.0-only, birleşik çalışma ve dağıtım |
| Teknik sonuç nedir? | CONDITIONAL. MIT bildirimi korunmalı, ilgili dağıtım koşulları incelenmeli. |
| Kurum kararı nedir? | REVIEW. Yükümlülüğün yerine getirildiğine ilişkin yeterli kayıt yok. |
| Hangi işlem gerekir? | Teslim edilecek üründeki bildirim ve kaynak sağlama koşullarını denetlemek |

Teknik motor COMPATIBLE, CONDITIONAL, INCOMPATIBLE veya UNKNOWN üretir. Örnek politika doğrulanmış yasağa DENY, kanıt eksikliğine REVIEW verir. ALLOW için uygulanabilir izin ve gerekli ifa kanıtı aranır. Ayrı bir politika sürümü aynı teknik sonuç için başka bir karar verebilir. [AC-018](../../backend/tests/test_final_acceptance.py) bu ayrımı iki politika sürümüyle sınar.

<!-- page -->

### 4.5 Gerçek proje üzerinde analiz

Kullanıcı, uygulamanın kendi frontend klasöründeki package.json ve package-lock.json dosyalarını seçtiğinde dış hizmet açmadan analizi başlatabilir. Örnekte GPL-3.0-only hedefi, birleşik çalışma ve dağıtım seçilmiştir. Bunlar test bağlamıdır. Depoya lisans atamaz.

![Şekil 7. Proje dosyaları ve dağıtım bağlamı seçilmiş gerçek form](figures/course-upload.png)

Değerlendirilen kilit 82 paket kaydı içerir. Platforma özgü seçenekler nedeniyle bu sayı kurulumda eklenen paket sayısıyla aynı olmak zorunda değildir. Özet, eksik isteğe bağlı eş bağımlılığı OPTIONAL_PEER_ABSENT koduyla bildirir. Kullanıcı bu uyarıyı lisans çatışmasından ayırarak paket satırına geçer.

Paket ayrıntısında ham beyanın kaynağı, teknik gerekçe ve ifa durumu görüntülenir. Kurum Politikası sekmesi bağımsız kurum kararını verir. Rapor ve geçmiş aynı analiz kimliğini kullanır. [Sekiz ekranlı kullanıcı kılavuzu](../08-user-guide/README.md) bu adımları ayrı ayrı gösterir.

**İnceleme örneği.** Kilit dosyasındaki react kaydı doğrudan bir bağımlılıktır. MIT beyanı paket sürümüyle birlikte saklanır. İnceleyen kişi bildirimin teslim edilen üründe bulunup bulunmadığını denetler. Kurumun REVIEW kararı, lisansın yasaklandığı anlamına gelmez. [Entegrasyon testi](../../backend/tests/test_system_integration.py) aynı kimlik üzerinden rapor ve paket listesinin tutarlılığını sınar.

<!-- page -->

### 4.6 Gemini entegrasyonu ve yayın denetimi

Gemini 3.5 Flash-Lite adaptörüne [16] yalnız sınırlı özet ve izinli kaynak verisi iletilir. tr-1.1 istemi, sağlanan Türkçe ifade seçenekleriyle yapılandırılmış bir yanıt ister. Pydantic alan biçimini denetler. Ardından her atfın izinli kaynak kümesinde bulunması ve iddianın o madde için geçerli olması ayrı sınanır. Geçerli bir madde kimliği, yanlış bir iddiayı tek başına doğrulamaz.

Anahtar yalnız sunucu ortamında tutulur. Harici işlem öncesinde rezervasyon kaydedilir. Web profilinde erişim ve ücretsiz kota teyidi gerekir. Sağlayıcı varsayılan olarak kapalıdır. Kesinti, hatalı atıf ve biçim hatası ayrı kaydedilir. Uygulama başka sağlayıcıya kendiliğinden geçmez. [ADR-003](../adr/ADR-003-ai-and-rag-approach.md) koşulludur.

Önceki INT-006 denemesinde kullanıcı küçük bir analiz için gerçek Gemini çağrısı yaptı. Teknik sonuç CONDITIONAL, kurum kararı REVIEW oldu. Türkçe açıklama MIT izin bildirimi ile GPLv3 madde 4, 5 ve 6’ya atıf yaptı. Aşağıdaki görüntü, o kaydın geçici kopyasından sağlayıcı kapalıyken alındı.

![Şekil 8. Ayrı INT-006 analizinde yayımlanmış açıklama ve dört madde bağlantısı](figures/course-recorded-explanation.png)

Bu kayıt 82 paketli örneğe veya karşılaştırmalı pilotun ölçüm kümesine ait değildir. Yayımlanmış nesnenin biçimi 1/1 ve madde metadatası 4/4 eşleşti. Ham aday saklanmadığından iki aşamalı bağımsız şema ölçümü tamamlanamadı. Atıfların her iddiayı anlamsal olarak desteklediği bağımsız kişilerce puanlanmadı.

<!-- page -->

## 5. Yazılım Testleri

### 5.1 Test yöntemi ve gerçekleşen sonuçlar

[Birim ve entegrasyon testleri](../06-testing/test-strategy.md) girdi doğrulama, npm çözümleme, SPDX, kurallar, depolama ve yayın sınırlarını kapsadı. SQLite işlem hatasında geri alma, çapraz yabancı anahtar reddi ve yeniden başlatma sonrası tarihî raporun korunması sınandı. Sağlayıcı hataları için ağsız taşıma kullanıldı.

[FIN-001 temiz kurulumunda](../07-deployment/README.md) 348 backend ve 29 frontend testi geçti (377/377). Çekirdek ölçümü yedi dosyadaki 174 testle yapıldı. İkinci ölçüm, açıklama doğrulamasını içeren rag_context.py dosyasını da kapsadı ve tüm backend paketini çalıştırdı. Kapsam ölçümünde yeniden yürütülen testler toplama yalnız bir kez katıldı.

Tablo 9. Birim, entegrasyon ve işlevsel testlerden seçilen kanıtlar

| Kayıt | Sınanan davranış | Gözlenen sonuç |
|---|---|---|
| NRM-001–026 | Ham bildirim, ifade ağacı ve geçersiz SPDX girdisi | Normalizasyon ve ayrıştırma vakaları otomatik testlerde çalıştı. |
| AC-002 | Aynı adlı paketlerde iki sürüm | 1.2.0 ve 2.1.0 ayrı konumlarda kaldı. |
| AC-018 | Aynı teknik nesne ve iki politika sürümü | REVIEW ve DENY ayrı gerekçelerle kaydedildi. |
| INT-002 | Sekiz REST işlemi ve SQLite | 8/8 işlem doğrulandı. Yeniden açılan analiz sürümlerini korudu. |
| AC-030 | Sahte sağlayıcı, kota ve hatalı atıf | Aday yayımlanmadı. Temel rapor erişilebilir kaldı. |

### 5.2 Bulunan ve giderilen hatalar

DEV-003 sırasında bir bağlantı hedefi Git kısaltması gibi yorumlandı. İlk koşuda 48 test geçti, biri kaldı. Hedef türü ayrımı düzeltildikten sonra 49 test geçti. UI-010 sırasında dosya kaldırma ve sayfalama sonrasında klavye odağının yönetimi düzeltildi. [İlerleme günlüğü](../00-project-management/progress-log.md) ilk başarısız koşuyu ve sonraki düzeltmeleri ayrı kaydeder.

UI ve API testleri kullanıcının dosya hatasını görmesini ve karara ulaşmasını sınar. Paket komutlarını çalıştırmadan dosya okuma ve sağlayıcı kesintisinde rapora erişme ayrı sınama konularıdır. Bu testler tüm olası girdiler için güvenlik garantisi sağlamaz.

Şekil 9, analiz sürelerini aynı ölçekte gösterir. Her satırdaki değerler tek istemciyle yürütülen 30 yerel ölçüme aittir. Ağ ve canlı model gecikmesi bu sürelere dahil değildir.

![Şekil 9. Dört girdi grubu için yerel analiz süresi (ms). Beyaz çubuk p50, taralı çubuk p95 değeridir.](figures/course-latency.png)

<!-- page -->

### 5.3 Yerel performans

TST-006 ölçümü macOS ARM64 üzerinde tek istemciyle yapıldı. Dört girdi grubunda üç ısınma sonrası 30 seri tekrar alındı. Süreler küçükten büyüğe sıralanarak 15. ve 29. gözlemler p50 ve p95 olarak seçildi. Ölçüm sınırı, yerel ASGI isteğinden FastAPI yanıtının tamamlanmasına kadardır.

Tablo 10. Otuz tekrarda yerel analiz ve rapor süreleri

| Girdi | Analiz p50 / p95 (ms) | Rapor p50 / p95 (ms) |
|---|---|---|
| Yalnız manifest | 5,079 / 8,328 | 2,356 / 5,158 |
| Küçük kilit v2 | 11,420 / 23,494 | 5,563 / 10,800 |
| Küçük kilit v3 | 11,095 / 24,555 | 5,623 / 14,985 |
| Proje 82 | 115,139 / 265,030 | 48,072 / 94,906 |

82 bağımlılıklı projede analiz p95 süresi medyanın yaklaşık 2,30 katıydı. Bu fark tek başına darboğazın hangi bileşende olduğunu göstermez. Ağ, tarayıcı ve canlı model gecikmeleri hariç tutuldu. Tek istemci ve kısa koşu, eşzamanlı hizmet yükünü temsil etmez. Gecikme kabul eşiği önceden kesinleştirilmediği için bu ölçümler betimseldir.

### 5.4 Başarı ölçütleri

Tablo 11. Önceden belirlenen hedefler ve gözlemler

| Ölçüt | Sonuç | Yorum |
|---|---|---|
| SUC-001 kabul | 29/39 · %74,36 | %100 hedefi karşılanmadı. |
| SUC-002 kural | 15/15 | İki karar etiketi ve gerekli maddeler eşleşti. |
| SUC-003 yanlış izin | 0/14 | 3 DENY ve 11 REVIEW vakasında yanlış ALLOW yok. |
| SUC-004 şema | Ölçülemedi | Pilot yayını yok. Hedef %100. |
| SUC-005 atıf doğruluğu | Ölçülemedi | Bağımsız değerlendirme yok. Hedef en az %95. |
| SUC-006 dayalılık | Ölçülemedi | Denetlenebilir pilot iddiası yok. Hedef en az %90. |
| SUC-007 kapsam | %95,14 ve %95,28 | Her iki ölçüm de %80 eşiğini geçti. |

Bir ALLOW referansı yanlış izin paydasının dışında tutuldu. Olumsuz 14 örnekte sıfır hata gözlenmesi, görülmemiş vakalarda hata olasılığının sıfır olduğu anlamına gelmez. Sekiz REST işlemi ve 68 gereksinim izi doğrulandı. Bu sayılar kabul oranından ayrı raporlandı.

<!-- page -->

### 5.5 AI güvenilirliği ve keşifsel pilot

[Güvenlik testleri](../06-testing/group-two-evaluation.md) sahte taşıyıcıyla anahtarın yalnız yetkili başlıkta kaldığını ve özel verilerin gövdeye taşınmadığını sınadı. Şema kontrolü alanların yapısını denetler. Atıf kontrolü ise kaynağın varlığını ve iddiaya dayanak oluşturmasını ayrı ele alır. Bu örnekler canlı modelin genel doğruluğunu ölçmez.

[RES-014 pilotu](../06-testing/academic-pilot.md) aynı yedi vakayı üç kolda üçer kez değerlendirmeyi amaçladı. A yalnız kuralları, B yalnız dil modelini, C kural ve kaynak destekli açıklamayı kullanır. 63 plan satırının 21’i deterministik, altısı sentetik kesinti ve altısı kaynak engelidir. Kalan 30 yerin dördü rezerve edildi. 26 yer bekliyor.

Tablo 12. Pilot rezervasyonlarının protokol ve kola göre dağılımı

| Protokol ve kol | Yayın / rezervasyon | Gözlem |
|---|---|---|
| v2, B | 0 / 2 | İki yerel doğrulama reddi |
| v2, C | 0 / 1 | Zaman aşımı, tüketim belirsiz |
| v3, B | 0 / 1 | HTTP hatası, model çalışması belirsiz |
| Bekleyen | 26 yer | Gönderilmedi, başarısızlık sayılmadı. |

A kolunda yedi farklı vakanın teknik ve kurum etiketleri eşleşti. Üçer tekrar yalnızca yedi farklı vaka sağladı. v2 B kolundaki iki yanıtın teknik etiketi 1/2, kurum etiketi 2/2 eşleşti. İki adayda da iddia dizisi boştu. Yerel doğrulama ikisini reddetti. Etiket eşleşmesi, açıklamanın yayımlanabilmesi için yeterli olmadı.

v2 C denemesi 20.719,498 ms sonra zaman aşımına uğradı. v3’te akademik zaman aşımı 45 saniyeye çıkarıldı ve B koluna açık çekimserlik biçimi eklendi. v3 B denemesi 3.568,545 ms sonra HTTP hata yanıtı aldı. Kesin durum numarası saklanmadı. Modelin çalışıp çalışmadığı ve tüketim bilinmiyor. İki süre yerel geçen süredir.

**Pilot tamamlanamadı.** Dört rezervasyon sayaçta kaldı ve 26 gönderim bekliyor. Protokol dilimleri birleştirilmedi. Yayımlanan pilot açıklaması ve karşılaştırılabilir çift sayısı sıfırdır. Bağımsız iki insan değerlendirmesi yapılmadı. Başarısız gönderimler kalite oranı olarak yorumlanamaz. Hibrit yaklaşımın üstünlüğü kanıtlanmadı.

### 5.6 Sunum planı

Tablo 13. Proje ve bulgular için önerilen 13 dakikalık anlatım

| Konu | Süre |
|---|---|
| Problem, hedef kullanıcılar ve kapsam | 2 dakika |
| Gereksinimler ve tasarım tercihleri | 2 dakika |
| Teknolojiler, bağımlılık analizi ve RAG | 3 dakika |
| Uygulama ve kayıtlı açıklama örneği | 3 dakika |
| Testler, pilotun sınırları ve sonuç | 3 dakika |

<!-- page -->

## 6. Sonuç ve Değerlendirme

### 6.1 Gerçekleştirilen işlevler ve katkı

Temel bulgu, bir bağımlılığın teknik olarak belirli koşullarla kullanılabilir görünmesiyle kurumun onu dağıtıma kabul etmesinin farklı kanıtlar gerektirmesidir. Örnekteki MIT bildirimi bu farkı somutlaştırır. Madde yükümlülüğün dayanağını açıklar. Bildirimin gerçekten teslim edildiğini doğrulamak için ayrıca ürün kanıtı gerekir.

Çalışma, bu ayrımı kaynaklı kararlara ve tarihî raporlara taşıdı. Sistem kesinti durumunda da deterministik raporu korudu. Kural doğruluğu sabit vakalar için gösterildi. Ürün düzeyindeki kabul ise eksik kaldı. Test tesliminin kabulü nihai sistem onayı anlamına gelmez.

FR-001–028 kapsamındaki paket, kanıt ve karar akışı ile FR-034–039 kapsamındaki Türkçe ekranlar ve geçmiş, yerel örnekte birlikte çalıştı. FR-030 için tekil canlı bağlantı kanıtı bulunuyor. Bu kanıt AI kalite ölçümlerini kapatmaz. Eksik beyanlar incelemeye yönlendirilerek ve model hataları çekirdek rapordan ayrılarak yanlış güven riski sınırlandı.

### 6.2 Sınırlılıklar ve gelecek çalışmalar

Tablo 14. Karşılanmayan on kriterin kanıt durumu

| Durum | Kriterler | Tamamlama ihtiyacı |
|---|---|---|
| Kısmi | AC-015, 027, 028, 036 | Ücret olgusu değişen eş örnek, kaynak talimatı, kalıcı günlükler ve karşılaştırılabilir AI süreleri |
| Engelli | AC-008, 024, 039 | Onaylı dosya ve bağlam sınırları, ortak temiz hedef ortam |
| Ölçülmedi | AC-025, 031 | Bağımsız şema denetimi ile iddia ve atıf değerlendirmesi |
| Karşılanmadı | AC-037 | Diğer tüm zorunlu kriterlerin birlikte karşılanması |

Öncelik, olumsuz ve belirsiz vakaların çeşitlendirilmesi ile yerel kurulumun onaylanmış temiz hedefte tekrarlanmasıdır. İleride ayrıca onaylanacak bir karşılaştırmada, bağımsız değerlendiriciler kaynak destekli etiketleri model yanıtlarını görmeden belirlemeli ve anlaşmazlıklar kaydedilmelidir. Yeterli sayıda eş gözlem oluşmadan yaklaşım sıralaması yapılmamalıdır. Mevcut pilot durdurulmuş halde kalır.

**Kullanım sınırı.** Bulgular incelenen sürümlere, dosyalara, kullanım bağlamına ve örnek kurum politikasına bağlıdır. Rapor hukuki görüş veya ürünün mevzuata uygunluk garantisi sunmaz.

<!-- page -->

## 7. Kaynakça

Numaralar metindeki atıfları, SRC kodları proje envanterindeki kayıtları gösterir. Bağlantılar araştırmada kullanılan sürümlere veya ilgili proje belgelerine gider.

[1] Open Source Initiative. [The Open Source Definition](https://opensource.org/osd). SRC-001.

[2] Open Source Initiative. [The MIT License](https://opensource.org/license/mit). SRC-026.

[3] Free Software Foundation. [GNU General Public License, version 3](https://opensource.org/license/gpl-3.0), §§4–6. SRC-037.

[4] SPDX. [SPDX License List](https://spdx.org/licenses/). Projede sabitlenen veri v3.29.0. SRC-018.

[5] SPDX. [SPDX Specification 3.0.1, Annex B](https://spdx.github.io/spdx-spec/v3.0.1/annexes/spdx-license-expressions/). SRC-041.

[6] OpenChain Project. [License Compliance Specification 2.1](https://github.com/OpenChain-Project/License-Compliance-Specification/blob/master/ISO-5230-2020/en/ISO-5230-2020.md). ISO/IEC 5230:2020. SRC-047.

[7] npm. [package-lock.json, CLI v11](https://docs.npmjs.com/cli/v11/configuring-npm/package-lock-json/). SRC-059.

[8] OSS Review Toolkit. [ORT introduction](https://oss-review-toolkit.org/ort/docs/intro) ve [Evaluator](https://oss-review-toolkit.org/ort/docs/tools/evaluator). SRC-121 ve SRC-119.

[9] FOSSology. [Sürüm 4.7.3](https://github.com/fossology/fossology/releases/tag/4.7.3) ve [proje belgeleri](https://github.com/fossology/fossology/wiki/). SRC-122.

[10] ScanCode Toolkit. [Kararlı sürüm belgeleri](https://scancode-toolkit.readthedocs.io/en/stable/). SRC-134.

[11] GitHub. [Dependency review](https://docs.github.com/en/code-security/concepts/supply-chain-security/dependency-review). SRC-148.

[12] Tan ve diğerleri. [LicenseGPT, yazar sürümü](https://arxiv.org/html/2501.00106v2). SRC-154.

[13] Xu ve diğerleri. [LiCoEval, yazar sürümü](https://arxiv.org/html/2408.02487v3). SRC-155.

[14] Ben Khalifa, Ben Messaoud ve Mkaouer. [LARK araştırma artefaktı](https://github.com/ilyes-bk/LARK-Python-Specialized-License-Analysis-with-RAG-and-Knowledge-Graphs). SRC-162.

[15] Lewis ve diğerleri. [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401). 2020. SRC-084.

[16] Google AI for Developers. [Gemini 3.5 Flash-Lite](https://ai.google.dev/gemini-api/docs/models/gemini-3.5-flash-lite) ve [yapılandırılmış çıktı](https://ai.google.dev/gemini-api/docs/structured-output). ADR-003.

**Proje kayıtları.** [Akademik rapor](academic-report.md), [test ve değerlendirme raporu](../06-testing/final-test-evaluation.md), [kabul tablosu](../06-testing/acceptance-status.csv) ve [yönerge kontrol listesi](course-requirements-checklist.md).
