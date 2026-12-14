# Kavramsal Bağımlılık Analizi

| Alan | Değer |
|---|---|
| Doküman kimliği | RES-DEP-007 |
| Başlık | Kavramsal Bağımlılık Analizi |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-14 |
| Güncellenme tarihi | 2026-12-14 |

## Amaç ve kapsam

Bir bağımlılık talebinin çözülmüş pakete ve lisans kanıtına nasıl bağlanacağını göstermek. Girdi dosyalarını okuyabilen kavramsal bir süreç tarif edilir.

## Girdiler ve yöntem

[RES-007 kaynakçası](sca-and-sbom.md#kaynakça). Manifest, varsa eşleşen desteklenen lockfile, hedef ortam/SDK, bağımlılık grubu, mevcut paket meta verisi ve sürüme bağlı lisans dosyaları analiz girdisidir. Paket adı, sürüm ve kaynak birlikte çözülür. Kurulum veya derleme betiği çalıştırılması bu statik yaklaşımın ön koşulu değildir.

## Bulgular ve teknik açıklama

### Temsili bağımlılık grafı

Kurgusal manifest kökün kütüphane A için `^1.0.0`, B için `^2.0.0` istediğini bildirir. Temsili npm benzeri kilit verisinde A ve B, çekirdeğin farklı sürümlerini kullanır. Adı aynı olan iki düğüm birleşmez.

```mermaid
flowchart TD
    R["uygulama"] --> A["kutuphane-a 1.2.0"]
    R --> B["kutuphane-b 2.1.0"]
    A --> C["cekirdek 1.4.0"]
    B --> D["cekirdek 2.0.0"]
```

A ve B doğrudan, çekirdek sürümleri dolaylıdır. Kenarın yönü kullanan paketten ihtiyaç duyulan pakete doğrudur. Bu topoloji paket kaynağı, kurulum konumu ve ortam bilgisiyle anlam kazanır (SRC-059, SRC-060, SRC-065).

| Adım | Girdi | Çıktı ve kontrol |
|---|---|---|
| Talebi oku | Manifest ve ekosistem profili | Ham kısıt, grup, kaynak ve dosya konumu. |
| Kapsamı bağla | Lockfile, manifest, araç biçimi ve hedef ortam | Çözülmüş ad/sürüm/kaynak, kapsam, format ve uyuşmazlık tanısı. |
| Grafı kaydet | Doğrudan bildirimler ve kanıtlı ilişkiler | Kök ve paket düğümleriyle yönlü kenarlar. Bir üst paket belirlenemiyorsa kenar üretilmez. |
| Lisansı incele | Sürüme ait paket meta verisi ve dosyalar | Ham ve normalize ifade, belge konumu, yöntem, çelişki veya belirsizlik. |
| Raporla | Düğümler, kenarlar, lisans kanıtı ve eksikler | Kısmi veya tamamlanmış analiz raporu. Karşılaştırma kapsamı ve inceleme gerektiren öğeler görünür kalır. |

### Hata ve eksik veri senaryoları

| Durum | Beklenen kavramsal sonuç |
|---|---|
| Lockfile yok, manifestte sürüm aralığı var | Aralığı sakla, kesin sürüm ve transitif grafı çözülmemiş göster. |
| Manifest ve kilit uyuşmuyor veya biçim sürümü desteklenmiyor | Kapsam hatasını raporla. Eski veya okunamayan kilitten kesin karar üretme. |
| Python marker veya pub SDK bağlamı bilinmiyor | Ortama bağlı kayıtları koşullu tut. Tek bir kurulum kataloğu çıkarma. |
| Registry çevrimdışı veya git/path kaynağı yerelde yok | Mevcut kanıtı koru. Eksik sürüm veya artefaktı kaydet. |
| Paket bildirimi ve LICENSE çelişiyor | Ham kaynakları, sürüm ve kapsamı koru. Manuel inceleme gerekiyor. |
| Liste var fakat kenarlar yetersiz | Bileşen listesini kısmi olarak ver. Her paketi köke bağlama. |
| Aynı ad iki sürümde veya graf döngü içeriyor | Kimlikleri ayır. Ziyaret edilen düğüm ve kenarları izleyerek biten bir dolaşım bekle. |

## Çıktılar ve ilgili gereksinimler ve kararlar

Graf, girdi/çıktı sözleşmesi ve hata örnekleri Aday-01, Aday-04, Aday-05, Aday-09 ve Aday-11’e tasarım girdisi sağlar.

## Doğrulama kriterleri

Girdi formatı ve sürümü, düğüm kimliği, kenar kaynağı, eksik graf ve kanıt çelişkisi izlenebilmelidir. Örnek hata senaryoları gelecekte uygulanacak kontrollerdir.

## Sınırlılıklar

Graf ve paketler kurgusaldır. Çözümleyici, tarayıcı ve graf dolaşımı bu araştırma kapsamında uygulanmadı.

## Kaynakça

[RES-007 kaynak ve erişim kayıtları](sca-and-sbom.md#kaynakça).

## Değişiklik geçmişi

| Sürüm | Tarih | Açıklama | Görev |
|---|---|---|---|
| 0.1 | 2026-12-14 | İlk araştırma çıktısı incelemeye sunuldu. | RES-007 |
