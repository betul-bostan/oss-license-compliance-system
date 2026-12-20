# Ders teslimi için yönerge kontrol listesi

FIN-004 kapsamındaki ders sürümü · 1.1 · 20 Aralık 2026 · Kullanıcı incelemesine hazır

[Word](course-final-report.docx) · [PDF](course-final-report.pdf) · [Markdown](course-final-report.md) · [Korunan kapsamlı rapor](academic-report.md)

Kullanıcının ilettiği Yazilim_Muhendisligi_Ornek_Proje_Raporu.docx belgesinin bir kopyası doğrudan şablon olarak kullanıldı. Kapak logosu, konumu, kenar boşlukları, Times New Roman metinleri, başlıklar ve Table Grid çizgileri örnekten alındı. Yönergedeki yedi başlık ve A4 korundu. Örnekteki sunum planı 5.6 altında yer alır. Örnek altbilgisindeki imza yerine ortalanmış sayfa numarası kullanıldı.

“Karşılandı” rapor içeriğinin varlığını ve kayıtlarla uyumunu ifade eder. Yazılımın nihai kabulü ayrıca değerlendirilir.

| Beklenti | Rapordaki yer | Kanıt ve doğrulama durumu |
|---|---|---|
| Akademik kapak ve bilgiler | s. 1 | Ad, başlık, Kastamonu Üniversitesi, Bilgisayar Mühendisliği, ders ve 2026–2027 yer alıyor. Öğrenci numarası, ders sorumlusu ve tarih kullanıcı tarafından tamamlanacak. |
| Düzen, uzunluk, Türkçe ve sayfa numarası | s. 1–17 | Karşılandı. Ek yok. 17 A4 sayfa, kapakta numara gizli. Özet ve içindekiler s. 2. 14 numaralı tablo, dokuz şekil ve iki kod alıntısı var. İçindekiler sabittir, düzenleme sonrası sayfa başlangıçlarını kontrol edin. |
| Proje adı, problem, amaç, kullanıcı, sınırlar | 1. Proje Tanıtımı, s. 2 | Karşılandı. [SCP-001](../03-requirements/problem-definition-and-target-users.md) ve [kapsam](../03-requirements/scope-and-technology-baseline.md). |
| Lisanslar, yönetişim, literatür, benzer sistemler | 1.3–1.5, s. 3 | Karşılandı. [OpenChain](../01-domain-research/openchain-and-governance.md), [karşılaştırma](../02-benchmark/benchmark-analysis-report.md) ve [AI yayınları](../02-benchmark/ai-license-analysis-literature.md). Başarı sıralaması yapılmadı. |
| İşlevsel, kalite ve AI gereksinimleri | 2. Gereksinim Analizi, s. 4 | Karşılandı. [39 FR](../03-requirements/functional-requirements.md), [15 NFR](../03-requirements/non-functional-requirements.md), [14 AI-R](../03-requirements/ai-requirements.md) kimlik aralıkları ve [RTM](../03-requirements/requirements-traceability-matrix.md). |
| MoSCoW | 2.2, s. 4, Tablo 3 | Karşılandı. [SCP-006](../03-requirements/mvp-scope-definition.md) temelinde geriye dönük yorum. Zorunlu kayıtlar düşürülmedi. |
| En az üç hikâye ve Given–When–Then | 2.3, s. 5 | Karşılandı. [US-001, 002, 003, 006](../03-requirements/user-stories.md) sırasıyla [AC-006, 001, 014, 030](../03-requirements/acceptance-criteria.md) ile eşleşir. Dördü de [geçti](../06-testing/acceptance-status.csv). |
| Dört katman, teknoloji ve gerekçe | 3. Yazılım Tasarımı, s. 5–6 | Karşılandı. [Modüller](../04-architecture/technical-guide.md), [teknoloji seçimi](../03-requirements/software-technology-selection.md), [ADR-002](../adr/ADR-002-software-technology-stack.md). |
| UML Use Case, bileşen ve Sequence | 3.3–3.5, s. 6–7 | Karşılandı. [Kullanım durumları](figures/course-use-case.png), [bileşenler](figures/course-components.png) ve [sıralama](figures/course-uml-sequence.png) görsel olarak yer alır. [DES-003](../05-design/uml-and-process-diagrams.md). |
| SQLite modeli ve ER | 3.7, s. 8 | Karşılandı. [ER](figures/course-er.png), [veri sözlüğü](../05-design/data-dictionary.md), [analiz tabloları](../../backend/app/infrastructure/analysis_schema.sql) ve [bilgi deposu](../../backend/app/infrastructure/sqlite_knowledge.py). Seçilmiş alanlar gösterildi. |
| AI, metadata tabanlı RAG ve Gemini | 3.8 ve 4.6, s. 8, 12 | Karşılandı. [DES-010](../05-design/llm-and-rag-architecture-design.md), [DES-011](../05-design/ai-output-validation-and-security-design.md), [koşullu ADR-003](../adr/ADR-003-ai-and-rag-approach.md). |
| REST yapısı ve işlem sınırları | 3.6 ve 4.1, s. 7, 9 | Karşılandı. Sekiz [REST işlemi](../05-design/api-design.md), sağlık kontrolü ayrı. |
| Ortam ve klasörler | 4. Uygulama Geliştirme, s. 9 | Karşılandı. [Backend](../../backend/README.md), [frontend](../../frontend/README.md), [kurulum](../07-deployment/README.md). |
| npm, SemVer, BFS, SPDX ve gerçek kod | 4.2–4.3, s. 9–10 | Karşılandı. [Graf gezintisi](../../backend/app/domain/npm_inventory.py) ve [normalizasyon](../../backend/app/domain/spdx_normalization.py) alıntıları kaynaktan alındı. |
| Teknik karar ve kurum politikası | 4.4, s. 10 | Karşılandı. [Uyumluluk](../../backend/app/domain/compatibility.py) ile [politika](../../backend/app/domain/institution_policy.py) ayrı. |
| Gerçek uygulama ekranları | 4.5–4.6, s. 11–12 | Karşılandı. [82 bağımlılıklı proje formu](../08-user-guide/screens/upload.png) ve [ayrı küçük INT-006 kaydı](../08-user-guide/screens/recorded-explanation.png). Rapor için gri tonlamalı kopyalar kullanıldı. Renkli asıllar korundu. |
| Strateji, birim, entegrasyon, işlevsel senaryo ve hata düzeltmeleri | 5. Yazılım Testleri, s. 13 ve Tablo 4 | Karşılandı. [Strateji](../06-testing/test-strategy.md), [DEV-003 ve UI-010](../00-project-management/progress-log.md). Önceki koşuda 348/348 ve 29/29. Bu revizyonda testler yeniden yürütülmedi. |
| Performans, kapsam, kural ve kabul | 5.3–5.4, s. 14 | Karşılandı. [Yerel süreler](../06-testing/latency-percentiles.csv) ve [ölçümler](../06-testing/final-test-evaluation.md). 82 bağımlılık, p50 115,139 ms ve p95 265,030 ms. Çekirdek %95,14, kural 15/15, yanlış izin 0/14, kabul 29/39. |
| Güvenilirlik ve bilimsel sınırlılıklar | 5.5, s. 15 | Sınırlılık raporlandı. [Güvenlik testleri](../06-testing/group-two-evaluation.md) ve [pilot](../06-testing/academic-pilot.md) ayrı. Bağımsız değerlendirme yok, üstünlük kanıtlanmadı, SUC-004–006 açık. |
| Gerçekleşen işlevler, katkı, sorun, çözüm, gelecek | 6. Sonuç ve Değerlendirme, s. 16 | Karşılandı. [Açık on kriter](../06-testing/acceptance-status.csv) dört durum grubunda korundu. |
| Yayınlar, standartlar, teknik belgeler ve API | 7. Kaynakça, s. 17 | Karşılandı. 16 kaynak, [mevcut araştırma envanteri](../01-domain-research/references.md) ve ADR-003 temelinde metinle eşleştirildi. Harici sayfalar yeniden araştırılmadı. |

Word dosyası LibreOffice ile açılıp PDF’ye dönüştürüldü. Sayfalar görsel olarak incelendi. Microsoft Word’de ayrı bir prova yapılmadı. PDF kapağında üç boş form alanı vardır. FIN-010 kapanışı kullanıcı incelemesine bağlıdır.

PDF’nin 17 sayfasının renk kanalları karşılaştırıldı. Yalnız ilk sayfadaki logo alanında renk bulundu. DOCX içindeki logo, öğretim elemanının dosyasındaki özgün PNG ile birebir aynı. Diğer dokuz görsel tek kanallıdır. [Performans grafiğinde](figures/course-latency.png) tarama deseni ve değer etiketleri kullanıldı.
