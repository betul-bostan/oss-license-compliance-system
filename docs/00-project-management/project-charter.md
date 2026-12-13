# Proje Tanımlama Belgesi

| Alan | Değer |
|---|---|
| Doküman kimliği | PM-CHR-001 |
| Sürüm | 0.1.0 |
| Durum | Başlangıç taslağı |
| Oluşturulma / güncellenme tarihi | 2026-12-13 |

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

MVP; bağımlılık bildirimi içeren bir manifestin alınması, bağımlılık lisans bilgilerinin eşleştirilmesi ve teknik risk bulgularının raporlanmasıyla sınırlıdır. Desteklenecek manifest türleri, lisans veri kaynakları, risk sınıflandırması, kullanıcı rolleri ve dağıtım biçimi gereksinim ve araştırma aşamalarında kararlaştırılacaktır.

## Kapsam dışı veya sınırlandırılmış konular

- Kesin hukuki görüş sunmak kapsam dışıdır.
- Lisans tespiti ile kuruma özgü politika değerlendirmesi ayrı sorumluluklardır.
- Teknoloji yığını, framework, veri tabanı ve barındırma yaklaşımı henüz seçilmemiştir.

## Paydaşlar

- Proje öğrencisi / geliştirici
- Ders öğretim elemanı
- Akademik değerlendirme sürecindeki kullanıcılar

Ek paydaşlar gereksinim analizi sırasında doğrulanacaktır.

## Başarı ölçütleri

- Onaylanan MVP işlevlerinin izlenebilir gereksinimlere göre çalışması
- Test sonuçlarının gerçek kanıtlarla raporlanması
- Teknik kararların ve proje ilerlemesinin repository içinde izlenebilmesi
- Teslim dokümanı ve sunumun akademik beklentileri karşılaması

## Başlangıç riskleri

| Risk kimliği | Risk | Yaklaşım |
|---|---|---|
| RSK-001 | Lisans verilerinin eksik veya çelişkili olması | Kaynak güvenilirliği ve belirsizlik gösterimi araştırılacak |
| RSK-002 | Teknik analizin hukuki görüş olarak yorumlanması | Arayüz ve belgelerde açık sınırlılık bildirimi kullanılacak |
| RSK-003 | MVP kapsamının zaman içinde genişlemesi | Gereksinim taban çizgisi ve değişiklik takibi uygulanacak |

## Henüz kesinleşmemiş kararlar

Teknoloji yığını, desteklenecek ekosistemler ve manifestler, veri kaynakları, lisans uyumluluk modeli, kurum politikası modeli, kullanıcı deneyimi ve dağıtım stratejisi değerlendirme aşamasındadır.

## Onay ve değişiklik yönetimi

Bu belge başlangıç taslağıdır. Kapsam ve başarı ölçütleri gereksinim çalışmalarıyla ayrıntılandırılacak; önemli kararlar ADR olarak kaydedilecektir.

## Değişiklik geçmişi

| Sürüm | Tarih | Açıklama |
|---|---|---|
| 0.1.0 | 2026-12-13 | Başlangıç taslağı oluşturuldu |
