# Açık Kaynak Lisans Uyumluluk Analiz Sistemi

Yazılım bağımlılıklarının lisanslarını analiz etmeyi ve olası uyumluluk risklerini raporlamayı amaçlayan akademik bir Yazılım Mühendisliği projesidir. Müfredat odağı **OSS Governance**'dır.

> Bu proje hukuki danışmanlık sunmaz. Üretilen lisans bulguları teknik analiz niteliğindedir; kurum politikası değerlendirmesi ayrıca ele alınacaktır.

## Amaç ve MVP

Asgari uygulanabilir ürün (MVP) aşağıdaki yetenekleri kapsar:

- manifest analizi,
- lisans eşleştirme,
- raporlama.

Öğretim elemanının 14 Aralık 2026 tarihli beklentisiyle yapay zekâ entegrasyonu akademik teslim kapsamına eklendi. Entegrasyonun görevi, MVP’deki yeri ve teknoloji seçimi araştırma ve yapılabilirlik aşamalarında belirlenecek.

## Akademik teslim çıktıları

- Çalışan uygulama
- Profesyonel proje dokümantasyonu
- Kullanılan bütün teknolojilerin çalışma mantığını ve projedeki görevini açıklayan 10–15 dakikalık sunum

## Mevcut aşama

Aşama 05 tasarım taban çizgisi v0.1 belge düzeyinde onaylandı. Aşama 06’da SQLite geçmişi ve raporlar, sürümlü lisans kararları ve Türkçe açıklama akışı yerel sahte sağlayıcıyla doğrulandı. Aşama 06 koşullu geliştirme kabulü aldı. Aşama 07 [kontrol paneli, yükleme, analiz ayrıntıları, AI açıklaması, rapor ve geçmiş](frontend/README.md) için geliştirme ve yerel doğrulama kabul edildi. [Aşama 08 entegrasyonu](docs/06-testing/README.md#aşama-08-grup-3) kabul edildi. [Aşama 09 Grup 1](docs/06-testing/README.md#aşama-09-grup-1) kabul edildi. [Grup 2](docs/06-testing/group-two-evaluation.md) rapor üzerinden kabul edildi. [Grup 3 akademik pilotu](docs/06-testing/academic-pilot.md) çevrimdışı yürütüldü. Canlı deney ayrı onay bekliyor. Nihai kabul açık. Kullanıcının canlı Gemini denemesi doğrulandı. [Kayıtlı açıklama](backend/README.md#gemini-kaydını-web-arayüzünde-kontrol-etme) yeni çağrı yapmadan incelenebilir. ADR-003 koşullu, bağımsız kalite ölçümleri açık. [Tasarım](docs/05-design/system-design-baseline.md), [çalıştırma rehberi](backend/README.md) ve [teslim kaydı](docs/00-project-management/progress-log.md#aşama-08-uygulama-planı).

Alan araştırması çıktıları. [Bütünleşik araştırma raporu](docs/01-domain-research/domain-research-report.md), [kavram sözlüğü](docs/01-domain-research/glossary.md) ve [kaynak dizini](docs/01-domain-research/references.md).

Grup 2 çıktıları. [RES-011 LLM ve Transformer](docs/01-domain-research/llm-and-transformer.md), [RES-012 RAG](docs/01-domain-research/rag-and-embeddings.md) ve [RES-013 teknoloji adayları](docs/01-domain-research/ai-model-and-tool-comparison.md).

Grup 1 çıktıları. [RES-006 OpenChain](docs/01-domain-research/openchain-and-governance.md), [RES-007 SCA ve SBOM](docs/01-domain-research/sca-and-sbom.md) ve [RES-010 AI ve NLP](docs/01-domain-research/ai-and-nlp-fundamentals.md).

## Dokümantasyon

- [Proje tanımlama belgesi](docs/00-project-management/project-charter.md)
- [Yol haritası](docs/00-project-management/roadmap.md)
- [PLAN-001 sabit yol haritası referansı](docs/00-project-management/PLAN-001-roadmap-baseline.md)
- [İlerleme günlüğü](docs/00-project-management/progress-log.md)
- [Devir belgesi](docs/00-project-management/handover.md)
- [Ortam raporu](docs/00-project-management/environment-report.md)
- [Doküman envanteri](docs/00-project-management/document-register.md)
- [Alan araştırması planı](docs/01-domain-research/research-plan.md)
- [Mimari karar kayıtları](docs/adr/README.md)
- [Doküman şablonu](docs/templates/document-template.md)
- [CR-001 kapsam değişikliği](docs/00-project-management/change-requests/CR-001-ai-integration.md)
- [Teknoloji öğrenme şablonu](docs/templates/technology-study-template.md)

## Çalışma ilkeleri

Dokümantasyon Türkçe; kod, dosya adları ve commit mesajları İngilizcedir. Proje çalışma kuralları [AGENTS.md](AGENTS.md) içinde tanımlanmıştır. Proje lisansı henüz belirlenmediği için bir `LICENSE` dosyası bulunmamaktadır.
