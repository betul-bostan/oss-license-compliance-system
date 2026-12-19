# Yapay Zekâ Destekli Açık Kaynak Lisans Uyumluluk Analiz Sistemi

Yazılım Mühendisliği dersi · Akademik proje raporu

| Kapak bilgisi | Değer |
|---|---|
| Hazırlayan | Betül Bostan |
| Üniversite | ........................................................ |
| Fakülte ve bölüm | ........................................................ |
| Öğrenci numarası | ........................................................ |
| Ders kodu | ........................................................ |
| Öğretim elemanı | ........................................................ |
| Tarih | 19 Aralık 2026 |
| Belge | FIN-004 · Sürüm 0.1 |

[Proje deposu](https://github.com/betul-bostan/oss-license-compliance-system) · [İncelenen uygulama sürümü](https://github.com/betul-bostan/oss-license-compliance-system/tree/f9628b2e4144c4bd69f607a122d257957cb28010)

<!-- page -->
## Türkçe özet

Bir npm paketinin lisans adını bilmek, o paketin belirli bir ürünle hangi koşullarda dağıtılabileceğini belirlemeye yetmez. Bu çalışmada bağımlılığın sürümünü, lisans kanıtını ve kullanım bağlamını birlikte inceleyen Türkçe bir karar destek sistemi geliştirildi. Sistem, manifest ile kilit dosyasını çalıştırmadan okur. SPDX ifadelerini ayrıştırır, yönlü kurallarla teknik uyumluluğu değerlendirir ve örnek kurum politikasını ayrı uygular. İsteğe bağlı dil modeli, doğrulanmış lisans maddelerinden açıklama oluşturur.

377 otomatik test geçti. Dondurulmuş 15 kural vakasında beklenen kararlar ve dayanaklar eşleşti. İzin verilmemesi beklenen 14 vakada yanlış izin görülmedi. Buna karşılık 39 kabul kriterinin 29’u karşılandı. Tek canlı Gemini örneğinde dört atıflı Türkçe açıklama görüntülendi. Ayrı yürütülen keşifsel pilot, karşılaştırılabilir yanıt çifti üretmeden durdu. Bu sonuçlar sınırlı vaka kümesinde karar izlenebilirliğini destekler. Dil modelinin doğruluğu artırdığını göstermez.

**Anahtar kelimeler** — açık kaynak yönetişimi, npm, SPDX, lisans uyumluluğu, karar desteği, RAG

## Abstract

Knowing a package’s license name alone does not establish the conditions for distributing it with a product. This project developed a Turkish-language decision support system that connects npm dependency versions, license evidence and usage context. It parses manifests and lockfiles without executing uploaded content, evaluates directional compatibility rules and records institutional policy decisions separately. An optional language model generates explanations from selected license clauses.

All 377 automated tests passed. Both decision labels and required evidence matched the references in 15 frozen rule cases. No false permission was observed among the 14 cases requiring denial or review. The system met 29 of 39 acceptance criteria. One live Gemini integration example produced a Turkish explanation with four citations. A separate exploratory pilot ended without comparable response pairs. The results demonstrate traceability within the tested cases. They do not establish a performance advantage for the hybrid approach.

**Keywords** — open source governance, npm, SPDX, license compliance, decision support, retrieval-augmented generation

<!-- page -->
## 1. Giriş ve problem tanımı

Geliştirici, bir paketi projeye eklerken çoğu zaman yalnızca bir ad ve sürüm aralığı görür. Dağıtım sırasında ise hangi sürümün kullanıldığı, paketin başka hangi paketleri getirdiği ve hangi lisans metninin geçerli olduğu önem kazanır. Örneğin bir projenin MIT lisanslı bir bileşeni içermesi, o bileşenin telif ve izin bildirimlerinin ürünle birlikte teslim edildiğini göstermez [2].

Bu ayrım üç soruyu doğurur. Dosyalardan hangi bilgiler güvenle çıkarılabilir? Bu bilgiler belirli bir hedef lisans için hangi yükümlülükleri doğurur? Bir dil modeli, doğrulanmış kararı değiştirmeden gerekçeyi kullanıcıya nasıl aktarabilir?

## 2. Amaç, kapsam ve katkı

Çalışmanın amacı, geliştiricinin bir kararın nedenini paket konumundan kaynak maddesine kadar izleyebilmesidir. Ekip lideri ve açık kaynak yönetişimi sorumlusu da aynı kaydı inceleyebilir. Bu kullanıcı profilleri proje analizinden türetildi. Kullanıcı görüşmelerine dayalı bir kullanılabilirlik araştırması yapılmadı.

İlk sürüm npm ekosistemini, package.json ve kök package-lock.json v2/v3 dosyalarını kapsar. Kullanıcı Türkçe arayüzden kayıtlı analizlere, sürümlü lisans bilgilerine ve isteğe bağlı açıklamalara ulaşabilir. Kaynak kodun tamamını taramaz. Bir manifestteki tüm paketlerin gerçekten kurulduğunu, dağıtıldığını veya yükümlülüklerin eksiksiz yerine getirildiğini kanıtlamaz.

**Katkı.** Teknik uyumluluğu, kurumun izin kararını ve açıklamanın yayımlanabilirliğini aynı analizde ayrı ayrı görünür kılmak projenin temel tasarım katkısıdır. Böylece modelin yanıt veremediği durumda da geliştirici kanıtı inceleyebilir. Katkı, bu bileşenlerin akademik bir npm uygulamasında birlikte sınanmasıyla sınırlıdır. Alanın ilk örneği veya benzer araçlardan üstün olduğu ileri sürülmemektedir.

### 2.1 Değerlendirme yaklaşımı

İlk iki soru için sabit kural vakaları, olumsuz örnekler ve gerçek bir npm projesi kullanıldı. Üçüncü soru için yayın sınırı sahte sağlayıcılarla, gerçek bağlantı tekil bir kullanıcı denemesiyle sınandı. Yaklaşımları karşılaştırmayı amaçlayan pilot ayrı bir araştırma olarak ele alındı.

<!-- page -->
## 3. Kavramsal çerçeve

### 3.1 Açık kaynak ve lisans yükümlülükleri

Açık Kaynak Tanımı, kaynak koda erişimin yanında yeniden dağıtım ve türetilmiş eserler gibi koşulları da kapsar [1]. Bir lisansın SPDX listesinde kimlik taşıması, OSI onayı veya belirli bir kullanım için izin anlamına gelmez [4, 5]. SPDX, kanıtın ortak bir gösterimle aktarılmasına hizmet eder.

İzin verici lisanslarda dahi bildirim yükümlülükleri bulunabilir. MIT metninde telif ve izin bildiriminin kopyalara veya yazılımın önemli bölümlerine eklenmesi istenir [2]. GPLv3’te değiştirilmeden aktarılan kaynak, değiştirilmiş kaynak ve nesne kodu dağıtımı farklı koşullara bağlanır [3, §§4–6]. Bu nedenle bir bağımlılığın adı ve lisansı aynı kaldığında bile dağıtım biçimi değerlendirmeyi değiştirebilir.

### 3.2 Yönetişim ve sorumluluk

Açık kaynak yönetişimi, bir kurumun bileşenleri nasıl kaydettiğini, lisansları kimin incelediğini ve dağıtım öncesinde hangi kanıtların arandığını belirler. OpenChain ISO/IEC 5230:2020 kapsamındaki politika, sorumluluk, içerik inceleme ve uyumluluk çıktıları bu çalışmanın tasarımına yön verdi [6, §§3.1–3.4].

| Yönetişim ihtiyacı | Sistemdeki karşılık | Kurumda kalan sorumluluk |
|---|---|---|
| Envanter | Paket, sürüm, konum ve kaynak | Envanteri dağıtılan ürünle karşılaştırma |
| İnceleme | Gerekçe, kural sürümü ve madde | İstisna ve ek izinleri doğrulama |
| Yükümlülük | Eylem ve ifa durumu | Teslim belgelerini hazırlama |
| Denetim | Zaman ve analiz kimliğiyle geçmiş | Sorumlu atama ve süreç denetimi |

Örneğin bir bildirimin gerekli olduğunu belirlemek ile ürünün yanında gerçekten yer aldığını doğrulamak iki ayrı işlemdir. İkinci işlem için kanıt yoksa inceleme açık kalır. Bu uygulama süreç sertifikasyonu veya hukuki danışmanlık sağlamaz.

<!-- page -->
## 4. Literatür ve benzer sistemler

Karşılaştırmada birim olarak aracın işlediği veri ve ürettiği karar alındı. [BEN-001–006](../02-benchmark/benchmark-analysis-report.md) çalışması belgeler ve yayınlar üzerinden yapıldı. Araçlar ortak bir donanımda çalıştırılmadığı için performans sıralaması yapılmadı.

| Sistem | Öne çıkan yöntem | Bu projeye etkisi |
|---|---|---|
| ORT [8] | Bağımlılık analizi, tarama ve politika değerlendirmesini aşamalara ayırır. | Kanıt edinme ile politika kararı ayrıldı. |
| FOSSology [9] | Dosya bulgularını insan incelemesiyle ilişkilendirir. | Aday beyan ve kesinleşmemiş durum ayrı saklandı. |
| ScanCode [10] | Lisans metni ve paket verisini tarar. | Kanıt kaynağının gösterimi benimsendi. Tam metin taraması kapsam dışında kaldı. |
| GitHub Dependency Review [11] | Değişiklik isteğinde bağımlılık farkını inceler. | Bu MVP, yüklenen dosyaların belirli bir andaki durumunu inceler. |

### 4.1 Dil modeli araştırmalarının sınırları

Tan ve arkadaşlarının LicenseGPT çalışması veri lisanslarının ticari kullanım yorumuna odaklanır [12]. Xu ve arkadaşlarının LiCoEval çalışması ise dil modelinin ürettiği kodla ilişkili lisans ve telif bilgisini ele alır [13]. İlkinde değerlendirme birimi veri lisansı, ikincisinde üretilen kod ile referans arasındaki ilişkidir. Bu çalışmanın birimi, kullanım bağlamı verilmiş bağımlılık ve hedef lisans çiftidir. Yayınlardaki oranlar proje için başarı eşiği olarak alınmadı.

LARK, bağımlılık uyumluluğu ile kaynak destekli açıklamayı bir araya getirdiği için daha yakın bir örnektir [14]. LARK’ın bilgi grafı yaklaşımına karşılık bu projede belge sürümü ve madde kimliği önceden bilinen sınırlı bir kayıt kümesi kullanıldı. Bu seçim erişim yolunu denetlenebilir tutar. Kapsam dışı lisansları ve özel sözleşmeleri yorumlama gücü sınırlıdır.

<!-- page -->
## 5. Geliştirme süreci ve gereksinimler

Araştırma bulguları ve benzer sistem incelemeleri önce gereksinim adaylarına, sonra yazılım gereksinimlerine dönüştürüldü. Öğretim elemanının AI entegrasyonu beklentisi [CR-001](../00-project-management/change-requests/CR-001-ai-integration.md) ile kayda alındı. Tek ekosistem seçimi, teknoloji yığını ve sağlayıcı koşulları ayrı mimari kararlarda tutuldu. Bu sıra, açıklama bileşeninin karar motoruna yeni yetki kazandırmasını önledi.

[SRS](../03-requirements/software-requirements-specification.md) kapsamında 39 fonksiyonel, 15 fonksiyonel olmayan ve 14 AI gereksinimi tanımlandı. [İzlenebilirlik matrisi](../03-requirements/requirements-traceability-matrix.md) 68 gereksinim için 39 kabul kriterine giden 87 bağlantı içerir. Örneğin FR-027 ve NFR-004, AC-019 üzerinden olumsuz vakalarda yanlış izin kontrolüne bağlanır. Bir bağlantının varlığı, ilgili kriterin geçtiğini göstermez.

## 6. Teknoloji seçimleri

| Bileşen | Doğrulanan sürüm | Seçim gerekçesi |
|---|---|---|
| Python ve FastAPI | 3.13.18 ve 0.168.1 | Kurallar ve HTTP iş akışı aynı dilde sınanabilir. OpenAPI sözleşmesi uygulamadan üretilir. |
| Pydantic ve Uvicorn | 2.14.4 ve 0.57.0 | Veri biçimi denetlenir, ASGI uygulaması yerel olarak sunulur. |
| SQLite | 3.55.0 | Ayrı sunucu gerektirmeden işlem ve yabancı anahtar bütünlüğü sağlar. |
| React ve TypeScript | 19.2.9 ve 5.9.3 | Aynı paket görünümü sonuç ve rapor ekranlarında kullanılabilir. |
| Vite ve Tailwind CSS | 8.4.4 ve 4.3.5 | Yerel vekil, derleme ve tutarlı durum biçimleri sağlar. |
| Node.js ve npm | 26.15.0 ve 11.21.3 | İstemcinin kilitli kurulumu ve testlerini çalıştırır. |
| Pytest ve coverage.py | 9.2.0 ve 7.10.7 | Geçici veri tabanlarıyla hatalar ve yürütülen satırlar ölçülür. |

[Temiz kopya doğrulaması](../07-deployment/README.md) macOS ARM64 ve önbellekteki paketlerle yapıldı. Bu ortam diğer işletim sistemleri için taşınabilirlik kanıtı sağlamaz.

<!-- page -->
## 7. Sistem mimarisi

Katmanlı modüler monolit, tek bir yerel kurulum içinde 13 sorumluluk alanını ayırır. React dosya seçimi ve durum gösterimini, FastAPI HTTP sınırını üstlenir. Uygulama akışı hangi işlemin yapılacağını belirler. Alan katmanı lisans ve politika kurallarını yürütür. Altyapı, SQLite ile dış hizmetlere erişimi sağlar. [Modül rehberi](../04-architecture/technical-guide.md) her sorumluluğu uygulamadaki karşılığına bağlar.

![Şekil 1. Dört katman ve dış hizmetlere erişim sınırı](figures/architecture.png)

### 7.1 Uygulama sınırları

Dosyayı çözümleyen bileşen bir kayıt servisine ihtiyaç duymadan çalışır. Yalnız doğrulanmış genel npm kökeni ve kesin sürüm varsa kullanıcı tercihiyle ek bilgi istenebilir. Model adaptörü ise sınırlı bir açıklama isteği alır. Böylece açıklama hizmetinin kesilmesi kayıtlı teknik sonucu ortadan kaldırmaz.

### 7.2 Tasarımın sınanması

Bağımlılıkların yönünü sınamak için aynı SQLite kaydı iki sahte sağlayıcıyla yeniden açıldı. Her iki durumda da açıklama isteğine verilen bağlam aynı kaldı. Teknik bulgular ile politika kararlarının değişmediği [AC-023 testinde](../../backend/tests/test_final_acceptance.py) kontrol edildi. Bu deney, sağlayıcı değişiminin uygulama sınırındaki etkisini sınar. Gerçek sağlayıcıların dil kalitesini karşılaştırmaz.

<!-- page -->
## 8. Veri modeli, UML ve REST

Bir projenin analizleri ayrı kimliklerle saklanır. Analiz düğümleri ve bağımlılık ilişkileri, kanıt, teknik sonuç, politika kararı ve rapor kayıtlarına bağlanır. Lisans girdileri ve maddeler sürümlüdür. AI denemeleri ve atıflar ayrıca kaydedilir. [Veri sözlüğü](../05-design/data-dictionary.md) ile uygulanan 12 tablo, bir analizin başka bir analizdeki bağımlılığa yanlış bağlanmasını bileşik yabancı anahtarlarla engeller.

![Şekil 2. UML sıralama görünümünde temel kayıt işlemi](figures/uml-sequence.png)

[Sınıf, bileşen ve dağıtım diyagramları](../05-design/uml-and-process-diagrams.md) ek tasarım görünümleridir. Aşağıdaki yollar /api/v1/analyses köküne göredir. {id} analiz kimliğidir.

| İşlem | Yöntem ve göreli yol | Çıktı |
|---|---|---|
| 201 / 202 | POST ve GET kök | Yeni analiz ve sayfalı geçmiş |
| 203 / 204 | GET /{id} ve /{id}/dependencies | Özet ve paket sonuçları |
| 205 / 206 | GET /{id}/policy ve POST /{id}/explanations | Kurum kararları ve açıklama denemesi |
| 207 / 208 | GET /{id}/explanations/latest ve /{id}/report | Son deneme ve birleşik rapor |

İşlem numaraları API sözleşmesindeki kimliklerdir. Açıklama talebinde HTTP 201, deneme kaydının oluştuğunu bildirir. Yayımlanan içerik için ayrıca SUCCEEDED durumu aranır.

<!-- page -->
## 9. npm bağımlılık analizi ve SPDX

### 9.1 Beyandan çözümlenen sürüme

Manifestteki ^1.2.0 ifadesi bir aralıktır. Kilitte 1.3.0 görülürse bu sürüm aralıkla karşılaştırılabilir. Kilit yoksa uygulama kurulu sürümü tahmin etmez. Kilit dosyasındaki sürüm de fiziksel kurulumun birebir kanıtı sayılmaz [7].

![Şekil 3. Geçerli girdiden sürümlü rapora ilerleyen analiz akışı](figures/analysis-flow.png)

v2 ve v3 kilitlerindeki packages alanı konuma göre indekslenir. Aynı adlı paketler farklı konumlarda korunur. Uygun üst dizin aranırken eş bağımlılıklar ve isteğe bağlı beyanlar dikkate alınır. En yakın aday sürümle uyuşmuyorsa daha uzaktaki uygun sürüme sessizce geçilmez. Hazır graf üzerinde genişlik öncelikli arama, kökten erişimi ve dolaylı rolleri belirler. Bu gezinti V düğüm ve E kenar için O(V+E) zaman alır. JSON okuma, konum arama ve sürüm denetimi ek maliyetlerdir.

### 9.2 İfade yapısı ve belirsizlik

Normalizasyon ham beyanı, kaynak türünü ve sürümü korur. SPDX License List v3.29.0 sözlüğü kimlikleri doğrular [4]. Sınırlı özyinelemeli ayrıştırıcı ifadeyi sözdizimi ağacına dönüştürür [5]. WITH istisnayı ilgili terime bağlar. AND, OR’dan önce değerlendirilir. Parantez önceliği değiştirir.

Örneğin (MIT OR BSD-3-Clause) AND Apache-2.0 ifadesinde iki alternatifin ikisinde de Apache koşulları incelenir. Belirsiz GNU GPL beyanı için sürüm atanmaz. Çelişen kanıtlar korunur. Kimliğin sözdizimsel geçerliliği yönlü uyumluluk sonucunu belirlemez.

<!-- page -->
## 10. Uyumluluk ve kurum politikası

### 10.1 Yönlü teknik değerlendirme

Kuralın girdisi kaynak lisans, hedef lisans, kullanım biçimi ve kanıttır. Kaynak ile hedefin yerini değiştirmek farklı bir sorudur. MIT koşullarının korunabildiği GPLv3 dağıtımından, GPLv3 kapsamındaki kodun yalnız MIT altında dağıtılabileceği sonucu çıkmaz [2, 3]. [Kural motoru](../05-design/rule-based-policy-engine-design.md) yön ve sürüm eşleşmesini, istisnaları ve ilgili maddeleri kontrol eder.

AND dalında yükümlülükler birlikte ele alınır. OR dalında uygulanabilir alternatifler önce teknik sonuca, eşitlikte ifade sırasına göre seçilir. Seçilen yol gerekçeye kaydedilir. Eş öncelikli kurallar çeliştiğinde veya gerekli madde bulunamadığında otomatik izin oluşturulmaz.

### 10.2 Aynı pakette iki farklı etiket

| Soru | İncelenen örnekteki yanıt |
|---|---|
| Hangi kanıt var? | Kilit dosyasında MIT beyanı ve sürümlü izin bildirimi |
| Hedef ve kullanım nedir? | GPL-3.0-only, birleşik çalışma ve dağıtım |
| Teknik sonuç nedir? | CONDITIONAL. MIT bildirimi korunmalı, ilgili dağıtım koşulları incelenmeli. |
| Kurum kararı nedir? | REVIEW. Yükümlülüğün yerine getirildiğine ilişkin yeterli kayıt yok. |
| Hangi işlem gerekir? | Teslim edilecek üründeki bildirim ve kaynak sağlama koşullarını denetlemek |

Teknik motor COMPATIBLE, CONDITIONAL, INCOMPATIBLE veya UNKNOWN üretir. Örnek politika doğrulanmış yasağa DENY, kanıt eksikliğine REVIEW verir. ALLOW için uygulanabilir izin ve gerekli ifa kanıtı aranır. Ayrı bir politika sürümü aynı teknik sonuç için başka bir karar verebilir. [AC-018](../../backend/tests/test_final_acceptance.py) bu ayrımı iki politika sürümüyle sınar.

Yeni analizde compatibility-1.0.1 kuralları, kb-1.1.0 bilgi tabanı ve POL-EX-001@0.1 politikası birlikte kaydedilir. Böylece eski rapor yeni politika ile sessizce yeniden yorumlanmaz.

<!-- page -->
## 11. Gemini, kaynak erişimi ve güvenlik

LLM, kendisine verilen bağlamdan metin üreten büyük dil modelidir. RAG yaklaşımı üretim öncesinde ilgili belgelerden kanıt getirir [15]. Bu uygulamada aranacak maddeyi teknik motorun dayanağı belirler. Erişim, vektör benzerliği yerine SPDX kimliği, belge sürümü ve madde anahtarıyla gerçekleşir.

![Şekil 4. AI kapalıyken de erişilebilen karar ve rapor akışı](figures/decision-rag.png)

### 11.1 Kaynak seçimi

Bilgi deposu 12 lisans ve bir istisnayı sürümlü olarak saklar. Aynı maddeler tekilleştirilir. Gerekli istisnalar ve çapraz referanslar korunur. Kaynak bütünlüğü doğrulanamazsa veya zorunlu kanıt bağlama sığmazsa açıklama başlatılmaz. Benzer görünen bir paragraf, eksik sürümün yerine kullanılmaz.

### 11.2 Yayın denetimi

Gemini 3.5 Flash-Lite adaptörüne yalnız sınırlı özet ve izinli kaynak verisi iletilir. tr-1.1 istemi, sağlanan Türkçe ifade seçenekleriyle yapılandırılmış bir yanıt ister. Pydantic alan biçimini denetler. Ardından her atfın izinli kaynak kümesinde bulunması ve iddianın o madde için geçerli olması ayrı sınanır. Geçerli bir madde kimliği, yanlış bir iddiayı tek başına doğrulamaz.

Anahtar yalnız sunucu ortamında tutulur. Harici işlem öncesinde rezervasyon kaydedilir. Web profilinde erişim ve ücretsiz kota teyidi gerekir. Sağlayıcı varsayılan olarak kapalıdır. Kesinti, hatalı atıf ve biçim hatası ayrı kaydedilir. Uygulama başka sağlayıcıya kendiliğinden geçmez. [ADR-003](../adr/ADR-003-ai-and-rag-approach.md) koşulludur.

<!-- page -->
## 12. Uygulama senaryoları

### 12.1 Proje dosyalarını inceleme

Kullanıcı, uygulamanın kendi frontend klasöründeki package.json ve package-lock.json dosyalarını seçtiğinde dış hizmet açmadan analizi başlatabilir. Örnekte GPL-3.0-only hedefi, birleşik çalışma ve dağıtım seçilmiştir. Bunlar test bağlamıdır. Depoya lisans atamaz.

![Şekil 5. Proje dosyaları ve dağıtım bağlamı seçilmiş gerçek form](../08-user-guide/screens/upload.png)

Değerlendirilen kilit 82 paket kaydı içerir. Platforma özgü seçenekler nedeniyle bu sayı kurulumda eklenen paket sayısıyla aynı olmak zorunda değildir. Özet, eksik isteğe bağlı eş bağımlılığı OPTIONAL_PEER_ABSENT koduyla bildirir. Kullanıcı bu uyarıyı lisans çatışmasından ayırarak paket satırına geçer.

Paket ayrıntısında ham beyanın kaynağı, teknik gerekçe ve ifa durumu görüntülenir. Kurum Politikası sekmesi bağımsız kurum kararını verir. Rapor ve geçmiş aynı analiz kimliğini kullanır. [Sekiz ekranlı kullanıcı kılavuzu](../08-user-guide/README.md) bu adımları ayrı ayrı gösterir.

<!-- page -->
### 12.2 Kayıtlı gerçek açıklamayı inceleme

Önceki INT-006 denemesinde kullanıcı küçük bir analiz için gerçek Gemini çağrısı yaptı. Teknik sonuç CONDITIONAL, kurum kararı REVIEW oldu. Türkçe açıklama MIT izin bildirimi ile GPLv3 madde 4, 5 ve 6’ya atıf yaptı. Aşağıdaki görüntü, o kaydın geçici kopyasından sağlayıcı kapalıyken alındı.

![Şekil 6. Ayrı INT-006 analizinde yayımlanmış açıklama ve dört madde bağlantısı](../08-user-guide/screens/recorded-explanation.png)

Bu kayıt 82 paketli örneğe veya karşılaştırmalı pilotun ölçüm kümesine ait değildir. Yayımlanmış nesnenin biçimi 1/1 ve madde metadatası 4/4 eşleşti. Ham aday saklanmadığından iki aşamalı bağımsız şema ölçümü tamamlanamadı. Atıfların her iddiayı anlamsal olarak desteklediği bağımsız kişilerce puanlanmadı.

<!-- page -->
## 13. Test stratejisi ve bulgular

### 13.1 Otomatik testler ve kapsam

[Birim ve entegrasyon testleri](../06-testing/test-strategy.md) girdi doğrulama, npm çözümleme, SPDX, kurallar, depolama ve yayın sınırlarını kapsadı. SQLite işlem hatasında geri alma, çapraz yabancı anahtar reddi ve yeniden başlatma sonrası tarihî raporun korunması sınandı. Sağlayıcı hataları için ağsız taşıma kullanıldı.

![Şekil 7. Başarılı test sayıları ve toplam](figures/tests.png)

Çekirdek ölçümü yedi dosyadaki 174 testle yapıldı. İkinci ölçüm, açıklama doğrulamasını içeren rag_context.py dosyasını da kapsadı ve tüm backend paketini çalıştırdı. Kapsam ölçümünde yeniden yürütülen testler toplama yalnız bir kez katıldı.

![Şekil 8. İki ayrı kapsam tanımı ve önceden belirlenen eşik](figures/coverage.png)

Yüksek satır kapsamı, her karar dalının ya da her lisans birleşiminin sınandığı anlamına gelmez. Her iki payda da uygulama kaynak satırlarıyla sınırlıdır. Dış paketler hariçtir.

<!-- page -->
### 13.2 Kabul ve yanlış izin riski

[Önceden sabitlenen plan](../06-testing/group-one-test-plan.md) zorunlu kabul vakalarının tamamını paydaya alır. Bir alt koşulu doğrulanamayan ölçüt tam başarı sayılmadı. AC-021 geçmiş canlı entegrasyon kanıtıyla karşılandı. AC-037, diğer 38 kriterin tamamı geçmediği için başarısız oldu.

![Şekil 9. Kabul durumu dağılımı](figures/acceptance.png)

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
### 13.3 Yerel performans

TST-006 ölçümü macOS ARM64 üzerinde tek istemciyle yapıldı. Dört girdi grubunda üç ısınma sonrası 30 seri tekrar alındı. Süreler küçükten büyüğe sıralanarak 15. ve 29. gözlemler p50 ve p95 olarak seçildi. Ölçüm sınırı, yerel ASGI isteğinden FastAPI yanıtının tamamlanmasına kadardır.

![Şekil 10. Yükleme ve analiz işleminin yerel gecikme yüzdelikleri](figures/latency.png)

| Girdi | Analiz p50 / p95 (ms) | Rapor p50 / p95 (ms) |
|---|---|---|
| Yalnız manifest | 5,079 / 8,328 | 2,356 / 5,158 |
| Küçük kilit v2 | 11,420 / 23,494 | 5,563 / 10,800 |
| Küçük kilit v3 | 11,095 / 24,555 | 5,623 / 14,985 |
| Proje 82 | 115,139 / 265,030 | 48,072 / 94,906 |

82 bağımlılıklı projede analiz p95 süresi medyanın yaklaşık 2,30 katıydı. Bu fark tek başına darboğazın hangi bileşende olduğunu göstermez. Ağ, tarayıcı ve canlı model gecikmeleri hariç tutuldu. Tek istemci ve kısa koşu, eşzamanlı hizmet yükünü temsil etmez. Gecikme kabul eşiği önceden kesinleştirilmediği için bu ölçümler betimseldir.

<!-- page -->
## 14. Keşifsel pilot ve tartışma

[RES-014 pilotu](../06-testing/academic-pilot.md) aynı yedi vakayı üç kolda üçer kez değerlendirmeyi amaçladı. A yalnız kuralları, B yalnız dil modelini, C kural ve kaynak destekli açıklamayı kullanır. 63 plan satırının 21’i deterministik, altısı sentetik kesinti ve altısı kaynak engelidir. Kalan 30 yerin dördü rezerve edildi. 26 yer bekliyor.

![Şekil 11. Rezervasyonlarda gözlenen retler ve sağlayıcı hataları](figures/pilot.png)

A kolunda yedi farklı vakanın teknik ve kurum etiketleri eşleşti. Üçer tekrar yalnızca yedi farklı vaka sağladı. v2 B kolundaki iki yanıtın teknik etiketi 1/2, kurum etiketi 2/2 eşleşti. İki adayda da iddia dizisi boştu. Yerel doğrulama ikisini reddetti. Etiket eşleşmesi, açıklamanın yayımlanabilmesi için yeterli olmadı.

v2 C denemesi 20.719,498 ms sonra zaman aşımına uğradı. v3’te akademik zaman aşımı 45 saniyeye çıkarıldı ve B koluna açık çekimserlik biçimi eklendi. v3 B denemesi 3.568,545 ms sonra HTTP hata yanıtı aldı. Kesin durum numarası saklanmadı. Modelin çalışıp çalışmadığı ve tüketim bilinmiyor. İki süre yerel geçen süredir.

**Pilot tamamlanamadı.** Protokol dilimleri birleştirilmedi. Yayımlanan pilot açıklaması ve karşılaştırılabilir çift sayısı sıfırdır. Bağımsız iki insan değerlendirmesi yapılmadı. Başarısız gönderimler kalite oranı olarak yorumlanamaz. Hibrit yaklaşımın üstünlüğü kanıtlanmadı.

<!-- page -->
## 15. Sonuç ve gelecek çalışmalar

Temel bulgu, bir bağımlılığın teknik olarak belirli koşullarla kullanılabilir görünmesiyle kurumun onu dağıtıma kabul etmesinin farklı kanıtlar gerektirmesidir. Örnekteki MIT bildirimi bu farkı somutlaştırır. Madde yükümlülüğün dayanağını açıklar. Bildirimin gerçekten teslim edildiğini doğrulamak için ayrıca ürün kanıtı gerekir.

Çalışma, bu ayrımı kaynaklı kararlara ve tarihî raporlara taşıdı. Sistem kesinti durumunda da deterministik raporu korudu. Kural doğruluğu sabit vakalar için gösterildi. Ürün düzeyindeki kabul ise eksik kaldı. Test tesliminin kabulü nihai sistem onayı anlamına gelmez.

### 15.1 Açık maddeler ve öncelikler

| Durum | Kriterler | Tamamlama ihtiyacı |
|---|---|---|
| Kısmi | AC-015, 027, 028, 036 | Ücret olgusu değişen eş örnek, kaynak talimatı, kalıcı günlükler ve karşılaştırılabilir AI süreleri |
| Engelli | AC-008, 024, 039 | Onaylı dosya ve bağlam sınırları, ortak temiz hedef ortam |
| Ölçülmedi | AC-025, 031 | Bağımsız şema denetimi ile iddia ve atıf değerlendirmesi |
| Karşılanmadı | AC-037 | Diğer tüm zorunlu kriterlerin birlikte karşılanması |

Öncelik, olumsuz ve belirsiz vakaların çeşitlendirilmesi ile yerel kurulumun onaylanmış temiz hedefte tekrarlanmasıdır. İleride ayrıca onaylanacak bir karşılaştırmada, bağımsız değerlendiriciler kaynak destekli etiketleri model yanıtlarını görmeden belirlemeli ve anlaşmazlıklar kaydedilmelidir. Yeterli sayıda eş gözlem oluşmadan yaklaşım sıralaması yapılmamalıdır. Mevcut pilot durdurulmuş halde kalır.

**Kullanım sınırı.** Bulgular incelenen sürümlere, dosyalara, kullanım bağlamına ve örnek kurum politikasına bağlıdır. Rapor hukuki görüş veya ürünün mevzuata uygunluk garantisi sunmaz.

<!-- page -->
## Kaynakça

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

### Ekler

Ek A — [Kabul tablosu](../06-testing/acceptance-status.csv) ve [test raporu](../06-testing/final-test-evaluation.md). Ek B — [Şekiller ve ölçüm dosyaları](README.md). Ek C — [Kurulum](../07-deployment/README.md) ve [kullanıcı kılavuzu](../08-user-guide/README.md). Ek D — [Kaynak envanteri](../01-domain-research/references.md) ve [AI literatür incelemesi](../02-benchmark/ai-license-analysis-literature.md).
