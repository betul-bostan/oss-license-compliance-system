# Proje Devir Belgesi

| Alan | Değer |
|---|---|
| Doküman kimliği | PM-HND-001 |
| Sürüm | 0.1.0 |
| Durum | Aktif |
| Güncellenme tarihi | 2026-12-13 |

## Projenin tanımı ve amacı

**Açık Kaynak Lisans Uyumluluk Analiz Sistemi**, yazılım bağımlılıklarının lisanslarını analiz etmeyi ve uyumluluk risklerini raporlamayı amaçlayan bir Yazılım Mühendisliği akademik projesidir. MVP; manifest analizi, lisans eşleştirme ve raporlamadır. Müfredat odağı OSS Governance'dır.

## Hocanın kesin beklentileri

- Çalışan uygulama
- Profesyonel proje dokümantasyonu
- 10–15 dakikalık sunum

## Repository bilgileri

- Repository: `https://github.com/betul-bostan/oss-license-compliance-system`
- Ana branch: `main`
- Remote: `origin`
- Çalışma politikası: Doğrulanmış görev değişiklikleri normal push ile `origin/main` adresine gönderilir; force push yapılmaz.

## Çalışma kuralları

Tam kurallar kök [AGENTS.md](../../AGENTS.md) dosyasındadır. Özetle: dokümantasyon Türkçe; kod, dosya adları ve commit mesajları İngilizce; aşamalar ve kimlikler izlenebilir; sonuçlar uydurulmaz; lisans analizi hukuki görüş olarak sunulmaz; gizli bilgiler repository'ye eklenmez.

## Tamamlanan görevler

- ENV-000 — Repository ve ilk README'nin varlığı Git geçmişinden doğrulandı.
- ENV-001 — Yerel ortam, Git ve GitHub erişimi doğrulandı.
- ENV-002 — Codex çalışma kuralları oluşturuldu.
- ENV-003 — Dokümantasyon altyapısı oluşturuldu.
- ENV-004 — Proje yönetim altyapısı oluşturuldu.
- ENV-005 — Devir belgesi ve alan araştırması planı oluşturuldu.

ENV-006 dosya, bağlantı, envanter, görev kimliği, gizli bilgi ve diff kontrolleri başarıyla tamamlandı. Commit, push ve yerel/uzak eşleşme adımları tamamlanmadan görev tamamlandı sayılmayacaktır.

## Mevcut aşama

**Aşama 00 — Proje çalışma ortamının kurulması.** ENV-006 commit ve push adımları beklenmektedir. Uygulama kodu yazılmamış, framework/bağımlılık kurulmamış ve alan araştırması yapılmamıştır.

## Henüz kesinleşmemiş kararlar

- Teknoloji yığını ve frameworkler
- Desteklenecek manifest ve paket ekosistemleri
- Lisans/veri kaynakları ve eşleştirme stratejisi
- Uyumluluk ve risk sınıflandırma modeli
- Kuruma özgü politika değerlendirme yaklaşımı
- Veri tabanı, kullanıcı arayüzü ve dağıtım yaklaşımı
- Proje lisansı

## Mevcut dokümanlar

Yönetim belgeleri `docs/00-project-management/`, araştırma planı `docs/01-domain-research/`, gelecek aşamaların amaç dosyaları ilgili numaralı klasörlerde, ADR dizini `docs/adr/` ve doküman şablonu `docs/templates/` altındadır. Tam envanter [document-register.md](document-register.md) dosyasındadır.

## Açık sorunlar

- ENV-006'nın içerik kontrolleri tamamlandı; commit, push ve uzak eşleşme doğrulaması bekleniyor.
- Teknoloji ve kapsam kararları, ilgili araştırma ve gereksinim aşamalarından önce alınmamalıdır.
- Yer tutucu klasörler çıktıların tamamlandığı anlamına gelmez.

## Sonraki görev

ENV-006'yı tamamlamak. Sonrasında kullanıcıdan yeni talimat beklemek; RES-001 araştırmasını kendiliğinden başlatmamak.

## Yeni sohbet açıldığında okunacak dosyalar

1. `AGENTS.md`
2. `docs/00-project-management/roadmap.md`
3. `docs/00-project-management/progress-log.md`
4. `docs/00-project-management/handover.md`
5. Göreve ilişkin plan, gereksinim, tasarım veya ADR belgeleri

Yeni görevden önce `git status` ve uzak branch durumu kontrol edilmelidir.

## Değişiklik geçmişi

| Sürüm | Tarih | Açıklama |
|---|---|---|
| 0.1.0 | 2026-12-13 | İlk devir kaydı oluşturuldu |
