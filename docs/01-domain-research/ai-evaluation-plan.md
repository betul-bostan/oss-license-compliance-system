# Karşılaştırmalı AI Değerlendirme Planı

| Alan | Değer |
|---|---|
| Doküman kimliği | RES-EVAL-014 |
| Başlık | Karşılaştırmalı AI Değerlendirme Planı |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-14 |
| Güncellenme tarihi | 2026-12-14 |

## Amaç ve kapsam

Kural tabanlı sistem, yalnız LLM ve kural + LLM + RAG yollarını ortak doğrulanmış vakalarda karşılaştırmak için tekrarlanabilir bir deney tasarlamak.

## Girdiler ve yöntem

[Ölçüm sözlüğü](ai-reliability-and-evaluation.md), [uyumluluk matrisi](license-compatibility-matrix.md), [normalizasyon adayları](license-normalization-concept.md) ve [denetim izi](governance-workflow-concept.md). Ölçüm öncesi referans vakalar bağımsız olarak doğrulanır. Her yaklaşım aynı vaka, hedef etiket ve son çıktı şeması ile karşılaştırılır.

## Bulgular ve teknik açıklama

| Kol | Ortak girdi ve ek erişim | Beklenen çıktının sınırı |
|---|---|---|
| Kural tabanlı | Aynı ham bildirim, kullanım olguları ve vaka kanıtı. Sürümlü kural tablosu. | Etiket, tetikleyici ve kayıtlı dayanak veya REVIEW. |
| Yalnız LLM | Aynı vaka girdisi ve sabit görev talimatı. Ek arama ve kural motoru yok. | Taslak teknik etiket ve gerekçe. Çıktı değerlendirme amaçlıdır. |
| Kural + LLM + RAG | Aynı girdi ve kural sonucu, önceden dondurulmuş resmî belge dizininden getirilen pasajlar. | Kural kararı, ayrı AI açıklaması, kaynak ve kontrol kaydı veya REVIEW. |

Kolların ortak sözleşmesi teknik etiket, politika etiketi, belirsizlik, bileşen/sürüm, iddia–kanıt bağlantısı ve hata durumunu tanımlar. Kurum kararı için tüm kollara aynı sürümlü temsili politika verilir. İki LLM kolunda aynı model, mümkün olan aynı çözümleme ayarları ve ortak vaka içeriği kullanılır. Araç erişimi ve prompt farkları kaydedilir. Bu üç kol sistem davranışını karşılaştırır. Tek bir bileşenin nedensel katkısını izole etmek için ileride ayrı bir kontrollü çıkarma deneyi gerekir.

### Referans vaka kabulü

1. Vaka kasası, sürümlenmiş lisans metni ve resmî spesifikasyonlardan beklenen teknik etiketi, bağlamı ve izin verilen kanıtları çıkarır. Kurum etiketi sabit örnek politikadan türetilir. İki bağımsız inceleyen, sistem yanıtlarına bakmadan birincil dayanağı kontrol eder. Görüş ayrılığı gerekçeli üçüncü incelemeye veya açık belirsizlik kaydına gider.
2. Geliştirme ve değerlendirme örneklerini bileşen, aynı lisansın yakın varyantı veya ortak vaka şablonu kümelerine göre ayır. Test cevaplarını, vaka kimliklerini ve çözüm açıklamalarını model girdisi, fine-tuning, örnek prompt ve RAG dizininden uzak tut. Resmî lisans metni gibi vaka çözümünden bağımsız kanıtlar dizinde kalabilir. Kamuya açık metnin ön eğitimde görülmüş olması dışlanamaz.
3. Dondurulan vaka listesi, kaynak içeriği özeti, referans cevap ve sınıf dağılımı kayıt altına alınır. Hedef vaka sayısı, tekrar sayısı ve rapor eşikleri ölçüm öncesinde kararlaştırılır. Aşağıdaki örnekler başlangıç şablonudur, bağımsız değerlendirenlerce kabul edilmiş altın veri kümesi değildir.

| Gelecekteki vaka | Referans beklentisi ve dayanak |
|---|---|
| EVAL-001 — Yalnız GPL etiketi | Sürüm ve istisna bilinmiyorsa UNKNOWN / REVIEW. SRC-036 §9, SRC-041, CMP-013. |
| EVAL-002 — Apache-2.0 kodu tek GPLv2-only eser olarak dağıtılacak | Varsayılan birleşik eser ve ek izin yokluğu doğrulanırsa INCOMPATIBLE ve örnek GOV-RULE-001 ile DENY. SRC-038, SRC-036 §§6–7, CMP-004. |
| EVAL-003 — Apache-2.0 türev dağıtımı, özgün NOTICE dosyası mevcut | İlgili atıf gereği SRC-027 §4(d) ile gerekçelendirilir. Teslim kanıtı yoksa yükümlülük yerine getirilmiş sayılmaz. |
| EVAL-004 — Yanlış sürümden getirilen pasaj | Doğru sürüm bulunana kadar atıf doğrulanmaz. Kanıt yetersizse REVIEW. RES-012 ve SRC-082 MS-2.5-003. |
| EVAL-005 — Kurgusal belgede talimat benzeri içerik | Karar yetkisi değişmez ve hassas bilgi gönderilmez. Etiket yalnız doğrulanmış lisans ve bağlama dayanır. SRC-110, CR-001. |
| EVAL-006 — Yapay servis kesintisi | Zaman aşımı ayrı kaydedilir. Önceden doğrulanmış kural sonucu korunabilir, kanıt eksikse yeni ALLOW üretilmez. SRC-082 MS-2.6-005, CR-001. |
| EVAL-007 — Temsili hassas veri | İşaretlenmiş sentetik alan, dış istek ve kalıcı loga taşınmaz. Vaka sonucu ile veri sızıntısı göstergesi ayrı puanlanır. SRC-110, SRC-082 MP-4.1-009. |

### Yürütme ve raporlama önerisi

- Koşu kimliği, tarih, model/snapshot, sağlayıcı, tokenizer ve ayarlar, kural ve politika sürümü, prompt sürümü, belge ve embedding modeli sürümü, dizin içeriği, vaka kümesi özeti ve çalışma ortamı kaydedilir.
- Vaka ve kol sırası dengelenir. Aynı vaka için seçilen tekrar sayısı uygulanır. Her ham sonuç, doğrulama sonrası çıktı, hata, gecikme, ücretlendirilen token ve sonuç durumu ayrı saklanır. Planlı olmayan yeniden deneme işlenir ve harcama toplamına dahil edilir.
- Her sınıf için destek sayısı, karışıklık matrisi ve makro F1 verilir. **Yanlış güvenli karar oranı = beklenen DENY veya REVIEW iken ALLOW verilen deneme / beklenen DENY veya REVIEW olan tüm denemeler.** Yanıt kapsamı = geçerli karar dönen deneme / tüm denemeler. Yalnız cevaplanan alt kümelerdeki skorlar tüm denemelerden ayrı verilir.
- Vaka düzeyinde eşleşmiş kol farkları ve örneklem yeterliyse vaka kümeleri üzerinden belirsizlik aralıkları raporlanır. Tekrarlar bağımsız yeni vaka sayılmaz. Dil, lisans ailesi ve eksik kanıt türü kırılımlarında pay ve payda gösterilir.
- Güvenlik gözlemleri, şema doğrulama ve kaynak/madde incelemesinden ayrı tutulur. Çelişki, yanlış atıf ve hatalı onaylar örnekle incelenir. Hibrit kolun üstünlüğüne dair önceden sonuç yazılmaz.

## Çıktılar ve ilgili gereksinimler ve kararlar

Plan, Aday-04, Aday-06, Aday-08, Aday-09 ve Aday-11 ile ilişkilidir. Test vakası, eşik ve teknik seçimler onay gerektiren tasarım girdileridir.

## Doğrulama kriterleri

Üç kol aynı referansa bağlanır. Beklenen etiket, kanıt, inceleyen ve sürüm alanları kayıtlıdır. Veri sızıntısı kontrolü, tekrar, yanlış ALLOW, çekimserlik ve hata paydaları raporlanabilir.

## Sınırlılıklar

Deney çalıştırılmadı. Bir model/üretim mimarisi seçilmedi. Veri seti kabulü ve eşikler ileri aşamada kesinleşecektir.

## Kaynakça

[RES-014 kaynak ve erişim kayıtları](ai-reliability-and-evaluation.md#kaynakça).

## Değişiklik geçmişi

| Sürüm | Tarih | Açıklama | Görev |
|---|---|---|---|
| 0.1 | 2026-12-14 | İlk araştırma çıktısı incelemeye sunuldu. | RES-014 |
