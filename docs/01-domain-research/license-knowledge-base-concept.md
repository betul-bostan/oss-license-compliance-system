# Kavramsal Lisans Bilgi Tabanı

| Alan | Değer |
|---|---|
| Doküman kimliği | RES-KB-003 |
| Başlık | Kavramsal Lisans Bilgi Tabanı |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-13 |
| Güncellenme tarihi | 2026-12-13 |

## Amaç ve kapsam

Lisans hükümlerini eylem, koşul, kapsam ve metin dayanağıyla birlikte temsil edecek kavramsal bir taslak oluşturmak. Mimari ve veri tabanı kararları ileride değerlendirilecektir.

## Girdiler ve yöntem

[RES-003](license-taxonomy.md), [özellik matrisi](license-comparison-matrix.md) ve [RES-002 sürüm ve istisna incelemesi](gnu-fsf-linux.md). Veri sözlüğü, bir lisansa ait genel özelliği belirli bir paket sürümündeki lisans kanıtından ayırır.

## Bulgular ve teknik açıklama

| Alan | Amaç | Kavramsal veri tipi | Örnek | Kaynak | Sınırlılık |
|---|---|---|---|---|---|
| `license_id` | Kanonik lisans tanımlayıcısı | Metin | MPL-2.0 | SRC-022 | Tek lisansı tanımlar. AND, OR ve WITH bir ifadeye aittir. |
| `license_name` | Okunabilir başlık | Metin | Mozilla Public License | SRC-022 ve lisans başlığı | Ham bildirimin yerine geçmez. |
| `family` | Analitik sınıf | Etiket kümesi | Weak copyleft | RES-003 | Aileler örtüşebilir. Risk ölçüsü değildir. |
| `version` | Lisans metni sürümü | Metin veya boş | 2.0 | Lisans başlığı | Numarasız lisanslarda boş. Alıcının sürüm seçeneği ifade düzeyinde taşınır. |
| `osi_approved` | OSI onay kaydı | Evet / Hayır / Belirsiz | Evet | SRC-025, SRC-022 | Metne göre doğrulanır. Kurum onayını temsil etmez. |
| `permissions` | İzin verilen eylemler | Koşullu kayıt listesi | Çalıştırma, dağıtım şartlı | SRC-033 §2–3 | İzin kapsamı kaynak ve biçimle sınırlı olabilir. |
| `obligations` | Yapılması gereken eylemler | Koşullu kayıt listesi | İkili dağıtımda kaynak erişimi | SRC-033 §3.2 | Tetikleyici, kapsam ve alıcı ile birlikte okunur. |
| `restrictions` | Açık kısıtlamalar | Koşullu kayıt listesi | İkili şartlar kaynak haklarını sınırlayamaz | SRC-033 §3.2(b) | Metindeki sessizlik ayrı durumdur. |
| `patent_grant` | Açık izin, kapsam, sona erme | Durum ve hüküm listesi | Katkıyla sınırlı, belirli davada sona erme | SRC-033 §§2.1, 5.2 | Üçüncü taraf patentleri ve somut uyuşmazlık ayrı araştırılır. |
| `copyleft_scope` | Yükümlülüğün iliştiği sınır | Kapsam ve niteleyiciler | Kapsanan dosya | SRC-033 §§1, 3 | Kapsamın somut bileşene uygulanması ayrıca incelenir. |
| `trigger_conditions` | Hükmü etkinleştiren olgular | Birleşebilir koşul listesi | Dağıtım ve çalıştırılabilir biçim | SRC-033 §3.2 | Bilinmeyen olgu yanlış veya yerine getirilmiş sayılmaz. |
| `source_reference` | Metnin doğrulanabilir kökeni | Kaynak kimliği, URL, sürüm ve erişim kaydı | SRC-033, MPL 2.0 | RES-003 kaynakça | Yönlendirme ve yayımlanan metin değişebilir. |
| `clause_reference` | İddianın lisans içindeki dayanağı | Madde veya paragraf listesi | §3.2(a) | Lisans metni | Numarasız metinlerde paragraf tanımı kullanılır. |
| `review_status` | Özellik kaydının gözden geçirme durumu | Durum etiketi | İncelemeye hazır | Araştırma iş akışı | Hukuki veya kurumsal onay farklı kararlardır. |

`GPL-2.0-only` bir lisans kimliğidir. `GPL-2.0-only WITH Linux-syscall-note` bir lisans ifadesidir. İlgili paket sürümünde bu terimin görüldüğü dosya, satır ve ham bildirim bileşene özgü kanıttır. Her izin, yükümlülük veya kısıt kaydının kendi koşulu ve madde dayanağı olabilir. Birleşik koşullar birlikte sınanır. Bilinmeyen girdi manuel inceleme doğurabilir.

### Beş örnek kayıt

Tüm örnekler için OSI onayı evet (SRC-025, SRC-022), gözden geçirme durumu incelemeye hazır. Kimlik, ad, sürüm ve aile ana belgedeki aynı kimlikli kayda bağlıdır.

| Kimlik / ad / sürüm / aile | İzin | Yükümlülük ve tetikleyici | Kısıt / patent | Copyleft kapsamı | Kaynak ve madde |
|---|---|---|---|---|---|
| MIT / The MIT License / — / Permissive | Kullanım, değişiklik, alt lisanslama | Kopya veya önemli kısımda telif ve izin bildirimi | Açık patent hükmü bulunmuyor | Uygulanamaz | SRC-026 izin ve ret paragrafları |
| Apache-2.0 / Apache License / 2.0 / Permissive | Kaynak ve ikili dağıtım, alt lisanslama | Dağıtımda lisans kopyası, değişen dosyada bildirim. Mevcut NOTICE ve türev dağıtımı birlikteyse ilgili atıflar | §3 kapsamlı patent izni ve dava tetikleyicisi. §6 sınırlı marka kullanımı | Uygulanamaz | SRC-027 §§2–4, 6 |
| MPL-2.0 / Mozilla Public License / 2.0 / Weak copyleft | Kapsam dahilinde kullanım, değişiklik ve ikili alt lisanslama | İkili dağıtımda kapsanan kaynak ve edinim bilgisi | İkili şartlar kaynak haklarını daraltamaz. Katkıcı patent izni ve dava hükmü | Kapsanan dosya | SRC-033 §§1, 2.1, 3.2, 5.2 |
| GPL-3.0-only / GNU General Public License / 3.0 / Strong copyleft | Çalıştırma, değişiklik ve şartlı iletim | Kapsanan ikili iletiminde karşılık gelen kaynak. Belirli User Product durumunda kurulum bilgisi | §10 ek kısıt ve patent davası sınırlamaları. §11 katkıcı patent izni | Kapsanan çalışma | SRC-037 §§2, 5–6, 8, 10–11 |
| AGPL-3.0-only / GNU Affero General Public License / 3.0 / Network copyleft | Çalıştırma, değişiklik ve şartlı iletim | İletim şartları. Değiştirilmiş sürümle uzaktan ağ etkileşiminde ilgili kullanıcılara ücretsiz kaynak edinme imkânı | §10 ek kısıt ve patent davası sınırlamaları. §11 katkıcı patent izni | Kapsanan çalışma ve §13 tetikleyicisi | SRC-020 §§2, 5–6, 8, 10–11, 13 |

### Kavramsal akış

```mermaid
flowchart TD
    D["Lisans tespiti"] --> E["Bileşen, ham bildirim ve kanıt"]
    E --> T["Teknik uyumluluk değerlendirmesi"]
    K["Lisans özellikleri bilgi tabanı"] --> T
    S["Kullanım ve dağıtım senaryosu"] --> T
    T --> P["Kurum politikası kararı"]
    T --> R["Gerekçeli rapor"]
    P --> R
```

## Çıktılar ve ilgili gereksinimler ve kararlar

Veri sözlüğü ve örnekler Aday-01, Aday-06, Aday-08, Aday-09, Aday-10 ve Aday-11 için tasarım girdisidir. Diyagram kavramsal sorumlulukları gösterir.

## Doğrulama kriterleri

On dört alan amaç, tip, örnek, kaynak ve sınırlılık içerir. Beş kayıt matrise izlenir. Akış, teknik bulgularla kurum kararını bağımsız girdiler olarak rapora taşır.

## Sınırlılıklar

Örnekler üretime yönelik politika, uygulama veya veri tabanı şeması olarak kullanılmadan önce senaryolar, belirsizlik durumları ve doğrulama yöntemleri tasarlanmalıdır.

## Kaynakça

[RES-003 kaynakça ve erişim kayıtları](license-taxonomy.md#kaynakça).

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Görev |
|---|---|---|---|
| 0.1 | 2026-12-13 | Kavramsal taslak incelemeye sunuldu. | RES-003 |
