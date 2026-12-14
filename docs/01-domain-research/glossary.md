# Kavram Sözlüğü

| Alan | Değer |
|---|---|
| Doküman kimliği | RES-008 |
| Başlık | Kavram Sözlüğü |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-14 |
| Güncellenme tarihi | 2026-12-14 |

## Amaç ve kapsam

OSS lisans analizi ve AI araştırmalarında kullanılan ortak terimleri Türkçe ve İngilizce karşılıklarıyla tanımlamak.

## Girdiler ve yöntem

RES-001–RES-007 ile RES-010–RES-014 belgeleri. Kavramlar proje kullanımına göre özetlendi, tanım ile örnek kullanım ayrı sütunlarda tutuldu.

## Bulgular ve teknik açıklama

| Türkçe kavram | İngilizce karşılık | Kısa tanım | Projedeki kullanım | Dayanak |
|---|---|---|---|---|
| Açık kaynak yazılım | Open-source software (OSS) | Kaynağa erişimi ve kullanım, değişiklik, yeniden dağıtım haklarını belirli lisans koşullarıyla sağlayan yazılım. | Kaynak görünürlüğü ile izinleri ayırır. | [open-source-fundamentals](open-source-fundamentals.md) |
| Özgür yazılım | Free software | Kullanıcının çalıştırma, inceleme, değiştirme ve paylaşma özgürlüklerini merkeze alan sınıflandırma. | Ücretsiz kullanım ile kullanıcı özgürlüklerini ayırır. | [open-source-fundamentals](open-source-fundamentals.md) |
| Kaynağı görülebilir yazılım | Source-available software | Kaynağı görülebilen, şartları açık kaynak ölçütlerini karşılamak zorunda olmayan yazılım. | Yalnızca herkese açık depo üzerinden açık kaynak sonucu çıkarmayı önler. | [open-source-fundamentals](open-source-fundamentals.md) |
| Telif hakkı | Copyright | Eserin çoğaltılması veya dağıtılması gibi işlemler üzerindeki hakların hukuki temeli. | Sahiplik bildiriminin ve lisans izninin farklı alanlarda tutulmasını gerekçelendirir. | [open-source-fundamentals](open-source-fundamentals.md) |
| Yazılım lisansı | Software license | Yazılımla hangi işlemlerin hangi koşullarla yapılabileceğini belirten izin metni. | İzin, yükümlülük ve kısıtların kaynağıdır. | [open-source-fundamentals](open-source-fundamentals.md) |
| GNU projesi | GNU Project | Unix benzeri özgür işletim sistemi geliştirme girişimi. | Proje adı ile lisans kimliğini ayırmaya örnektir. | [gnu-fsf-linux](gnu-fsf-linux.md) |
| Özgür Yazılım Vakfı | Free Software Foundation (FSF) | Kullanıcı özgürlüklerini savunan ve GNU’yu destekleyen kuruluş. | Özgür yazılım tanımı ve GNU lisans ailesi için kaynak bağlamı verir. | [gnu-fsf-linux](gnu-fsf-linux.md) |
| Linux çekirdeği | Linux kernel | İşletim sistemindeki çekirdek bileşeni. | Çekirdek lisansının dağıtımdaki her pakete otomatik uygulanmamasını gösterir. | [gnu-fsf-linux](gnu-fsf-linux.md) |
| İzin verici lisans | Permissive license | Telif ve lisans bildirimlerini koruma gibi koşullarla, türev için geniş dağıtım olanakları veren analitik aile. | MIT ve Apache-2.0 koşullarının farklı olduğunu görünür kılar. | [license-taxonomy](license-taxonomy.md) |
| Copyleft | Copyleft | Belirli eylemlerde ve eser kapsamında alıcı özgürlüklerini koruyan lisans koşulları. | Dağıtım, değişiklik ve ağ etkileşimi için tetikleyici incelemesini yönlendirir. | [gnu-fsf-linux](gnu-fsf-linux.md) |
| Zayıf copyleft | Weak copyleft | Örneğin kütüphane, kapsanan dosya veya tanımlı Program için sınırlı kapsamlı copyleft ailesi. | LGPL, MPL ve EPL koşullarını bileşen sınırlarıyla ele alır. | [license-taxonomy](license-taxonomy.md) |
| Güçlü copyleft | Strong copyleft | Uygulanabilir dağıtımda kapsanan çalışma düzeyine uzanan analitik aile. | GPL birleşik çalışma örneğini değerlendirir. | [license-taxonomy](license-taxonomy.md) |
| Ağ copyleft’i | Network copyleft | Belirli ağ etkileşimlerine de bağlı şartlar içerebilen copyleft ailesi. | Değiştirilmiş AGPLv3 sürümü için §13 senaryosunu ayırır. | [license-taxonomy](license-taxonomy.md) |
| Lisans istisnası | License exception | Ana lisans koşullarına bağlı, belirli kullanımı değiştiren ek metin. | WITH ifadesini ve uygun kapsamı korur. | [gnu-fsf-linux](gnu-fsf-linux.md) |
| Sürüm seçeneği | Only / or-later | Yalnız belirtilen sürüm veya sonraki yayımlanmış sürümü de seçebilme ayrımı. | Ham ifade ve seçilen dağıtım yolunu ayrı saklar. | [license-compatibility](license-compatibility.md) |
| Lisans uyumluluğu | License compatibility | Belirli kaynak, hedef ve kullanım koşullarının birlikte karşılanabilmesi. | Yönlü karar matrisi için temel kavramdır. | [license-compatibility](license-compatibility.md) |
| Birleşik çalışma ve bağımsız dağıtım | Combined work and aggregate | Tek kapsanan eser ile yan yana dağıtılan bağımsız eserler arasındaki kapsam farkı. | Graf kenarının tek başına hukuki birleşim kanıtı sayılmasını önler. | [license-compatibility](license-compatibility.md) |
| Lisans yükümlülüğü | License obligation | Lisansın belirli eylem gerçekleşince gerektirdiği işlem. | Atıf, lisans metni veya kaynak sağlama görevleri ayrı raporlanır. | [license-comparison-matrix](license-comparison-matrix.md) |
| Tetikleyici koşul | Trigger condition | Bir yükümlülüğün uygulanmasını belirleyen olgu ve senaryo. | Dağıtım biçimi, değişiklik ve ağ etkileşimini ayrı girdiler yapar. | [compatibility-rules-concept](compatibility-rules-concept.md) |
| Lisans kanıtı | License evidence | Sürüm ve kapsamla ilişkili ham bildirim, metin veya dosya kaydı. | Tespit ve kararın sonradan denetlenmesini sağlar. | [license-normalization-concept](license-normalization-concept.md) |
| SPDX | Software Package Data Exchange | Bileşen ve ilgili bilgilerin yapılandırılmış olarak paylaşılmasına yönelik standart ailesi. | Lisans ifadesi ve SBOM karşılaştırmasına ortak dil sağlar. | [spdx-and-osi](spdx-and-osi.md) |
| SPDX lisans listesi | SPDX License List | Sürüm bilgisiyle yayımlanan lisans ve istisna kimlikleri, adları ve metinleri. | Kanonik kimliği, liste sürümünü ve eski kaydı doğrular. | [spdx-and-osi](spdx-and-osi.md) |
| Lisans ifadesi | License expression | Lisans kimliklerini, seçimleri ve ek koşulları operatörlerle temsil eden ifade. | AND, OR, WITH ve sürüm seçeneklerini koruyarak çözümler. | [spdx-expression-analysis](spdx-expression-analysis.md) |
| Özel lisans referansı | LicenseRef | Listede tanımlı kimlik yerine belirli belge kapsamında özel metne verilen referans. | Metin çözümlenmediyse incelemeye yönlendirir. | [license-normalization-concept](license-normalization-concept.md) |
| Normalizasyon | Normalization | Ham veriyi anlam ve izi korunarak standart biçime dönüştürme. | Sözlük, gramer ve metin eşleşmesini ayrı kaydeder. | [license-normalization-concept](license-normalization-concept.md) |
| Ayrıştırma ve sözdizimi ağacı | Parsing and abstract syntax tree (AST) | Token dizisini gramer kurallarıyla hiyerarşik yapıya dönüştürme. | Operatör önceliği ve OR dallarını doğru taşır. | [spdx-expression-analysis](spdx-expression-analysis.md) |
| OSI ve açık kaynak tanımı | Open Source Initiative (OSI) and Open Source Definition (OSD) | Kuruluş ve lisans incelemesinde kullandığı açık kaynak ölçütleri. | SPDX’te listelenme, OSI onayı ve kurum kararını ayırır. | [spdx-and-osi](spdx-and-osi.md) |
| OSS yönetişimi | Open-source software governance | Kullanım, dağıtım ve katkı için kurumun politika, rol ve kayıtları. | Bağımlılık talebinden denetim izine uzanan akışa temel olur. | [openchain-and-governance](openchain-and-governance.md) |
| OpenChain ve ISO/IEC 5230 | OpenChain license compliance | Açık kaynak lisans uyumluluk programı için kurumsal ölçütler. | Envanter, değerlendirme ve teslim kanıtlarını eşler. | [openchain-requirements-mapping](openchain-requirements-mapping.md) |
| Güvenlik güvencesi | Security assurance, ISO/IEC 18974 | Açık kaynak güvenlik güvence programı için ayrı kurumsal ölçütler. | Lisans analizi ile güvenlik sürecinin kapsamını ayırır. | [openchain-and-governance](openchain-and-governance.md) |
| Kurum politikası | Organizational policy | Kurumun kullanım veya dağıtım yolunu kabul etme kuralları. | ALLOW, DENY ve REVIEW kararını teknik uyumdan ayrı kaydeder. | [governance-workflow-concept](governance-workflow-concept.md) |
| Denetim izi | Audit trail | Sürümlü kanıt, karar, rol ve zamanla ilişkilendirilmiş kayıt zinciri. | Bir analiz ve kararın sonradan izlenmesini sağlar. | [governance-workflow-concept](governance-workflow-concept.md) |
| Yazılım bileşimi analizi | Software composition analysis (SCA) | Yazılımdaki bileşenleri ve bunlara ilişkin nitelikleri belirleme çalışması. | Manifest, kilit ve paket kanıtından lisans incelemesi üretir. | [sca-and-sbom](sca-and-sbom.md) |
| Yazılım bileşen envanteri | Software bill of materials (SBOM) | Yazılımın bileşenlerini ve bilinen ilişkilerini belirli kapsam ve sürümle kaydeden belge. | SPDX ve CycloneDX alanlarının karşılaştırılmasını sağlar. | [sbom-format-comparison](sbom-format-comparison.md) |
| Manifest ve kilit dosyası | Manifest and lockfile | İstenen bağımlılık ve kısıt bildirimi ile çözülen kurulum verisinin ayrı girdileri. | İstenen aralığı doğrulanmış sürümle karıştırmayı önler. | [sca-and-sbom](sca-and-sbom.md) |
| Doğrudan ve dolaylı bağımlılık | Direct and transitive dependency | Proje kökünün istediği paket ile başka bir bağımlılık üzerinden gelen paket. | Bağımlılık grafının kapsam ve bağlantılarını belirler. | [dependency-analysis-concept](dependency-analysis-concept.md) |
| Sürüm çözümleme | Dependency resolution | Kısıt, kaynak ve ortam bilgisiyle uygulanabilir paket sürümünü seçme. | Kesin sürüm yoksa tahmin yerine eksik veri bildirir. | [dependency-analysis-concept](dependency-analysis-concept.md) |
| Paket kayıt servisi | Package registry | Paketlerin ve sürüm bilgilerinin yayımlandığı kaynak. | Meta veriyi dağıtılan dosyadan alınan lisans kanıtıyla ayrı saklar. | [sca-and-sbom](sca-and-sbom.md) |
| Yapay zekâ ve makine öğrenmesi | Artificial intelligence and machine learning (AI/ML) | AI, görevleri işleyen yöntemler alanı. ML, örneklerden örüntü öğrenen yaklaşım. | Aday tespit ve açıklama kullanım alanlarını sınıflandırır. | [ai-and-nlp-fundamentals](ai-and-nlp-fundamentals.md) |
| Derin öğrenme | Deep learning | Çok katmanlı sinir ağlarına dayanan makine öğrenmesi yaklaşımı. | Model ve temsil adaylarının mantığını açıklar. | [ai-and-nlp-fundamentals](ai-and-nlp-fundamentals.md) |
| Doğal dil işleme | Natural language processing (NLP) | İnsan dilini işleyen kural tabanlı veya öğrenilmiş yöntemler. | Metin sınıflandırması ve bilgi çıkarımı adaylarını kapsar. | [ai-and-nlp-fundamentals](ai-and-nlp-fundamentals.md) |
| Sınıflandırma ve bilgi çıkarımı | Classification and information extraction | Metne etiket atama ile metinden konumlu alan veya ilişki çıkarma görevleri. | Lisans adayı ile pasajdaki yükümlülük adayını ayrı tutar. | [ai-and-nlp-fundamentals](ai-and-nlp-fundamentals.md) |
| Büyük dil modeli | Large language model (LLM) | Öğrenilmiş dil örüntülerinden girdi bağlamına göre çıktı üreten büyük model. | Kaynak dayanaklı açıklama taslağı verebilir. | [llm-and-transformer](llm-and-transformer.md) |
| Transformer ve dikkat | Transformer and attention | Konum temsilleri ile tokenlar arasındaki ağırlıklı bilgi akışını işleyen mimari ve mekanizma. | Modelin metin işlemesini ve bağlam sınırlarını açıklamak için kullanılır. | [llm-and-transformer](llm-and-transformer.md) |
| Tokenization ve bağlam penceresi | Tokenization and context window | Metni işlem birimlerine ayırma ve modele bir istekte sığan dizi bütçesi. | Madde ve istisnanın kesilmeden birlikte sunulmasına yardımcı olur. | [llm-and-transformer](llm-and-transformer.md) |
| İnce ayar ve çıkarım | Fine-tuning and inference | Modeli görev verisiyle uyarlama ile mevcut parametrelerle yeni çıktı alma farklı işlemlerdir. | Model kullanımı ve eğitim kapsamı ayrılır. | [llm-and-transformer](llm-and-transformer.md) |
| İstem ve sıcaklık | Prompt and temperature | Model girdisindeki talimat/bağlam ve desteklendiğinde örnekleme dağılımını etkileyen ayar. | Deney yapılandırmasını ve tekrar koşullarını kaydeder. | [llm-and-transformer](llm-and-transformer.md) |
| Erişim destekli üretim | Retrieval-augmented generation (RAG) | İlgili belge parçalarını getirip üretim girdisine bağlama. | Kaynaklı lisans açıklaması için hibrit adaydır. | [rag-and-embeddings](rag-and-embeddings.md) |
| Belge bölümleme ve üst veri | Chunking and metadata | Belgeyi erişim birimlerine bölme ve bu birimleri sürüm, madde ve kökenle etiketleme. | İstisna ve çapraz referansları koruyarak bağlam seçer. | [rag-architecture-concept](rag-architecture-concept.md) |
| Gömme ve kosinüs benzerliği | Embedding and cosine similarity | Metnin vektör temsili ve sıfır olmayan iki vektörün yön yakınlığı. | Pasaj adayını sıralar. Hukuki eşdeğerlik iddiası üretmez. | [rag-and-embeddings](rag-and-embeddings.md) |
| BM25 ve ilk k erişim | BM25 and top-k retrieval | Sözcüksel ilgi skoru ve sıralanan adaylar arasından en çok k seçme. | Kesin terim araması ile bağlam bütçesi arasındaki ilişkiyi kurar. | [rag-and-embeddings](rag-and-embeddings.md) |
| Yapılandırılmış çıktı | Structured output | Yanıtın önceden tanımlı alan ve biçimlere uyması. | Şema kontrolünü, kaynak ve karar doğrulamasından ayrı tutar. | [ai-model-and-tool-comparison](ai-model-and-tool-comparison.md) |
| Uydurma | Hallucination / confabulation | Desteksiz veya gerçeğe aykırı, inandırıcı model çıktısı. | Yanlış madde ve uydurma atıf için inceleme ve ölçüm gerektirir. | [ai-reliability-and-evaluation](ai-reliability-and-evaluation.md) |
| İstem enjeksiyonu | Prompt injection | Girdi veya erişilen içerikteki talimat benzeri verinin amaçlanan model davranışını saptırması. | Belge verisinin karar yetkisi taşımamasını ve doğrulama sınırlarını gerekçelendirir. | [ai-reliability-and-evaluation](ai-reliability-and-evaluation.md) |
| Kanıta dayanma ve atıf doğruluğu | Groundedness and citation accuracy | İddianın kanıtla desteklenmesi ile verilen atfın doğru belge, sürüm ve maddeye bağlanması. | AI açıklamasının içerik ve kaynak puanlarını ayrı ölçer. | [ai-reliability-and-evaluation](ai-reliability-and-evaluation.md) |
| Referans etiket ve çekimserlik | Gold label and abstention | Bağımsız doğrulanmış beklenen karar ve yeterli kanıt yoksa kesin öneriden kaçınma. | Yanlış ALLOW ile gerekçeli REVIEW’ı farklı değerlendirir. | [ai-evaluation-plan](ai-evaluation-plan.md) |

## Çıktılar ve ilgili gereksinimler ve kararlar

56 terim kaydı, [birleştirilmiş kaynakça](references.md) ile Aday-07 ve Aday-11’in terminoloji ve dayanak izini destekler.

## Doğrulama kriterleri

Her terimde iki dil, tanım, kullanım alanı ve ilgili belge bağlantısı bulunur. Terim kapsamı lisans veya politika kararı ile karıştırılmaz.

## Sınırlılıklar

Tanımlar proje bağlamında özetlenmiştir. Bağlayıcı lisans metni ve resmî standart dayanağı için kaynak belgeler incelenmelidir.

## Kaynakça

[RES-008 kaynak dizini](references.md) ve her terimde bağlantılı önceki araştırma.

## Değişiklik geçmişi

| Sürüm | Tarih | Açıklama | Görev |
|---|---|---|---|
| 0.1 | 2026-12-14 | İlk araştırma çıktısı incelemeye sunuldu. | RES-008 |
