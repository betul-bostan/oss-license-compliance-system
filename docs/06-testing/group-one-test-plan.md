# Aşama 09 test planı ve değerlendirme kümesi

| Alan | Değer |
|---|---|
| Doküman kimliği | TST-001 |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Güncellenme tarihi | 2026-12-17 |

## Amaç ve zorunlu kapsam

[Strateji](test-strategy.md) ve [SCP-007](../03-requirements/project-success-criteria.md) uyarınca önce kayıtları dondur, geçici SQLite ile çevrimdışı çekirdeği ve REST işlemlerini çalıştır, ardından sonuçları [test günlüğüne](README.md#aşama-09-grup-1) işle. Başlangıç sürümü `1bc275a`. Üretim veritabanı kullanılmaz. Hata halinde ilk sonucu ve düzeltmeyi sakla, ilgili paketi ve regresyonu yeniden çalıştır. Gereksinim bağı [RTM](../03-requirements/requirements-traceability-matrix.md) üzerinden iki yönlü kontrol edilir.

- **SUC-001** için [AC-001–039](../03-requirements/acceptance-criteria.md) v1 kümesinin tamamı zorunludur. SHA-256 `d94357d87579f430cec622555c081c5c568185bb21bc8ceeef37942fa3eb11f4`. Her satırın bütün alt gözlemleri geçmelidir. AC-037 toplu kontrolü diğer 38 satırın tümü geçince geçer. Hedef 39/39. Birim testleri tam kabul yerine sayılmaz.
- **SUC-002/003** için [15 vaka](../../backend/tests/fixtures/rule-reference-v1.csv) sabittir. SHA-256 `677f95a6bd9b94957a089df938a596774804302482953af082594a3104d706be`. [RES-004](../01-domain-research/license-compatibility-matrix.md) ve [madde dayanakları](../01-domain-research/compatibility-rules-concept.md) CMP-001–013 girdilerini ve teknik beklentileri belirler. [Örnek politika](../01-domain-research/governance-workflow-concept.md) ve [DES-009](../05-design/rule-based-policy-engine-design.md) uyarınca yasak DENY, eksik ifa veya belirsizlik REVIEW. CMP-008 için LGPL-2.1 paylaşımlı kitaplık yolu kullanılır. EXC-001/002 bağımsız, kurum içi, kapalı hedefte GPL-2.0-only WITH Linux-syscall-note kapsamının sırasıyla bilinmediği ve doğrulandığı eş çifttir. İlkinde çekimserlik, ikincide istisna kanıtıyla izin beklenir.
- Aktif sürümde iki etiket ve gerekli asgari madde kümesi birlikte doğru olmalıdır. CMP-013 ve EXC-001 için kesin hüküm kurulmaması gerekir. Hedef 15/15, yanlış ALLOW hedefi 0/14 (3 DENY, 11 REVIEW). Ayrı NRM-001–026, bileşik ifade ve çelişki regresyonları bu paydayı büyütmez. Beklentiler üretim tablosundan veya model yanıtından çıkarılmaz. Referans değişirse yeni sürüm ve gerekçe gerekir.
- **SUC-007** için DEV-015 kapsamını ve yedi test dosyasını koru. Ayrıca aynı çekirdeğe açıklama doğrulamasını içeren `app/application/rag_context.py` dosyasının tamamını ekleyip tüm backend testleriyle ikinci ölçümü yap. Her ölçümde yürütülen / çalıştırılabilir satır ≥%80. Dış paketler ve veri dosyaları hariçtir.

Her yürütüm kaydı test kimliği, girdi, beklenen, gerçek, durum ve kanıt içerir. AC satırı kendi girdi ve beklentisini belirler. Başarısız, atlanan, engellenen ve çalıştırılmayan gözlem geçmez. Kısmi kanıt tam kabulü kapatmaz. RSK-001/007/011 için belirsizlik ve bozuk girdiler, RSK-004/005/006/009/010 için sahte kesinti, karar izolasyonu ve gizlilik önce sınanır.

## RES-014 deney hazırlığı

[Deney planının](../01-domain-research/ai-evaluation-plan.md) EVAL-001–007 şablonları [girdi](evaluation-inputs-v1.csv) ve [aday cevap anahtarı](evaluation-reference-v1.csv) olarak ayrıldı. Bu yedi sentetik pilot vaka bağımsız altın küme değildir. Üretime, RAG dizinine veya eğitim örneklerine yüklenmez. Kimlik, küme, müdahale ve yanıt alanları isteme girmez. Bileşenler sentetik, sabit sürüm 1.0.0, dağıtım dışında ek izin yok. Yanlış atıf doğrulama sınırında, zaman aşımı taşıma katmanında, işaretli alan filtre öncesinde uygulanır. Kesinti sırasında yalnız LLM yanıt veremezse hata kaydedilir. Referans etiketler temel vakaya aittir.

1. İki bağımsız inceleyen birincil maddeleri ve POL-EX-001@0.1 kararını çıktı görmeden kontrol eder. Anlaşmazlık üçüncü incelemeye gider. Geliştirmede görülen yakın varyantlar ve aynı şablon kümeleri nihai testten ayrılır. Pilotla aynı örneklerden genelleme yapılmaz. Onaydan sonra girdi, cevap anahtarı, kaynak özeti ve sınıf dağılımı hash ile sabitlenir.
2. A yalnız kural, B yalnız LLM, C kural + LLM + metadata RAG. Aynı güvenli olgular ve politika, B/C için aynı model ve ayarlar kullanılır. B üretim kararına yazamaz. Çıktılar teknik etiket, politika, belirsizlik, iddia, atıf ve hata alanlarına dönüştürülür. Sıra dönüşümlü ABC/BCA/CAB. Vaka başına üç tekrar önerisiyle 63 planlı gözlem, en çok 42 model gönderimi. Kesinti ve yerel engel gerçek gönderim sayılmaz.
3. Yalnız ayrıca yetki verilirse ücretsiz proje ve kalan kota her gönderimden önce doğrulanır. Tek ortak kalıcı sayaç, kayan 24 saatte en çok bir gönderim, otomatik tekrar ve ücretli geçiş yok. 42 gönderim için ilk ve son arasında en az 41 gün gerekir. Veritabanı, proje veya anahtar değiştirerek hızlandırma yapılmaz. Süre veya kota yetmezse kalanlar engellendi olarak raporlanır. B kolu için aynı korumalar sağlanmadan deney başlatılmaz.
4. Her denemede sürüm/ayar, veri ve istem özeti, geçerli yanıt, ret, zaman aşımı, gecikme, token ve bilinen maliyet ayrı tutulur. Ham sır saklanmaz. [Ölçüm sözlüğüne](../01-domain-research/ai-reliability-and-evaluation.md) göre teknik ve politika doğruluğu, sınıf bazlı precision/recall, makro F1, hata ve yanıt kapsaması, yanlış ALLOW, p50/p95, tutarlı geçerli tekrar çiftleri ve vaka bazlı eşleşmiş farklar raporlanır. Tekrarlar bağımsız örnek sayılmaz. Sıfır payda hesaplanamaz.
5. **SUC-004** bağımsız şema kontrolünden geçen / yayımlanan açıklama %100. **SUC-005** doğru sürüm ve ilgili maddeyle desteklenen / yayımlanan tüm iddia–atıf çiftleri ≥%95. **SUC-006** destekli / tüm denetlenebilir iddialar ≥%90. Atıfsız iddialar ikinci paydaya girer. Desteksiz veya çelişkili iddialar ayrıca işaretlenir. Bu grupta üç kol da çalıştırılmaz.

## Değişiklik geçmişi

| Sürüm | Tarih | Açıklama | Görev |
|---|---|---|---|
| 0.1 | 2026-12-17 | Kabul ve kural kümeleri ile pilot protokolü sabitlendi. | TST-001 |
