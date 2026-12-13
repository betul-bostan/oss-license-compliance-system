# Proje Çalışma Kuralları

## Proje bağlamı

- Akademik proje adı **Açık Kaynak Lisans Uyumluluk Analiz Sistemi**'dir.
- Amaç, yazılım bağımlılıklarının lisanslarını analiz etmek ve uyumluluk risklerini raporlamaktır.
- MVP; manifest analizi, lisans eşleştirme ve raporlamadır.
- Müfredat odağı **OSS Governance**'dır.
- Teslim çıktıları çalışan uygulama, profesyonel proje dokümanı ve 10–15 dakikalık sunumdur.

## Genel kurallar

- Dokümantasyon dili Türkçe; kod, dosya adları ve commit mesajları İngilizce olacaktır.
- Her göreve başlamadan önce `AGENTS.md`, `docs/00-project-management/roadmap.md`, `docs/00-project-management/progress-log.md` ve `docs/00-project-management/handover.md` okunacaktır.
- Yalnızca verilen görevin kapsamındaki değişiklikler yapılacaktır.
- Araştırma, gereksinim, tasarım, uygulama ve test aşamaları birbirinden ayrılacaktır.
- Gereksinimler, modüller, testler, riskler ve mimari kararlar benzersiz kimliklerle izlenecektir.
- Her teknik modül için amaç, girdi, çıktı, ön koşul, yöntem, hata durumları ve doğrulama kriterleri belgelenecektir.
- Kaynaklar, akademik bilgiler ve test sonuçları uydurulmayacaktır.
- Doğrulanmamış bilgiler açıkça belirtilecektir.
- Önemli teknik kararlar ADR olarak kayıt altına alınacaktır.
- Lisans analizi ile kurum politikası değerlendirmesi birbirinden ayrılacaktır.
- Lisans değerlendirmeleri kesin hukuki görüş olarak sunulmayacaktır.
- Tamamlanan her görev sonrasında `progress-log.md` ve `handover.md` güncellenecektir.
- Doküman sürümleri ve durumları güncel tutulacaktır.
- Kullanıcının mevcut değişiklikleri izinsiz silinmeyecektir.
- Gizli bilgiler, tokenlar, API anahtarları ve kişisel bilgiler repository'ye gönderilmeyecektir.
- Force push ve yıkıcı Git işlemleri yapılmayacaktır.

## Git çalışma politikası

- Her görev öncesinde `git status` ile mevcut durum kontrol edilecektir.
- Her anlamlı ve doğrulanmış görev sonunda değişiklikler incelenecektir.
- Yalnızca ilgili görev kapsamındaki dosyalar stage edilecektir.
- Conventional Commits yaklaşımına uygun İngilizce commit mesajları kullanılacaktır.
- Doğrulanmış görevler commit edilecek ve GitHub'a push edilecektir.
- Görevle ilgili doğrulanmış değişikliklerin `origin/main` adresine normal push edilmesine kullanıcı izin vermiştir.
- İlgisiz kullanıcı değişiklikleri commit edilmeyecektir.
- Uzak branch ile çakışma varsa zorlayıcı işlem yapılmayacak, durum raporlanacaktır.
- Push başarısız olursa başarılı olarak raporlanmayacaktır.
- Ağ veya çalışma ortamı izinleri gerekiyorsa uygun onay istenecektir.
- Her görev sonunda commit hash ve push sonucu raporlanacaktır.
