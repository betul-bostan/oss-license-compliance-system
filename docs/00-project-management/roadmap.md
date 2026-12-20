# Proje Yol Haritası

| Alan | Değer |
|---|---|
| Doküman kimliği | PM-RMP-001 |
| Sürüm | 0.2.8 |
| Durum | Geliştirme kapanışı kayıtlı |
| Güncellenme tarihi | 2026-12-20 |

Durum değerleri: **Planlandı**, **Devam ediyor**, **Tamamlandı**, **Engellendi**. Bir aşama yalnızca tüm tamamlanma kriterleri kanıtlandığında tamamlandı sayılır.

## 00 — Proje çalışma ortamının kurulması

- **Amaç:** İzlenebilir ve güvenli mühendislik çalışma altyapısını kurmak.
- **Girdiler:** Proje başlangıç talimatı, repository ve ENV görevleri.
- **Yapılacak işler:** Ortam doğrulama; çalışma kuralları, doküman yapısı, şablonlar ve Git iş akışını oluşturma.
- **Beklenen çıktılar:** ENV-001 raporu, proje yönetim belgeleri, araştırma planı ve Issue şablonları.
- **Tamamlanma kriterleri:** ENV-001–ENV-006 doğrulanmış; değişiklikler commit ve push edilmiş; yerel/uzak branch eşleşmiş.
- **Mevcut durum:** Tamamlandı. ENV-000–006 çalışma ortamı ve Git altyapısı doğrulandı.

## 01 — Alan araştırması

- **Amaç:** OSS lisanslama, yönetişim ve AI entegrasyonuna temel olacak alan bilgisini güvenilir kaynaklarla oluşturmak.
- **Girdiler:** `research-plan.md`, resmî belgeler, standartlar, lisans metinleri ve akademik kaynaklar.
- **Yapılacak işler:** [Araştırma planındaki](../01-domain-research/research-plan.md) sırayı izlemek. RES-007 sonrasında RES-010–RES-014, ardından RES-008 ve RES-009 yürütülecek.
- **Beklenen çıktılar:** Kavram sözlüğü, kaynakça ve bütünleşik alan araştırma raporu.
- **Tamamlanma kriterleri:** Araştırma soruları yanıtlanmış, kaynaklar doğrulanmış ve sınırlılıklar belirtilmiş.
- **Mevcut durum:** Tamamlandı. RES-001–014 araştırma belgeleri teslim edildi. RES-014 uygulama pilotunun sınırları Aşama 09’da kayıtlı.

## 02 — Mevcut sistemlerin analizi

- **Amaç:** Benzer SCA, SBOM ve lisans uyumluluk araçlarını karşılaştırmak.
- **Girdiler:** Alan araştırması ve doğrulanmış karşılaştırma ölçütleri.
- **Yapılacak işler:** Araç seçimi, özellik karşılaştırması ve boşluk analizi.
- **Beklenen çıktılar:** Benchmark matrisi ve değerlendirme raporu.
- **Tamamlanma kriterleri:** Seçim yöntemi, kanıtlar ve karşılaştırma sonuçları belgelenmiş.
- **Mevcut durum:** Tamamlandı. BEN-001–006 belge temelli karşılaştırması kabul edildi.

## 03 — Proje kapsamı ve yapılabilirlik

- **Amaç:** Uygulanabilir MVP sınırlarını ve temel riskleri kesinleştirmek.
- **Girdiler:** Araştırma ve benchmark bulguları, akademik teslim koşulları.
- **Yapılacak işler:** Kapsam, fizibilite, varsayım ve risk analizi. [CR-001](change-requests/CR-001-ai-integration.md) için yapay zekâ kullanım senaryosu, maliyet ve değerlendirme ölçütlerini araştırmak.
- **Beklenen çıktılar:** Onaylanabilir kapsam ve fizibilite raporu.
- **Tamamlanma kriterleri:** Dahil/hariç kapsam, kısıtlar ve risk yanıtları izlenebilir.
- **Mevcut durum:** Tamamlandı. SCP-001–009 kapsamı ve teknoloji taban çizgisi onaylandı. ADR-003 koşullu.

## 04 — Gereksinim mühendisliği

- **Amaç:** Sistem davranışını ve kalite beklentilerini test edilebilir gereksinimlere dönüştürmek.
- **Girdiler:** Onaylı kapsam, paydaş beklentileri ve alan modeli.
- **Yapılacak işler:** İşlevsel/işlevsel olmayan gereksinimler, kullanım senaryoları ve izlenebilirlik.
- **Beklenen çıktılar:** Gereksinim belirtimi ve kabul kriterleri.
- **Tamamlanma kriterleri:** Her gereksinim benzersiz kimlikli, açık, doğrulanabilir ve kaynakla ilişkili.
- **Mevcut durum:** Tamamlandı. REQ-001–009 belge düzeyinde kabul edildi. 68 gereksinim ve 39 kabul kriteri izlenebilir.

## 05 — Sistem ve yazılım tasarımı

- **Amaç:** Gereksinimleri karşılayan mimari ve ayrıntılı tasarımı oluşturmak.
- **Girdiler:** Onaylı gereksinimler ve kalite hedefleri.
- **Yapılacak işler:** Teknoloji değerlendirmesi, mimari, veri, güvenlik, arayüz ve modül tasarımı. Seçimler kesinleştikçe her teknoloji için [öğrenme belgesi](../templates/technology-study-template.md) hazırlamak.
- **Beklenen çıktılar:** Tasarım belgeleri, diyagramlar ve ADR'ler.
- **Tamamlanma kriterleri:** Tasarım gereksinimlere izlenebilir; önemli ödünleşimler gerekçeli.
- **Mevcut durum:** Tamamlandı. DES-001–013 tasarım taban çizgisi belge düzeyinde onaylandı.

## 06 — Analiz motorunun geliştirilmesi

- **Amaç:** Manifest analizi ve lisans eşleştirme çekirdeğini gerçekleştirmek.
- **Girdiler:** Onaylı tasarım, gereksinimler ve test yaklaşımı.
- **Yapılacak işler:** Modülleri geliştirmek, birim testleri ve teknik belgeleri üretmek.
- **Beklenen çıktılar:** Çalışan analiz motoru ve test kanıtları.
- **Tamamlanma kriterleri:** İlgili gereksinim ve testler karşılanmış; hata durumları ele alınmış.
- **Mevcut durum:** Geliştirme teslimi koşullu kabul edildi. DEV-001–015 tamamlandı. Tam ürün kabulü Aşama 09 kanıtlarında açık.

## 07 — Web arayüzünün geliştirilmesi

- **Amaç:** Analiz girdilerini ve sonuçlarını kullanılabilir biçimde sunmak.
- **Girdiler:** Arayüz tasarımı, API sözleşmeleri ve erişilebilirlik hedefleri.
- **Yapılacak işler:** Kullanıcı akışları, giriş doğrulama, sonuç ve hata görünümleri.
- **Beklenen çıktılar:** Çalışan web arayüzü ve arayüz testleri.
- **Tamamlanma kriterleri:** Onaylı kullanım senaryoları ve kalite kriterleri karşılanmış.
- **Mevcut durum:** Geliştirme ve yerel doğrulama kabul edildi. UI-001–010 tamamlandı.

## 08 — Sistem entegrasyonu

- **Amaç:** Analiz motoru ile web arayüzünü güvenilir biçimde bütünleştirmek.
- **Girdiler:** Doğrulanmış bileşenler ve entegrasyon sözleşmeleri.
- **Yapılacak işler:** Bileşenleri bağlamak; veri ve hata akışlarını doğrulamak.
- **Beklenen çıktılar:** Entegre sistem ve entegrasyon testleri.
- **Tamamlanma kriterleri:** Uçtan uca temel senaryolar tekrarlanabilir biçimde çalışıyor.
- **Mevcut durum:** Entegrasyon teslimi kabul edildi. INT-001–009, kayıtlı INT-006 bağlantı kanıtı ve sekiz REST işlemi doğrulandı.

## 09 — Test, doğrulama ve değerlendirme

- **Amaç:** Sistemin gereksinimleri ve akademik hedefleri karşıladığını kanıtlamak.
- **Girdiler:** Entegre sistem, gereksinimler ve test planı.
- **Yapılacak işler:** Sistem, kabul, güvenlik ve kullanılabilirlik kontrolleri. Onaylı AI işlevinin kaynak doğruluğu ve karar bütünlüğüne etkisini değerlendirmek.
- **Beklenen çıktılar:** Test raporları, hata kayıtları ve değerlendirme bulguları.
- **Tamamlanma kriterleri:** Gerçek test kanıtları kaydedilmiş; açık kusurlar ve sınırlılıklar açıklanmış.
- **Mevcut durum:** Test aşaması teslimi kabul edildi. TST-001–012 değerlendirildi. TST-008–009 kısmi, RES-014 tamamlanamadı. Kabul 29/39.

## 10 — Final proje dokümanı ve sunum

- **Amaç:** Proje sürecini, ürünü ve bulguları akademik teslim formatında sunmak.
- **Girdiler:** Tüm doğrulanmış proje çıktıları ve kanıtlar.
- **Yapılacak işler:** Final raporu, kullanıcı kılavuzu ve 10–15 dakikalık sunumu hazırlamak. Her kullanılan teknolojinin çalışma mantığını, projedeki görevini ve seçim gerekçesini bir örnekle prova etmek.
- **Beklenen çıktılar:** Profesyonel proje dokümanı, sunum ve çalıştırılabilir uygulama.
- **Tamamlanma kriterleri:** Teslim paketi tutarlı, kaynaklı, prova edilmiş ve öğretim elemanı beklentilerine uygun.
- **Mevcut durum:** FIN-001–010 geliştirme teslimi kapatıldı. Rapor ve FIN-007–009 kullanıcı tarafından kabul edildi. Canva ve süreli prova açık. Nihai teslim kullanıcı incelemesinde.

## Değişiklik geçmişi

| Sürüm | Tarih | Açıklama |
|---|---|---|
| 0.1.0 | 2026-12-13 | İlk yol haritası oluşturuldu |
| 0.2.0 | 2026-12-13 | Aşama 00 tamamlandı olarak güncellendi |
| 0.2.1 | 2026-12-13 | RES-001 araştırması incelemeye sunuldu. |
| 0.2.2 | 2026-12-13 | RES-002 incelemeye sunuldu. |
| 0.2.3 | 2026-12-13 | RES-003 çıktıları incelemeye sunuldu. |
| 0.2.4 | 2026-12-13 | RES-004 çıktıları incelemeye sunuldu. |
| 0.2.5 | 2026-12-13 | RES-005 çıktıları incelemeye sunuldu. |
| 0.2.6 | 2026-12-13 | RES-006 çıktıları incelemeye sunuldu. |
| 0.2.7 | 2026-12-14 | CR-001 kapsam değişikliği ve öğrenme planı işlendi. |
| 0.2.8 | 2026-12-20 | FIN-010 kapsamında gerçekleşen durumlar güncellendi. |
