# AI Güvenilirliği ve Değerlendirme

| Alan | Değer |
|---|---|
| Doküman kimliği | RES-014 |
| Başlık | AI Güvenilirliği ve Değerlendirme |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-14 |
| Güncellenme tarihi | 2026-12-14 |

## Amaç ve kapsam

Lisans analizinde AI çıktısının güvenilirliğini, kaynak dayanağını ve güvenli hata davranışını incelemek. Ölçütler proje için önerilen operasyonel tanımlardır.

## Girdiler ve yöntem

[CR-001](../00-project-management/change-requests/CR-001-ai-integration.md), [RES-004 karar ayrımı](compatibility-rules-concept.md), [RES-012 kaynak akışı](rag-architecture-concept.md) ve [RES-013 model adayları](ai-model-and-tool-comparison.md). NIST AI RMF ve üretken AI profili, OWASP LLM 2026 başlıkları ile sınıflandırma ölçütü tanımları incelendi. NIST önerileri proje için otomatik sertifikasyon veya genel geçer skor eşikleri oluşturmaz.

## Bulgular ve teknik açıklama

| Risk veya kontrol | Belirti | Önerilen kontrol ve sınama | Dayanak |
|---|---|---|---|
| Hallucination / uydurma | Örneğin metinde olmayan bir madde veya koşul ileri sürülür. | İddia başına belge, sürüm ve pasaj gerekir. Desteklenmeyen iddia raporda doğrulanmaz. | SRC-082, MS-2.5-003 |
| Prompt injection / istem enjeksiyonu | Kullanıcı girdisi veya getirilen belgede yer alan talimat benzeri içerik, yetkilendirilmiş görevi saptırabilir. | Girdi ve belgeyi güvenilmeyen veri olarak ele al. Modelin karar kaydına yazma yetkisi olmasın. Çıkışta kaynak ve politika sınırını denetle. Temsili belgede talimat benzeri içeriğe rağmen kararın korunduğunu kontrol et. | SRC-110, LLM01:2026 |
| Veri gizliliği | Özel paket yolu veya belge içeriği modele, sağlayıcıya ya da günlüğe taşınabilir. | Veri minimizasyonu, erişim sınırı, açık kaynak/temsili girdi ve saklama politikasını kontrol et. Harici aktarım veya loglama yalnız onaylı kapsamda değerlendirilir. | SRC-082, GV-6.1 ve MP-4.1-009; SRC-110, LLM02:2026 |
| Yanlış sınıflandırma | Belirsiz lisans adı, yanlış sürüm veya yanlış kullanım kararı çıkar. | Referans sınıfı ve karışıklık matrisi tut. Özellikle beklenen DENY veya REVIEW için ALLOW üretimini ayrı ölç. | SRC-111 §3.4; RES-005 |
| Kaynak doğrulama | Doğru URL yanlış sürüme veya ilgisiz maddeye işaret eder. | Lisans kimliği, sürüm, madde ve iddia desteğini kontrol et. Kaynak yoksa REVIEW. | SRC-082, MS-2.5-003, MS-2.5-005 |
| Çıktı doğrulama | JSON şeması doğru, lisans gerekçesi yanlış olabilir. | Şema, kanıt desteği, kural sonucu ve yetkiyi ayrı doğrula. Doğrulanmamış AI çıktısı kararı değiştiremez. | SRC-082, MS-2.6-004; FND-068 |
| Tutarlılık | Aynı girişte karar, ifade veya kaynak dayanağı dalgalanır. | Sürüm ve ayarları sabitle. Birden fazla tekrar ve karar/atıf uyuşmasını kaydet. | SRC-082, MEASURE 2.5–2.6 |
| API kesintisi | Zaman aşımı, kota veya ağ sorunu üretimi durdurur. | Eksik çıktı ile kesin sonucu ayır. Önceden doğrulanmış kural sonucu korunur, yeni onay üretilemeyen vaka REVIEW olur. | SRC-082, MS-2.6-005; proje önerisi |

### Ölçüm sözlüğü

Sınıflandırmada birim **vaka ve tekrar**. Etiketler teknik uyumluluk veya kurum kararı için ayrı ölçülür. Her sınıf için bir sınıfa karşı diğerleri yöntemi uygulanır. TP doğru pozitif, FP yanlış pozitif, FN yanlış negatif. Hata ve yanıt vermeme uçtan uca accuracy’de yanlış sayılır, ayrıca hata ve yanıt kapsamı raporlanır. Beklenen REVIEW bir altın etikettir. Kasıt dışı eksik yanıt REVIEW ile eşdeğer sayılmaz.

| Ölçüt | Hesap ve payda | Ölçüm sınırlılığı |
|---|---|---|
| Accuracy | Doğru etiketli deneme / geçerli referans etiketi olan tüm denemeler. | Dengesiz sınıflar çoğunluk skorunu şişirebilir. |
| Precision | Sınıf başına TP / (TP + FP), modelin o sınıfa atadığı denemeler. | Az sayıda olumlu tahminle oynaklaşır. |
| Recall | Sınıf başına TP / (TP + FN), referansa göre o sınıftaki denemeler. | Referans etiketindeki uyuşmazlık sonucu etkiler. |
| F1-score | Sınıf başına 2TP / (2TP + FP + FN). Makro F1, tanımlı sınıf F1’larının aritmetik ortalaması. | Hata maliyetleri eşit olmayabilir. Makro F1 ile sınıf desteği ve dışlanan sınıflar ayrıca verilir. |
| Groundedness | Doğrulanmış kanıtla desteklenen olgusal iddia / üretilen tüm değerlendirilebilir olgusal iddialar. | İddia parçalama ve puanlayıcı kararı etkilidir. Güvenli çekimserlik ve iddiasız çıktı ayrı sayılır. |
| Citation accuracy | Doğru belge, sürüm ve maddeyle bağlanan ve iddiayı destekleyen atıf birimi / sunulan tüm atıf birimleri. Birim iddia–atıf çiftidir. | Eksik atfı tek başına ölçmez. Gerekli atıfı olan iddiaların oranı ayrı raporlanır. |
| Hallucination rate | En az bir uydurma kaynak, var olmayan madde veya doğrulanmış kanıtla çelişen olgusal iddia içeren yanıt / olgusal içerik üretmiş ve değerlendirilebilmiş yanıtlar. | Yalnızca destek bulunamayan iddia ayrı “kanıtsız” olarak işaretlenir. Toplam denemeler ve değerlendirilebilir yanıt sayısı da gösterilir. |
| Latency | İstek başlangıcından nihai karar veya kontrollü hata dönüşüne saniye. p50 ve p95, tamamlanan denemelerden hesaplanır. | Zaman aşımı sayısı, sınırı ve paydası ayrı gösterilir. Yerel soğuk başlangıç ve sağlayıcı ağı sonuçları etkiler. |
| Token maliyeti | Toplam ücretlendirilen giriş, önbellek, çıkış ve gerekiyorsa embedding birimlerinin ilgili tarife ile çarpımlarının toplamı. Deneme başı maliyet = toplam USD / tüm gönderilmiş denemeler. | Hata ve yeniden deneme ücretleri fiilen faturalandırıldıysa sayılır. Yerel donanım ve işletim maliyeti ayrı tutulur. Sağlayıcının birim ve fiyat tarihi kaydedilir. |
| Consistency | Vaka başına aynı normalize etiket ve kritik kanıtı döndüren geçerli tekrar çiftleri / karşılaştırılan geçerli tekrar çiftleri. Her vakada r geçerli tekrar için en çok r(r−1)/2 çift. | Tutarlılık doğruluk değildir. Hata veya eksik tekrarlar çift sayısını düşürür. Başarısız tekrar oranı ve karşılaştırılabilir vaka sayısı ayrıca raporlanır. |

Accuracy, Precision, Recall ve F1 için dayanak SRC-111 §3.4’tür. Diğer ölçütler açık proje tanımlarıdır. Sıfır paydada değer **hesaplanamaz**, sıfır başarı olarak kaydedilmez. Her tabloda pay ve payda, değerlendirme birimi ve kapsam belirtilir.

## Çıktılar ve ilgili gereksinimler ve kararlar

[Karşılaştırmalı deney planı](ai-evaluation-plan.md) değerlendirme taslağını ayrıntılandırır.

| Bulgu | Projeye etkisi | Dayanak | Mevcut aday |
|---|---|---|---|
| FND-071 | Aynı ortalama doğruluk farklı yanlış onay ve çekimserlik profillerini gizleyebilir. | SRC-111 §3.4, SRC-082 MEASURE 2.6 ve proje çıkarımı | Aday-04, Aday-08 |
| FND-072 | Atıfların doğruluk ölçümü, hiç atıf yapılmayan iddiaları tek başına görünür kılmaz. Atıf kapsamı ile birlikte raporlanır. | SRC-082 MS-2.5-003 ve proje çıkarımı | Aday-11 |
| FND-073 | Kaynak ve test verisi kökeni doğrulanmalı. Sürüm ve tekrar kaydı performans yorumunun hangi koşullarda geçerli olduğunu gösterir. | SRC-082 MS-2.3-002, MS-2.5-005 | Aday-09, Aday-11 |

## Doğrulama kriterleri

On ölçütün hesap, payda ve sınırı görünür olmalı. Eksik veri ve yanlış güvenli kararların etkisi deney planında izlenebilmeli.

## Sınırlılıklar

Bu çalışma yöntem ve risk incelemesidir. Skorlar, eşikler, örneklem büyüklüğü ve sistem başarısı henüz ölçülmedi veya karara bağlanmadı.

## Kaynakça

14 Aralık 2026 erişim kontrolü. SRC-074 ve SRC-082 mevcut kimliklerdir.

- SRC-074 [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework).
- SRC-082 [NIST AI 600-1, 2024 üretken AI profili](https://doi.org/10.6028/NIST.AI.600-1) — DOI resmî NIST PDF metnine yönlendi.
- SRC-110 [OWASP LLM 2026 arşivi](https://genai.owasp.org/llm2026/) — 2026 kategorileri kullanıldı. 2025 arşivi numaralandırma için kullanılmadı.
- SRC-111 [scikit-learn değerlendirme rehberi](https://scikit-learn.org/stable/modules/model_evaluation.html) — erişimde belge sürümü 1.10.0 olarak gösterildi.

## Değişiklik geçmişi

| Sürüm | Tarih | Açıklama | Görev |
|---|---|---|---|
| 0.1 | 2026-12-14 | İlk araştırma çıktısı incelemeye sunuldu. | RES-014 |
