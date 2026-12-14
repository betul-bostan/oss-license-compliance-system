# Proje Yol Haritası

| Alan | Değer |
|---|---|
| Doküman kimliği | PM-RMP-001 |
| Sürüm | 0.2.7 |
| Durum | Aktif taslak |
| Güncellenme tarihi | 2026-12-14 |

Durum değerleri: **Planlandı**, **Devam ediyor**, **Tamamlandı**, **Engellendi**. Bir aşama yalnızca tüm tamamlanma kriterleri kanıtlandığında tamamlandı sayılır.

## 00 — Proje çalışma ortamının kurulması

- **Amaç:** İzlenebilir ve güvenli mühendislik çalışma altyapısını kurmak.
- **Girdiler:** Proje başlangıç talimatı, repository ve ENV görevleri.
- **Yapılacak işler:** Ortam doğrulama; çalışma kuralları, doküman yapısı, şablonlar ve Git iş akışını oluşturma.
- **Beklenen çıktılar:** ENV-001 raporu, proje yönetim belgeleri, araştırma planı ve Issue şablonları.
- **Tamamlanma kriterleri:** ENV-001–ENV-006 doğrulanmış; değişiklikler commit ve push edilmiş; yerel/uzak branch eşleşmiş.
- **Mevcut durum:** Tamamlandı — ENV-001–ENV-006 doğrulandı; ana altyapı commit'i push edildi ve yerel/uzak eşleşme doğrulandı.

## 01 — Alan araştırması

- **Amaç:** OSS lisanslama, yönetişim ve AI entegrasyonuna temel olacak alan bilgisini güvenilir kaynaklarla oluşturmak.
- **Girdiler:** `research-plan.md`, resmî belgeler, standartlar, lisans metinleri ve akademik kaynaklar.
- **Yapılacak işler:** [Araştırma planındaki](../01-domain-research/research-plan.md) sırayı izlemek. RES-007 sonrasında RES-010–RES-014, ardından RES-008 ve RES-009 yürütülecek.
- **Beklenen çıktılar:** Kavram sözlüğü, kaynakça ve bütünleşik alan araştırma raporu.
- **Tamamlanma kriterleri:** Araştırma soruları yanıtlanmış, kaynaklar doğrulanmış ve sınırlılıklar belirtilmiş.
- **Mevcut durum:** Devam ediyor. RES-001 sonuç raporu üzerinden incelendi ve geçiş uygun bulundu. RES-001 Mermaid görsel doğrulaması yapılmadı. RES-002 sonuç raporu üzerinden incelendi. RES-003 geçiş kararı paylaşılan sonuç raporunun incelemesine dayanıyor. RES-003 Mermaid görsel doğrulaması yapılmadı. RES-004 sonuç raporu incelendi ve RES-005’e geçiş uygun bulundu. RES-005 geçiş kararı paylaşılan sonuç raporunun incelemesine dayanıyor. RES-005 Mermaid görsel doğrulaması ve ayrıştırıcı testleri yapılmadı. RES-006 incelemeye hazır. RES-007–RES-009 planlandı.

## 02 — Mevcut sistemlerin analizi

- **Amaç:** Benzer SCA, SBOM ve lisans uyumluluk araçlarını karşılaştırmak.
- **Girdiler:** Alan araştırması ve doğrulanmış karşılaştırma ölçütleri.
- **Yapılacak işler:** Araç seçimi, özellik karşılaştırması ve boşluk analizi.
- **Beklenen çıktılar:** Benchmark matrisi ve değerlendirme raporu.
- **Tamamlanma kriterleri:** Seçim yöntemi, kanıtlar ve karşılaştırma sonuçları belgelenmiş.
- **Mevcut durum:** Planlandı.

## 03 — Proje kapsamı ve yapılabilirlik

- **Amaç:** Uygulanabilir MVP sınırlarını ve temel riskleri kesinleştirmek.
- **Girdiler:** Araştırma ve benchmark bulguları, akademik teslim koşulları.
- **Yapılacak işler:** Kapsam, fizibilite, varsayım ve risk analizi. [CR-001](change-requests/CR-001-ai-integration.md) için yapay zekâ kullanım senaryosu, maliyet ve değerlendirme ölçütlerini araştırmak.
- **Beklenen çıktılar:** Onaylanabilir kapsam ve fizibilite raporu.
- **Tamamlanma kriterleri:** Dahil/hariç kapsam, kısıtlar ve risk yanıtları izlenebilir.
- **Mevcut durum:** Planlandı.

## 04 — Gereksinim mühendisliği

- **Amaç:** Sistem davranışını ve kalite beklentilerini test edilebilir gereksinimlere dönüştürmek.
- **Girdiler:** Onaylı kapsam, paydaş beklentileri ve alan modeli.
- **Yapılacak işler:** İşlevsel/işlevsel olmayan gereksinimler, kullanım senaryoları ve izlenebilirlik.
- **Beklenen çıktılar:** Gereksinim belirtimi ve kabul kriterleri.
- **Tamamlanma kriterleri:** Her gereksinim benzersiz kimlikli, açık, doğrulanabilir ve kaynakla ilişkili.
- **Mevcut durum:** Planlandı.

## 05 — Sistem ve yazılım tasarımı

- **Amaç:** Gereksinimleri karşılayan mimari ve ayrıntılı tasarımı oluşturmak.
- **Girdiler:** Onaylı gereksinimler ve kalite hedefleri.
- **Yapılacak işler:** Teknoloji değerlendirmesi, mimari, veri, güvenlik, arayüz ve modül tasarımı. Seçimler kesinleştikçe her teknoloji için [öğrenme belgesi](../templates/technology-study-template.md) hazırlamak.
- **Beklenen çıktılar:** Tasarım belgeleri, diyagramlar ve ADR'ler.
- **Tamamlanma kriterleri:** Tasarım gereksinimlere izlenebilir; önemli ödünleşimler gerekçeli.
- **Mevcut durum:** Planlandı.

## 06 — Analiz motorunun geliştirilmesi

- **Amaç:** Manifest analizi ve lisans eşleştirme çekirdeğini gerçekleştirmek.
- **Girdiler:** Onaylı tasarım, gereksinimler ve test yaklaşımı.
- **Yapılacak işler:** Modülleri geliştirmek, birim testleri ve teknik belgeleri üretmek.
- **Beklenen çıktılar:** Çalışan analiz motoru ve test kanıtları.
- **Tamamlanma kriterleri:** İlgili gereksinim ve testler karşılanmış; hata durumları ele alınmış.
- **Mevcut durum:** Planlandı.

## 07 — Web arayüzünün geliştirilmesi

- **Amaç:** Analiz girdilerini ve sonuçlarını kullanılabilir biçimde sunmak.
- **Girdiler:** Arayüz tasarımı, API sözleşmeleri ve erişilebilirlik hedefleri.
- **Yapılacak işler:** Kullanıcı akışları, giriş doğrulama, sonuç ve hata görünümleri.
- **Beklenen çıktılar:** Çalışan web arayüzü ve arayüz testleri.
- **Tamamlanma kriterleri:** Onaylı kullanım senaryoları ve kalite kriterleri karşılanmış.
- **Mevcut durum:** Planlandı.

## 08 — Sistem entegrasyonu

- **Amaç:** Analiz motoru ile web arayüzünü güvenilir biçimde bütünleştirmek.
- **Girdiler:** Doğrulanmış bileşenler ve entegrasyon sözleşmeleri.
- **Yapılacak işler:** Bileşenleri bağlamak; veri ve hata akışlarını doğrulamak.
- **Beklenen çıktılar:** Entegre sistem ve entegrasyon testleri.
- **Tamamlanma kriterleri:** Uçtan uca temel senaryolar tekrarlanabilir biçimde çalışıyor.
- **Mevcut durum:** Planlandı.

## 09 — Test, doğrulama ve değerlendirme

- **Amaç:** Sistemin gereksinimleri ve akademik hedefleri karşıladığını kanıtlamak.
- **Girdiler:** Entegre sistem, gereksinimler ve test planı.
- **Yapılacak işler:** Sistem, kabul, güvenlik ve kullanılabilirlik kontrolleri. Onaylı AI işlevinin kaynak doğruluğu ve karar bütünlüğüne etkisini değerlendirmek.
- **Beklenen çıktılar:** Test raporları, hata kayıtları ve değerlendirme bulguları.
- **Tamamlanma kriterleri:** Gerçek test kanıtları kaydedilmiş; açık kusurlar ve sınırlılıklar açıklanmış.
- **Mevcut durum:** Planlandı.

## 10 — Final proje dokümanı ve sunum

- **Amaç:** Proje sürecini, ürünü ve bulguları akademik teslim formatında sunmak.
- **Girdiler:** Tüm doğrulanmış proje çıktıları ve kanıtlar.
- **Yapılacak işler:** Final raporu, kullanıcı kılavuzu ve 10–15 dakikalık sunumu hazırlamak. Her kullanılan teknolojinin çalışma mantığını, projedeki görevini ve seçim gerekçesini bir örnekle prova etmek.
- **Beklenen çıktılar:** Profesyonel proje dokümanı, sunum ve çalıştırılabilir uygulama.
- **Tamamlanma kriterleri:** Teslim paketi tutarlı, kaynaklı, prova edilmiş ve öğretim elemanı beklentilerine uygun.
- **Mevcut durum:** Planlandı.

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
