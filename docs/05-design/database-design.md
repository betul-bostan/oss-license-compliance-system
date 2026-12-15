# SQLite veri tabanı tasarımı

| Alan | Değer |
|---|---|
| Doküman kimliği | DES-004 |
| Başlık | SQLite veri tabanı tasarımı |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

## Amaç

Bir analizin girdi kapsamını, paket ve lisans kanıtını, ayrı kararlarını ve AI açıklamasının dayanağını geçmişten yeniden okunabilir kılmak.

## Kapsam

SQLite ilişkisel modeli, veri tipleri, ilişkiler, indeksler ve işlem sınırları. Saklama süresi, erişim politikası ve fiziksel kurulum ayrıntıları açık kalır.

## Girdiler

[SRS](../03-requirements/software-requirements-specification.md), [katman ve modüller](../04-architecture/modular-layered-architecture.md), [ADR-002](../adr/ADR-002-software-technology-stack.md) ve [ADR-003](../adr/ADR-003-ai-and-rag-approach.md).

## Yöntem

Çekirdek analiz anlık görüntüsü, sürümlü bilgi tabanı ve açıklama denemesi için ayrı yazma sınırları tanımlandı. Alan, anahtar ve tanım ayrıntıları [veri sözlüğünde](data-dictionary.md) tutulur.

## Bulgular veya teknik açıklama

### DB-01 — İlişkiler ve tablo sorumlulukları

```mermaid
erDiagram
    projects ||--o{ analyses : gruplar
    analyses ||--o{ dependencies : icerir
    analyses ||--o{ dependency_edges : gozlemler
    dependencies o|--o{ dependency_edges : kaynak
    dependencies o|--o{ dependency_edges : hedef
    dependencies ||--o{ license_evidence : sahip
    license_entries ||--|{ license_sections : surumlu_madde
    dependencies ||--o| compatibility_results : teknik_sonuc
    compatibility_results ||--|| policy_decisions : ayri_kurum_karari
    analyses ||--o{ ai_attempts : aciklama_denemesi
    ai_attempts ||--o{ ai_citations : dogrulanmis_atif
    license_sections ||--o{ ai_citations : resmî_dayanak
    analyses ||--|| reports : rapor
```

| Tablo | Bir kaydın anlamı | Sahiplik |
|---|---|---|
| `projects` | Kurulumda kullanılan çalışma bağlamı. MVP tek varsayılan proje kullanır. | MOD-013 |
| `analyses` | Kapsam, bağlam, sürümler, dosya durumları ve inceleme gerekçelerinin anlık görüntüsü | MOD-003 / MOD-013 |
| `dependencies` | Kilitte bir paket konumu veya manifest-only doğrudan bildirim düğümü | MOD-004 / MOD-013 |
| `dependency_edges` | Doğrulanmış, yalnız beyan edilmiş veya çözülememiş tek ilişki gözlemi | MOD-004 / MOD-013 |
| `license_evidence` | Bir paketin tek kaynaktan alınmış, izinli ham lisans beyanı ve normalizasyon sonucu | MOD-005 / MOD-013 |
| `license_entries` | Sürüm sabitli bilgi tabanında bir lisans veya istisna kimliği | MOD-008 |
| `license_sections` | Adresi, bütünlüğü ve madde kimliğiyle sabitlenmiş belge pasajı | MOD-008 |
| `compatibility_results` | Paketin analiz bağlamındaki teknik özeti ve yükümlülükleri | MOD-006 / MOD-013 |
| `policy_decisions` | İlgili teknik sonuçtan ayrı değerlendirilmiş kurum politikası kaydı | MOD-007 / MOD-013 |
| `ai_attempts` | Bir açıklama isteğinin durumu, sağlayıcı/model, denetim ve varsa tüketim kaydı | MOD-010 / MOD-013 |
| `ai_citations` | Kabul edilen açıklamanın bir iddiasını doğrulanmış maddeye bağlayan kayıt | MOD-010 / MOD-013 |
| `reports` | Bir çekirdek analiz için kalıcı rapor kimliği ve görünüm sürümü | MOD-012 / MOD-013 |

Her bağımlılık için çekirdek işlem tamamlandığında bir teknik sonuç ve bir kurum kararı üretilir. Teknik sonuç için yeterli dayanak yoksa `UNKNOWN` kaydedilir. Politika geçerli bir yasakla `DENY` verebilir, güvenli karar için gerekli dayanak eksikse `REVIEW` verir. Teknik sonuç tek görünüm kaydı olarak saklanır. İfade dalları, yön, tetikleyici, kaynak ve ifa durumu yapılandırılmış ayrıntılardır. Rapor satırı analize işaret eder. Kanıt ve kararlar kopyalanmadan kayıt anındaki satırlardan okunur. Ayrı AI durumu rapora okunurken eklenir.

### DB-02 — Anahtarlar, kısıtlar ve indeksler

- Her bağlantıda FK denetimi etkinleştirilir. Kenarın kaynak/hedef FK’si `(analysis_id, dependency_id)` bileşimiyle aynı analize bağlanır. `NULL` kaynak kökü, `NULL` hedef çözülemeyen gözlemi temsil eder. Kenar durumu hedefin null olup olamayacağını belirler.
- Paket anahtarında `UNIQUE (analysis_id, node_key)` kullanılır. Kilitli düğümün konumu ve manifest bildirim düğümünün adı farklı ad alanlarında bulunur. Aynı adın farklı konumları birleşmez. Kenar tekrarı için iki kısmi benzersiz indeks kullanılır. Kök için `(analysis_id, requested_name, kind)`, diğerleri için `(analysis_id, parent_dependency_id, requested_name, kind)`. Birden fazla bildirim türü aynı hedefe gidebilir.
- Lisans veri seti, kimlik ve belge sürümü için benzersiz anahtar tanımlanır. Madde kimliği lisans kaydı içinde benzersizdir. Resmî metin veya bütünlük bilgisi değişirse yeni veri seti sürümü eklenir. Kural dayanağı ve AI atfı eski sürüme bağlı kalır.
- Analiz, rapor ve deneme kimlikleri dış sözleşmede opak metindir. Analiz geçmişi için `(project_id, created_at DESC, id DESC)`. Kanıt için `(dependency_id, observed_at, id)`. Kenarın hedef FK sorgusu için `(analysis_id, target_dependency_id)`. AI denemesi için `(analysis_id, requested_at DESC, id DESC)` ve bütçe okuması için `(currency, requested_at, status)`. Tekillik kısıtlarının desteklediği aramalar için ek indeks oluşturulmaz.
- Etiketler, sözlükteki aralıklara göre `CHECK` ile sınırlandırılır. JSON alanları sabit alt şemalarıyla yazmadan önce denetlenir. Teknik ve politika dayanak JSON’undaki kimliklerin ilgili analize ve sürüme ait olmasını uygulama aynı işlem içinde denetler. AI atıflarında fiziksel FK kullanılır. Kural ve politika paketleri sürümlü yapılandırma girdileridir. Karar satırı uygulanan kural kimliğini, gerekçesini ve sürümünü saklar.

### DB-03 — İşlem ve hata sınırları

1. Sürümlü, doğrulanmış bilgi tabanı kaydı ile gerekli maddeleri birlikte ekle. Tarihî analizde kullanılan pasajları değiştirme. Referanslı satırların tekil silinmesi engellenir. Yetkili toplu saklama/temizleme politikası ayrıca belirlenecektir.
2. Girdi çözümleme, izinli metadata okuma ve deterministik karar üretimini yazma işlemi dışında yap. Aynı kısa işlemde analiz, paket, kenar, kanıt, teknik karar, politika ve rapor kayıtlarını yaz. İşlem tamamlanmadan API kimlik döndürmez. Yazma hatasında geri al. Geçerli fakat birbiriyle uyumsuz iki girdi için birleşik envanter kaydetme. Dosya durumları ve uyuşmazlık kaydı içeren `INPUT_CONFLICT` raporu üret.
3. AI sağlayıcı çağrısından önce kısa yazma işlemiyle bütçe kontrolünü ve izinli denemenin rezervasyonunu atomik yap. Kota ve maliyet hesaplarını aynı para birimi ve onaylı dönem içinde karşılaştır. Ağ beklemesini bu işlem dışında yap. Parasal kayıtlar tam sayı mikro birimle tutulur. Sonuç biliniyorsa rezervasyon gerçekleşen tutara bağlanır. Tüketim belirsizken rezervasyon kapatılana dek kullanılabilir bütçeden düşer. Veri tabanı hatasında dış çağrı açılmaz.
4. Denemenin son durumunu ayrı işlemde kaydet. Yalnız şema ve iddia/atıf denetimlerini geçen `SUCCEEDED` denemesinin metni ve atıfları aynı işlemde yazılır. Kesinti veya ret, güvenli gerekçe koduyla saklanır. Çekirdek analiz satırlarına yazma yetkisi verilmez. Başarı/atıf işlemi geri alınırsa açıklama yayımlanmaz. Çekirdek rapor erişilebilir kalır.

Ham yükleme ve ham AI yanıtı saklanmaz. İzinli ham lisans beyanları ile sürüm belirteçleri kanıt olarak tutulur. İç adres veya gizli bilgi içeriyorsa değer saklanmadan redaksiyon nedeni kaydedilir. Geçmiş ve AI logları güvenli neden kodlarını kullanır. Yapılandırılmış sırlar veritabanı dışında kalır.

## Çıktılar

12 tablo, bir ER görünümü, üç tasarım başlığı (DB-01–DB-03) ve uygulanacak işlem sınırları. Alan düzeyi sözleşme [veri sözlüğünde](data-dictionary.md).

## İlgili gereksinimler ve kararlar

FR-015, FR-019, FR-021–FR-039, NFR-003, NFR-011–NFR-015 ve AI-R-005–AI-R-014 için [RTM ilişkileri](../03-requirements/requirements-traceability-matrix.md#ayrıntılı-tasarım--des-004des-006).

## Doğrulama kriterleri

Aynı analizde tutarsız kenar, tekrarlı paket konumu, kopuk atıf ve kısmi çekirdek yazımı engellenebilir olmalı. AI kayıt hatası çekirdek rapora erişimi etkilememeli. Geçmiş, veri ve kural sürümünün değişmesinden etkilenmemeli.

## Sınırlılıklar

SQLite hedef sürümü ve işlem davranışı ortamda test edilmedi. Saklama süresi ve çoklu kullanıcı erişim politikası açık. Proje bazlı yönetim arayüzü eklenmedi. ER kaynağı görsel olarak doğrulanmadı.

## Kaynakça

[Veri sözlüğü](data-dictionary.md), [REST sözleşmesi](api-design.md), [npm analiz algoritması](manifest-dependency-analysis-design.md), [kabul kriterleri](../03-requirements/acceptance-criteria.md).

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Yazar / görev |
|---|---|---|---|
| 0.1 | 2026-12-15 | İlk tasarım incelemeye sunuldu. | DES-004 |
