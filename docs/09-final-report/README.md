# Akademik rapor ve ölçüm görselleri

FIN-005 · DIR-FIN-001 · Sürüm 1.0 · 19 Aralık 2026

**Yapay Zekâ Destekli Açık Kaynak Lisans Uyumluluk Analiz Sistemi**

[Markdown raporu](academic-report.md) · [Düzenlenebilir Word](academic-report.docx) · [Doldurulabilir kapaklı PDF](academic-report.pdf) · [Kaynakça](academic-report.md#kaynakça)

FIN-004 raporunun kaynak metni Markdown'dır. Word ve PDF aynı metinden üretildi. Üniversite, bölüm, öğrenci numarası, ders kodu ve öğretim elemanı için boş alanlar bırakıldı. Kişisel bilgileri yalnız yerel teslim kopyasına girin. PDF formunu doldurmak için belgeyi indirin.

## Doğrulanmış ölçümler

| Ölçüm | Sonuç | Kanıt |
|---|---|---|
| Otomatik testler | Backend 348/348, frontend 29/29, toplam 377/377 | [Temiz kurulum](../07-deployment/README.md#6-teslim-kanıtı-ve-sınırlar) |
| Satır kapsamı | 1.193/1.254 (%95,14), geniş 1.331/1.397 (%95,28) | [Ölçümler](../06-testing/presentation-measures.csv) |
| Sistem kapsamı | REST 8/8, gereksinim izi 68/68 | [RTM](../03-requirements/requirements-traceability-matrix.md) |
| Kabul | 29/39 (%74,36), dört kısmi, üç engelli, iki ölçülmeyen, bir başarısız | [Kabul satırları](../06-testing/acceptance-status.csv) |
| Kural ve yanlış izin | 15/15, yanlış ALLOW 0/14 (3 DENY, 11 REVIEW) | [Sabit referans](../../backend/tests/fixtures/rule-reference-v1.csv) |
| 82 paket, API-201 | p50 115,139 ms ve p95 265,030 ms | [TST-006](../06-testing/latency-percentiles.csv) |
| Önceki INT-006 | Bir canlı açıklama ve dört madde bağlantısı | [Kayıt](../06-testing/README.md#aşama-08-grup-3) |

## Görsel dizini

PNG dosyaları özgün boyutta indirilebilir. Numaralar rapordaki şekil sırasını izler.

| Şekil | İçerik | Kaynak veya hesaplama |
|---|---|---|
| [01](figures/architecture.png) | Sistem mimarisi | [Dört katman ve 13 modül](../04-architecture/technical-guide.md) |
| [02](figures/uml-sequence.png) | UML sıralama diyagramı | [DES-003](../05-design/uml-and-process-diagrams.md) başarılı akışının özeti |
| [03](figures/analysis-flow.png) | Analiz işlem akışı | [DES-006](../05-design/manifest-dependency-analysis-design.md) |
| [04](figures/decision-rag.png) | Karar ve açıklama | [DES-010](../05-design/llm-and-rag-architecture-design.md) ve [DES-011](../05-design/ai-output-validation-and-security-design.md) |
| [05](../08-user-guide/screens/upload.png) ve [06](../08-user-guide/screens/recorded-explanation.png) | İki ayrı gerçek ekran | [FIN-003](../08-user-guide/README.md). İkinci kayıt 82 paketli projeye ait değildir. |
| [07](figures/tests.png) | Otomatik testler | presentation-measures.csv içindeki iki passed test sayısının toplamı |
| [08](figures/coverage.png) | Kapsam ve %80 hedef | SUC-007 satırlarında yürütülen / toplam × 100 |
| [09](figures/acceptance.png) | Kabul dağılımı | acceptance-status.csv durum sayıları. 28 geçti ve bir önceki kanıt birleştirildi. |
| [10](figures/latency.png) | Analiz yüzdelikleri | latency-percentiles.csv içindeki API-201 satırları. Her grupta 30 tekrar, ağ ve canlı model hariç. |
| [11](figures/pilot.png) | Tamamlanamamış pilot | [v2](../06-testing/metrics-exploratory-v2.csv) ve [v3](../06-testing/metrics-exploratory-v3.csv) yayın paydaları, [hata nedenleri](../06-testing/academic-pilot.md) |

Dört rezervasyonda iki yerel ret, bir zaman aşımı ve bir HTTP hatası vardı. 26 yer bekliyor. Pilot yayını ve karşılaştırılabilir çift yok. Bağımsız insan puanlaması yapılmadı. SUC-004–006 oranları tanımsızdır. Hibrit üstünlüğü kanıtlanmadı. Grafikler önceki ölçümlerin sunumudur, yeni bir deney değildir.
