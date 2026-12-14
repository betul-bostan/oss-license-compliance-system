# Yapılabilirlik çalışması

| Alan | Değer |
|---|---|
| Doküman kimliği | SCP-002 |
| Başlık | Yapılabilirlik çalışması |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-14 |
| Güncellenme tarihi | 2026-12-14 |

## Amaç

Akademik teslim ve CR-001 altında düşük karmaşıklıklı bir MVP’nin teknik, ekonomik, operasyonel, zamansal ve hukuki yapılabilirliğini değerlendirmek.

## Kapsam

Tek ekosistemli statik analiz, lisans kanıtı ve raporlama çekirdeği ile ayrı bir AI açıklama bileşeni incelendi. Geliştirme, ücretli API sınaması, model veya framework seçimi bu değerlendirmeye dahil edilmedi.

## Girdiler

ENV-001 ortam kaydı, SCP-001 problem tanımı, RES-007 SCA, RES-012–RES-014 AI ve RAG araştırması, BEN-006, CR-001 ve proje tanımlama belgesi.

## Yöntem

Belgelenmiş ortam, okuma amaçlı sürüm kontrolleri ve mevcut araştırma kanıtları birlikte kullanıldı. Beş boyut için yapılabilirlik gerekçesi, bağımlılık ve sonraki doğrulama kaydedildi. Fiyat örneği RES-013’teki tarihli senaryodan alındı.

## Bulgular veya teknik açıklama

### Boyut değerlendirmesi

| Boyut | Ön değerlendirme | Dayanak, koşul ve açık doğrulama |
|---|---|---|
| Teknik | Tek ekosistemli çekirdek belge düzeyinde uygulanabilir | Statik JSON işleme, sürümü belli pakete bağlı kanıt toplama, SPDX normalizasyonu ve raporlama bağımsız iş adımlarıdır. Modüler akış, metadata veya AI servisi çalışmadığında yerel dosya bulgularını saklayabilir. Lockfile varyantları ve kaynağa göre bağımlılık kapsamı örnek dosyalarla doğrulanmalıdır. |
| Ekonomik | Düşük başlangıç maliyeti olası, bütçe onayı açık | Statik çekirdek için LLM token gideri gerekmez. Bulut açıklama gideri kullanım hacmi, bağlam uzunluğu ve tekrar çağrılara bağlıdır. Yerel seçenek, cihaz belleği ve işletim gideri gerektirir. Aşağıdaki senaryo gerçek harcama değildir. |
| Operasyonel | Küçük ve denetlenebilir akış önerilir | Geliştirici dosyayı yükler, kapsam ve eksikleri görür, gerekirse insan incelemesine taşır. Arıza/çevrimdışı durumda çekirdek rapor gösterilir ve eksik kanıt açıkça etiketlenir. Veri saklama, kimlerin erişebileceği ve politika bakım sorumlusu belirlenmelidir. |
| Zamansal | Kapsam sınırına bağlı olarak uygulanabilir | Kesin teslim günü ve ayrılabilir çalışma saati bu belgede doğrulanmadı. Zaman kısıtı, tek ekosistem ve sınırlı örnek setiyle ele alınır. Tasarım sonrası sıralama statik envanter → lisans kanıtı ve rapor → kaynak destekli açıklama → doğrulama ve sunum provasıdır. Belge, test ve teknoloji öğrenimi için ayrı zaman ayrılmalıdır. |
| Hukuki | Karar destek sınırında koşullu | Lisans metninin resmî sürümü, alıntının kökeni, model/veri kullanım koşulu ve redistribüsyon yetkisi belgelenmelidir. Teknik sonuç ve kurum politikası ayrı kaydedilir. Kuruma özel yükümlülük yorumu ve gerektiğinde hukuk danışmanlığı insan incelemesine bırakılır. |

### Ortam ve donanım

14 Aralık 2026 tarihli salt okunur kontrolde arm64 geliştirme ortamında Git 2.54.0, Node.js v26.4.0, npm 11.17.0 ve Python 3.9.6 görüldü. Diskte yaklaşık 37 GiB boş alan görüldü. Bellek miktarı çalışma ortamından doğrulanamadı. Araçların varlığı uygulama teknolojisi seçimini veya dağıtım uyumunu kanıtlamaz.

Statik çekirdek için GPU gerektiren bir iş adımı önerilmez. Yerel model adayı için ağırlık dosyası, çalışma belleği, bağlam önbelleği, CPU/GPU uyumu ve gecikme ayrı değerlendirilmelidir. RES-013’teki örnek `qwen3:4b` etiketi yaklaşık 2,5 GB model paketi olarak kaydedilmiştir. Bu değer çalışma belleği ölçümü değildir. Bulut API seçeneği yerel çıkarım yükünü azaltır ve internet, hizmet hesabı, kimlik bilgisi ile veri aktarımı gerektirir.

### Maliyet, veri ve arıza senaryosu

RES-013, 14 Aralık 2026 tarihli fiyat gözlemleriyle 1 milyon önbelleksiz girdi ve 250 bin ücretlendirilen çıktı tokenı için örnek hesap yaptı. Maliyet, girdi tarifesi × 1 + çıktı tarifesi × 0,25 olarak hesaplandı. Birim USD’dir.

| RES-013 adayı | Girdi / çıktı tarifesi, USD / 1M token | Temsili toplam |
|---|---:|---:|
| OpenAI `gpt-6-luna` | 0,10 / 0,50 | 0,225 USD |
| OpenAI `gpt-6.2-sol` | 2,00 / 10,00 | 4,50 USD |
| Gemini `gemini-3.5-flash-lite` | 0,30 / 2,50 | 0,925 USD |
| Ollama, yerel `qwen3:4b` | Sağlayıcı token tarifesi uygulanmaz | Donanım, depolama, elektrik ve bakım tahmini açık |

Hesap, embedding, yeniden deneme, dizin güncelleme, önbellek, araç ve vergi giderlerini içermez. RAG bağlamına giren kaynak parçaları girdi tokenlarını artırabilir. Küçük kaynak kümesinde lisans kimliği, sürüm ve maddeye göre erişim düşük karmaşıklıklı adaydır. Vektör erişimi veya ayrı veri deposu ancak sonraki değerlendirmede gerekçelendirilirse eklenebilir. API bütçesi ChatGPT/Codex aboneliğinden ayrı değerlendirilir. Tarife, erişim ve veri işleme koşulları sağlayıcı seçimi öncesinde yeniden doğrulanmalıdır.

Yüklenen manifest ve kilit dosyası özel paket adları, iç adresler veya kimlik bilgisi içerebilir. Önerilen akış ham dosyayı dış AI hizmetine göndermeden önce veri sınıflandırması yapar. Dış aktarım onaya tabi olursa AI girdisi yalnız gerekli ve izinli kaynak pasajlarıyla sınırlanır. Kayıt, saklama süresi, kota ve hizmet kesintisi davranışı henüz doğrulanmadı. AI açıklaması oluşmadığında veya kaynağı doğrulanamadığında teknik sonuç korunur.

### Risk ve doğrulama planı

| Kimlik | Risk | Önlem ve gelecekteki kanıt |
|---|---|---|
| RSK-001 | Eksik veya çelişkili lisans bilgisi | Kaynağı ve eksikliği kaydet. Çelişkili örnekte inceleme sonucu bekle. |
| RSK-002 | Karar desteğinin hukuki görüş olarak kullanılması | Teknik, kurumsal ve insan kararı ayrımını raporda göster. Kullanıcı senaryosunda kontrol et. |
| RSK-003 | MVP kapsamının genişlemesi | Bir ekosistem ve sınırlandırılmış veri girdisi. Kapsam değişimini onaya bağla. |
| RSK-004 | Ağ, kayıt servisi veya API kullanılamıyor | Yerel envanteri koru. Kota, zaman aşımı ve eksik cevap için kısmi raporu doğrula. |
| RSK-005 | Veri aktarımı ve bütçe aşımı | İzinli ve asgari girdi, istek sınırı, harcama tahmini ve hata yolu. Veri ve maliyet kontrollerini seçilen seçenekle doğrula. |
| RSK-006 | AI yanlış madde veya güvenli karar üretiyor | Kaynak/sürüm doğrulaması ve çekimser kalma. Ortak vakalarda atıf doğruluğunu ve yanlış güvenli kararı ölç. |

**Sonuç.** Tek ekosistemli statik çekirdek ve ayrı, kaynakla sınırlı AI açıklama bileşeni akademik MVP için koşullu olarak yapılabilir. Çoklu ekosistem, dosya içi tarama ve karmaşık altyapı eklentileri ayrıca gerekçelendirilmelidir.

## Çıktılar

Beş boyutlu yapılabilirlik değerlendirmesi, mevcut ortam bulgusu, yeniden kullanılan maliyet senaryosu ve risk/kanıt ilişkileri.

## İlgili gereksinimler ve kararlar

CR-001, Aday-01, Aday-04, Aday-08, Aday-09 ve Aday-11. Girdi ekosistemi önerisi [SCP-003](manifest-ecosystem-selection.md) ve ADR-001’de. Model/servis, belge erişimi, kabul eşikleri, takvim ve bütçe kararı açıktır. Nihai kapsam onayı SCP-009’a aittir.

## Doğrulama kriterleri

Beş boyutun her birinde koşul ve sonraki doğrulama bulunmalı. Maliyet sayıları tarihli RES-013 hesabıyla eşleşmeli. Donanım gözlemi, varsayımlar ve ölçülmemiş performans ayrı gösterilmeli.

## Sınırlılıklar

Yerel model çıkarımı, RAG arama kalitesi, entegrasyon, gecikme, gerçek token kullanımı veya harcama ölçülmedi. Çalışma süresi ve cihaz belleği için doğrulanmış değer yok.

## Kaynakça

| Kimlik | Kaynak | Sürüm veya kapsam | Kontrol tarihi |
|---|---|---|---|
| PM-ENV-001 | [Ortam doğrulama raporu](../00-project-management/environment-report.md) | Önceki araç taban çizgisi | 2026-12-14 |
| PM-CHR-001 | [Proje tanımlama belgesi](../00-project-management/project-charter.md) | RSK-001–003 ve teslim | 2026-12-14 |
| CR-001 | [AI kapsam değişikliği](../00-project-management/change-requests/CR-001-ai-integration.md) | Akademik AI beklentisi | 2026-12-14 |
| RES-012 | [RAG ve erişim yöntemleri](../01-domain-research/rag-and-embeddings.md) | Erişim ve bağlam farkları | 2026-12-14 |
| RES-013 | [AI model ve araç karşılaştırması](../01-domain-research/ai-model-and-tool-comparison.md#karşılaştırılabilir-maliyet-örneği) | 14 Aralık 2026 temsili fiyat hesabı | 2026-12-14 |
| RES-014 | [AI değerlendirme planı](../01-domain-research/ai-evaluation-plan.md) | Gelecekteki deney tasarımı | 2026-12-14 |
| BEN-006 | [Benchmark değerlendirmesi](../02-benchmark/benchmark-analysis-report.md) | Doküman temelli kanıt | 2026-12-14 |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Yazar / görev |
|---|---|---|---|
| 0.1 | 2026-12-14 | İlk belge incelemeye hazırlandı. | SCP-002 |
