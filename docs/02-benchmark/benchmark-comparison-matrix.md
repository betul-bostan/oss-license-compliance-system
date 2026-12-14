# Benchmark karşılaştırma matrisi

| Alan | Değer |
|---|---|
| Doküman kimliği | BEN-MTX-006 |
| Başlık | Benchmark karşılaştırma matrisi |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-14 |
| Güncellenme tarihi | 2026-12-14 |

## Amaç

Dört üretim aracı ve yedi akademik çalışmanın hangi işlevlere kanıt sağladığını denetlenebilir biçimde karşılaştırmak.

## Kapsam

BEN-001–BEN-005’teki kanıt ve sürüm sınırları kullanıldı. Proje hedefleri, [değerlendirme raporunda](benchmark-analysis-report.md) ele alındı.

## Girdiler

BEN-001 ORT 101.0.0, BEN-002 FOSSology 4.7.3, BEN-003 ScanCode v33.0.0, BEN-004 Action v5.0.1 ve GitHub hizmet dokümanları, BEN-005’teki yedi yayın.

## Yöntem

[Ortak beş ölçüt](README.md#ortak-ölçütler) korundu. Üç boyut eklendi.

- **AI ve karar rolü:** Modelin tespit, sınıflandırma, açıklama veya karar adımındaki görevi.
- **Kaynak doğrulama:** Gösterilen dayanağın sürüm, dosya, satır veya madde seviyesinde geri izlenebilmesi ve varsa bağımsız doğrulama.
- **Kullanıcı deneyimi:** Kullanıcının kanıta, inceleme durumuna ve gerekçeye ulaşabildiği iş akışı ve varsa bunun değerlendirmesi.

**D** desteklenen ve kaynakla belgelenen kapsamı, **K** yalnızca bir bölümü desteklenen veya koşula bağlı kapsamı, **B** incelenen kaynaklarla doğrulanamayan özelliği, **U** ise ilgili sistem ya da araştırma görevinin amacına uygulanamayan ölçütü gösterir. Bir hücredeki durum yanındaki tutanakla birlikte okunur. Destek statüsü çalışma zamanı veya performans ölçümü olarak kullanılmaz.

## Bulgular veya teknik açıklama

### Üretim araçları

| Ölçüt | ORT · BEN-001 | FOSSology · BEN-002 | ScanCode Toolkit · BEN-003 | GitHub Dependency Review · BEN-004 |
|---|---|---|---|---|
| Girdi ve çözümleme | D · Paket yöneticileriyle proje ve geçişli ağaç çözümlemesi (SRC-115). | K · Kaynak yükleme ve paket metaverisi. Öncelikli ekosistemlerde geçişli çözümleme doğrulanmadı (SRC-124, SRC-131). | K · Manifest ve kilit dosyası ayrıştırma. Eksiksiz yeniden çözümleme doğrulanmadı (SRC-136). | D · Graf, kilit dosyası ve gönderilen bağımlılık kayıtları ile PR farkı. Geçişli kapsam ekosisteme bağlı (SRC-148, SRC-150, SRC-151). |
| Lisans kanıtı | D · Paket bildirimi ile kaynak taraması ayrı kanıt (SRC-115, SRC-117). | D · Nomos, Monk ve Ojo dosya bulguları (SRC-127–129). | D · İndeks ve dosya/satır eşleşme kaydı (SRC-135–137). | K · Paket lisans metaverisi ve manifest kökeni. Lisans maddesi ve dosya kanıtı doğrulanmadı (SRC-145, SRC-150). |
| İnceleme ve politika | D · Kotlin DSL ile özelleştirilebilir politika ve ihlal kaydı. İnsan karar arayüzü doğrulanmadı (SRC-119). | D · Manuel sonuçlandırma ve yapılandırılabilir lisans çifti/türü kontrolü (SRC-130, SRC-141, SRC-142). | K · Dosya seviyesinde politika işaretleme ve inceleme listesi. Kalıcı insan kararı akışı doğrulanmadı (SRC-139). | D · PR kontrolü, izin listesi ve paket istisnası. Lisans kontrolü GHES’te desteklenmez (SRC-145, SRC-149). |
| Çıktı ve SBOM | D · SPDX ve CycloneDX, ayrıca bildirim/rapor (SRC-112, SRC-120). | D · SPDX raporu ve telif bildirimleri. SPDX 3.0 desteği 4.5.0’da kaydedilmiş (SRC-123, SRC-143). | D · JSON, HTML, SPDX ve CycloneDX seçenekleri (SRC-138, SRC-139). | D · PR özeti ve fark çıktısı. Grafın SPDX SBOM’u ayrı dışa aktarılır (SRC-146, SRC-152, SRC-153). |
| Çalıştırma ve ölçüm | D · 101.0.0, Apache-2.0, Java 25, CLI/kütüphane/CI (SRC-112–114). | D · 4.7.3, GPL 2/LGPL 2.1 bileşen kapsamı, PHP/Apache/PostgreSQL (SRC-122–124, SRC-140). | D · v33.0.0, Apache-2.0 ve CC-BY-4.0 referans veri, Python CLI (SRC-132–134). | D · Action v5.0.1 MIT, Node.js 24 ve GitHub hizmet erişimi (SRC-144–149). |
| AI ve karar rolü | B · Model tabanlı açıklama BEN-001 kaynaklarıyla doğrulanmadı. | B · Model tabanlı açıklama BEN-002 kaynaklarıyla doğrulanmadı. | B · Model tabanlı açıklama BEN-003 kaynaklarıyla doğrulanmadı. | B · Bu Action’da model tabanlı lisans gerekçesi BEN-004 kaynaklarıyla doğrulanmadı. |
| Kaynak doğrulama | K · Kaynak konumu ve tarayıcı sonucu izlenebilir. Madde atfı doğrulanmadı (SRC-116, SRC-117). | K · İşaretli dosya bölgesi, referans metin farkı ve insan kararı. Birincil lisans maddesi doğrulaması gösterilmedi (SRC-127, SRC-128, SRC-141). | K · Satır ve eşleşme detayı denetlenebilir. Bağlamsal madde doğrulaması gösterilmedi (SRC-135, SRC-139). | K · Manifest ve lisans metaverisi kökeni. Madde düzeyinde kaynak teyidi doğrulanmadı (SRC-145, SRC-150). |
| Kullanıcı deneyimi | D · Web App/HTML raporu ve CI entegrasyonu (SRC-113, SRC-120). | D · Dosya, kanıt ve karar durumunun web görünümü (SRC-130, SRC-141). | K · CLI ve HTML raporu. Ayrı Workbench ürün kapsamı dışında (SRC-134, SRC-139). | D · PR fark görünümü ve iş özeti (SRC-145, SRC-148). |

### Akademik çalışmalar — doğrudan uyumluluk

| Ölçüt | LiDetector · SRC-159–160 | LARK · SRC-161–162 | LiAgent · SRC-163 |
|---|---|---|---|
| Girdi ve çözümleme | K · Proje ve bağlı lisans metinleri, karşılaştırma için çıktı. Yeni paket sürümü çözümleme doğrulanmadı. | K · Python paket ve proje verisi ile lisans grafı. Ekosistem geneli doğrulanmadı. | K · OSS, model ve veri seti arasında yönlü bağımlılık grafı. Paket yöneticisi çözümlemesi gösterilmedi. |
| Lisans kanıtı | D · Terim etiketleri ve yapılandırılmış hak/yükümlülük çıkarımı. | D · Lisans metni, graf ilişkisi ve alıntılı açıklama. | D · Terim, tutum ve destekleyici cümle çıkarımı. |
| İnceleme ve politika | K · Teknik uyumsuzluk kontrolü. Kurum politikası ve manuel karar iş akışı gösterilmedi. | K · Teknik uyumluluk gerekçesi ve uzman değerlendirmesi. Kurum politikası gösterilmedi. | K · Kurallı kenar kontrolü ve tutum çelişkisi giderme. Kurum kararı gösterilmedi. |
| Çıktı ve SBOM | K · Uyumsuzluk tespiti. SBOM doğrulanmadı. | K · Karar ve atıflı açıklama. SBOM doğrulanmadı. | K · Çıkarılan hüküm ve uyuşmazlık bulguları. SBOM doğrulanmadı. |
| Çalıştırma ve ölçüm | D · Lisans anlama ve uyumsuzluk tespiti ayrı deneyler. | D · Python ağırlıklı değerlendirme ve uzman açıklama puanı. Yeniden üretim yapılmadı. | D · Yazarların ön baskısında model ve lisans türü bazında terim F1 değerleri. |
| AI ve karar rolü | D · Öğrenmeye dayalı etiketleme ve PCFG kullanılır. | D · GPT-4o, bilgi grafı ve RAG. | D · LLM çıkarım ajanı ve tutarlılık onarımı. |
| Kaynak doğrulama | K · Elle doğrulanan test alt kümesi. Çıktı madde bağlantısı doğrulanmadı. | K · Atıf ve uzman puanı belgelenir. Atıfların bağımsız doğruluğu gösterilmedi. | K · Destekleyici cümle ve tutarlılık kontrolü. Bağımsız atıf doğruluğu doğrulanmadı. |
| Kullanıcı deneyimi | B · Son kullanıcı inceleme deneyimi doğrulanmadı. | D · Yazar prototipi ve uzman açıklama değerlendirmesi. | B · Son kullanıcı arayüzü değerlendirmesi doğrulanmadı. |

### Akademik çalışmalar — ilişkili görevler ve derleme

| Ölçüt | LicenseGPT · SRC-154 | LiCoEval · SRC-155 | LiSum · SRC-158 | JSS derlemesi · SRC-156–157 |
|---|---|---|---|---|
| Girdi ve çözümleme | U · Veri seti lisans metinleri yorumlanır. | U · Python işlev tamamlama örnekleri kullanılır. | U · Lisans metinleri üzerinden hüküm sınıflandırılır. | U · Analiz birimi bilimsel yayın. |
| Lisans kanıtı | D · Uzman etiketli lisans metni ve gerekçe. | D · Referans işlevin dosya başlığında lisans bilgisi. | D · Referans lisans metni ve hüküm tutumları. | U · Yöntem ve veri seti envanteri. |
| İnceleme ve politika | K · Uzman A/B değerlendirmesi. OSS kurum politikası kapsamda değil. | U · Üretilen kodun atıf yeteneği değerlendirilir. | U · Özet ve terim sınıfı üretilir. | U · Uygulama iş akışı yok. |
| Çıktı ve SBOM | K · Veri seti lisansı yorumu; SBOM kapsamda değil. | K · Atıf ve değerlendirme çıktıları; SBOM kapsamda değil. | K · Lisans özeti ve hüküm tahmini; SBOM kapsamda değil. | U · Çıktı literatür sentezi. |
| Çalıştırma ve ölçüm | D · arXiv v2, PA ve A/B süresi. | D · arXiv v3, benzerlik oranı, lisans doğruluğu ve LiCo. | D · arXiv v2, özet ölçütleri, mikro/makro-F1. | D · JSS 231, 50 yayın; model metriği uygulanamaz. |
| AI ve karar rolü | D · LoRA ile ince ayarlı LawGPT. | D · 14 LLM’nin kod ve atıf davranışı test edilir. | D · BART ile çok görevli öğrenme. | U · Derlemenin kendi tahmin modeli yok. |
| Kaynak doğrulama | K · Uzman etiketiyle uyum ölçülür. Madde atfı doğruluğu ayrı ölçülmedi. | D · Model bildirimi veri setindeki referans lisansla karşılaştırılır. | K · Referans özet ve sınıf karşılaştırması var. Madde doğrulaması ayrı ölçülmedi. | U · Yöntem kapsamı yayın seviyesinde. |
| Kullanıcı deneyimi | D · Uzman görüşmesi ve A/B incelemesi. | U · Model yeteneği benchmark’ı. | B · Kullanıcı anketi var. Arayüz kullanılabilirliği doğrulanmadı. | U · Ürün arayüzünün değerlendirmesi değil. |

Matrisin çalıştırma satırları, yayımlanmış ön koşulları ve deney protokolü türünü gösterir. Bu görevde araç ya da model ölçümü yapılmadı.

## Çıktılar

Dört araç ve yedi çalışma için sekiz ölçüt. Yorum ve proje farklılaşma hipotezleri [BEN-006 raporundadır](benchmark-analysis-report.md).

## İlgili gereksinimler ve kararlar

Aday-01, Aday-04, Aday-08, Aday-09 ve Aday-11 ile izlenebilirlik [değerlendirme raporunda](benchmark-analysis-report.md) gösterilir.

## Doğrulama kriterleri

Her sütun belirli bir BEN kaydına ya da yayına bağlanmalı. Sekiz ölçüt üç tabloda aynı sırayla yer almalı. Her hücre D, K, B veya U durumuyla ve gerekçesiyle okunabilmeli.

## Sınırlılıklar

Doküman kanıtı, ürünün çalışma zamanı performansını kanıtlamaz. Akademik sonuçlar farklı veri ve görevlerde üretildi. Türkçe arayüz desteği ürünler arasında sistematik olarak kontrol edilmedi.

## Kaynakça

| Kimlik | Kaynak | Sürüm veya kapsam | Erişim |
|---|---|---|---|
| BEN-001 | [ORT kaynakları](oss-review-toolkit-analysis.md#kaynakça) | SRC-112–121 | 2026-12-14 |
| BEN-002 | [FOSSology kaynakları](fossology-analysis.md#kaynakça) | SRC-122–131 ve SRC-140–143 | 2026-12-14 |
| BEN-003 | [ScanCode kaynakları](scancode-toolkit-analysis.md#kaynakça) | SRC-132–139 | 2026-12-14 |
| BEN-004 | [GitHub kaynakları](github-dependency-review-analysis.md#kaynakça) | SRC-144–153 | 2026-12-14 |
| BEN-005 | [Akademik kaynaklar](ai-license-analysis-literature.md#kaynakça) | SRC-154–163 | 2026-12-14 |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Yazar / görev |
|---|---|---|---|
| 0.1 | 2026-12-14 | İlk belge incelemeye hazırlandı. | BEN-006 |
