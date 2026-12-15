# Proje Tanımlama Belgesi

| Alan | Değer |
|---|---|
| Doküman kimliği | PM-CHR-001 |
| Sürüm | 0.1.5 |
| Durum | Başlangıç taslağı |
| Oluşturulma tarihi | 2026-12-13 |
| Güncellenme tarihi | 2026-12-15 |

## Amaç

Projenin doğrulanmış akademik çerçevesini, başlangıç kapsamını, teslim çıktılarını ve henüz karara bağlanmamış konuları tanımlamak.

## Kesin proje bilgileri

- **Akademik ad:** Açık Kaynak Lisans Uyumluluk Analiz Sistemi
- **Ders:** Yazılım Mühendisliği
- **Amaç:** Yazılım bağımlılıklarının lisanslarını analiz etmek ve uyumluluk risklerini raporlamak
- **MVP:** Manifest analizi, lisans eşleştirme ve raporlama
- **Müfredat odağı:** OSS Governance
- **Teslim çıktıları:** Çalışan uygulama, profesyonel proje dokümantasyonu ve 10–15 dakikalık sunum
- **Repository:** `https://github.com/betul-bostan/oss-license-compliance-system`

## Başlangıç kapsamı

Başlangıç MVP çekirdeği, bağımlılık bildirimi içeren bir manifestin alınması, lisans bilgilerinin eşleştirilmesi ve teknik risk bulgularının raporlanmasıdır. [CR-001](change-requests/CR-001-ai-integration.md) ile akademik teslim kapsamına yapay zekâ entegrasyonu eklendi. Entegrasyonun MVP’deki yeri, işlevi ve kabul ölçütleri araştırma, yapılabilirlik ve gereksinim aşamalarında belirlenecek. Desteklenecek manifest türleri, lisans veri kaynakları, risk sınıflandırması, kullanıcı rolleri ve dağıtım biçimi gereksinim ve araştırma aşamalarında kararlaştırılacaktır.

Kapsam Grup 1, yazılım geliştiricileri birincil kullanıcı olarak önerir. Tek ekosistemli statik çekirdek ve ayrı AI açıklama bileşeni koşullu olarak yapılabilir bulundu. npm yaklaşımı [ADR-001](../adr/ADR-001-manifest-ecosystem.md) kapsamında öneridir. Nihai kapsam onayı SCP-009’a aittir. [Kapsam belgeleri](../03-requirements/README.md).

Kapsam Grup 2’de [yazılım yığını](../adr/ADR-002-software-technology-stack.md), [AI ve RAG yaklaşımı](../adr/ADR-003-ai-and-rag-approach.md) ve [MVP sınırları](../03-requirements/mvp-scope-definition.md) önerildi.

Kapsam Grup 3, [kapsam taban çizgisini](../03-requirements/scope-and-technology-baseline.md), [risk kaydını](../03-requirements/risk-register.md) ve [başarı hedeflerini](../03-requirements/project-success-criteria.md) birleştirir. Taban çizgisi kullanıcı tarafından onaylandı.

## Kapsam dışı veya sınırlandırılmış konular

- Kesin hukuki görüş sunmak kapsam dışıdır.
- Lisans tespiti ile kuruma özgü politika değerlendirmesi ayrı sorumluluklardır.
- Yazılım taban çizgisi onaylandı. AI kararı API erişimi, maliyet ve model doğrulamasına bağlı. Dağıtım ve işletim planı açıktır.

## Paydaşlar

- Proje öğrencisi / geliştirici
- Ders öğretim elemanı
- Akademik değerlendirme sürecindeki kullanıcılar

Ek paydaşlar gereksinim analizi sırasında doğrulanacaktır.

## Başarı ölçütleri

- Onaylanan MVP işlevlerinin izlenebilir gereksinimlere göre çalışması
- Test sonuçlarının gerçek kanıtlarla raporlanması
- Teknik kararların ve proje ilerlemesinin repository içinde izlenebilmesi
- Uygulamadaki yapay zekâ işlevinin onaylanan senaryoda gösterilmesi ve doğrulanmamış AI çıktılarının lisans kararlarını değiştiremediğinin kanıtlanması
- Sunumda kullanılan bütün teknolojilerin açıklanması ve öğrencinin çalışma mantığını bir örnekle gösterebilmesi

## Başlangıç riskleri

| Risk kimliği | Risk | Yaklaşım |
|---|---|---|
| RSK-001 | Lisans verilerinin eksik veya çelişkili olması | Kaynak güvenilirliği ve belirsizlik gösterimi araştırılacak |
| RSK-002 | Teknik analizin hukuki görüş olarak yorumlanması | Arayüz ve belgelerde açık sınırlılık bildirimi kullanılacak |
| RSK-003 | MVP kapsamının zaman içinde genişlemesi | Gereksinim taban çizgisi ve değişiklik takibi uygulanacak |

## Henüz kesinleşmemiş kararlar

Desteklenen ilk lisans ve kural kümesi, yama sürümleri, dağıtım, veri saklama ve AI işletim koşulları açık kararlardır. AI erişimi, atıf doğruluğu ve Türkçe açıklama kalitesi uygulamalı doğrulama bekliyor.

## Onay ve değişiklik yönetimi

Bu belge başlangıç taslağıdır. Kapsam ve başarı ölçütleri gereksinim çalışmalarıyla ayrıntılandırılacak; önemli kararlar ADR olarak kaydedilecektir.

## Değişiklik geçmişi

| Sürüm | Tarih | Açıklama |
|---|---|---|
| 0.1.0 | 2026-12-13 | Başlangıç taslağı oluşturuldu |
| 0.1.1 | 2026-12-14 | CR-001 akademik beklentileri kapsam ve başarı ölçütlerine eklendi. |
| 0.1.2 | 2026-12-14 | Kapsam Grup 1 belgeleri ve ekosistem önerisi ilişkilendirildi. |
| 0.1.3 | 2026-12-14 | Kapsam Grup 2 yığın, AI ve MVP önerileri ilişkilendirildi. |
| 0.1.4 | 2026-12-15 | Kapsam taban çizgisi, risk ve başarı kayıtları ilişkilendirildi. |
| 0.1.5 | 2026-12-15 | Kapsam onayı ve koşullu AI kararı kaydedildi. |
