# Sürümlü lisans bilgi tabanı tasarımı

| Alan | Değer |
|---|---|
| Doküman kimliği | DES-008 |
| Başlık | Sürümlü lisans bilgi tabanı tasarımı |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

## Amaç

Kural motoru ve metadata tabanlı RAG için aynı resmî lisans maddesini sürümü ve kökeniyle sağlayan ortak okuma sözleşmesini tanımlamak.

## Kapsam

RES-003’teki 12 lisans, ilişkili istisnalar, madde yapısı, bütünlük ve sürüm güncelleme süreci. Veri yükleme bu teslimin kapsamı dışındadır.

## Girdiler

[Lisans sınıflandırması](../01-domain-research/license-taxonomy.md), [madde matrisi](../01-domain-research/license-comparison-matrix.md), [RES-004](../01-domain-research/license-compatibility-matrix.md), [RES-005](../01-domain-research/spdx-and-osi.md) ve [DD-03](data-dictionary.md#dd-03--kanıt-bilgi-tabanı-ve-karar).

## Yöntem

RES-003 ve RES-004 kaynak kimlikleri tekrar kullanılır. Lisans metni, proje özeti ve vaka hükmü ayrı anlam taşır. SQLite sözleşmesindeki `license_entries` ve `license_sections` temel alınır.

## Bulgular veya teknik açıklama

### KB-01 — Sürüm modeli ve içerik kapsamı

| Kayıt | Kimlik ve içerik |
|---|---|
| `license_entries` | `knowledgeVersion + spdxId + documentVersion`. `entry_kind` lisans veya istisnayı ayırır. Sürümü numaralandırılmayan metinlerde belge sürümü, doğrulanmış kaynak anlık görüntüsünü temsil eden değişmez bir etiket alır. Lisans kimliği ile SPDX List sürümü ayrı tutulur. |
| `license_sections` | Üst kayda bağlı kararlı `sectionKey`, UUID `sectionId`, `officialUrl`, `verifiedAt`, SHA-256 ve özgün pasaj. Numarasız metinlerde izin/bildirim/ret paragrafları için yayıma özgü kararlı anahtarlar atanır. |
| Özellikler | `permissions`, `conditions` ve `obligations` ayrı listelerdir. API mevcut dize listelerini döndürür. Uygulanabilirlik ve tetikleyici kural katmanında değerlendirilir. Eksik kapsam, açık izin veya yasak olarak yorumlanmaz. |
| Madde ilişkileri | `cross_refs` aynı bilgi sürümünde UUID ve ilişki türü taşır. Örnek türler `REQUIRES_SECTION`, `EXCEPTION_TEXT`, `INCORPORATES_SECTION`, `SECONDARY_LICENSE_CONDITION`. İlişki dayanak maddesi ve gerekli/bağlamsal niteliği belgeyle doğrulanır. |
| İstisna | Listelenen SPDX istisnası ayrı `EXCEPTION` girdisi ve kendine ait maddeler olarak tutulur. MIT bildirimi, MPL ikincil lisans hükmü veya EPL Ek A gibi lisans içi koşullar kendi lisans maddesi olarak kalır. İstisna kaydının varlığı, bileşene uygulandığını göstermez. |
| Kaynak izi | Yayım hazırlama kaydı kaynak envanteri kimliği ve onaylanan kaynak anlık görüntüsünü madde anahtarına bağlar. Uygulama kaydı resmî URL, sürüm, madde, tarih ve özet taşır. Rehber ve SSS, lisans pasajının yerini almaz. |

Aşağıdaki aday kapsam, mevcut RES-003 setini temel alır. Maddeler referans kapsamını gösterir, yüklenmiş veya doğrulanmış veri anlamına gelmez.

| SPDX kimliği | Belge sürümü | İlk madde sınırları ve dayanak |
|---|---|---|
| MIT | Numarasız kaynak anlık görüntüsü | İzin, telif/izin bildirimi ve ret paragrafları. SRC-026 |
| Apache-2.0 | 2.0 | §§2–4, 6–9. Lisans kopyası ve NOTICE koşulu ayrı. SRC-027 |
| BSD-2-Clause | Numarasız kaynak anlık görüntüsü | Koşul 1–2 ve ret metni. Kaynak ve ikili bildirim ayrı. SRC-029 |
| BSD-3-Clause | Numarasız kaynak anlık görüntüsü | Koşul 1–3 ve ret metni. Tanıtım kısıtı ayrı. SRC-030 |
| ISC | Numarasız kaynak anlık görüntüsü | İzin, bildirim ve ret paragrafları. SRC-031 |
| LGPL-2.1-only | 2.1 | §§1–2, 4–6, 8, 10–12, 15–16. Yeniden bağlama koşulları. SRC-032 |
| LGPL-3.0-only | 3.0 | LGPL §§0–5 ve gerekli GPLv3 maddelerine çapraz bağ. SRC-021 ve SRC-037 |
| MPL-2.0 | 2.0 | §§1, 2, 3, 5–7, 10.4 ve Ek B. Kapsanan dosya ve ikincil lisans yolu. SRC-033 |
| EPL-2.0 | 2.0 | §§1–7 ve Ek A. İkincil lisans için bildirimin kapsamı. SRC-035 |
| GPL-2.0-only | 2.0 | §§0–4, 6–7, 9, 11–12. Dağıtım ve sürüm seçimi ayrı. SRC-036 |
| GPL-3.0-only | 3.0 | §§1–2, 4–8, 10–12, 14–16. Dağıtım ve sürüm seçimi ayrı. SRC-037 |
| AGPL-3.0-only | 3.0 | §§0–2, 4–8, 10–13, 15–16. Ağ etkileşimi tetikleyicisi ayrı. SRC-020 |

`Linux-syscall-note` gibi istisnalar ilk 12 lisans sayısına dahil değildir. Katalogda tanınan istisna, gerekli metin ve ilişki doğrulaması geçerse ayrı aday olabilir. `GPL-2.0-or-later` gibi sürüm seçeneğiyle gelen ifadede seçilen gerçek sürümün belge kaydı kullanılır. Seçeneğin kapsamı araştırma ve bileşen kanıtına dayanır.

### KB-02 — Ortak salt okunur erişim

`KnowledgeReader` giriş anahtarı `{knowledgeVersion, spdxId, documentVersion, sectionKey}`. `knowledgeVersion`, analiz anlık görüntüsünde sabitlenir. Çıktı `{sectionId, entryKind, classification, officialUrl, verifiedAt, integritySha256, passage, permissions, conditions, obligations, crossRefs}` veya gerekçeli `MISSING`, `INTEGRITY_MISMATCH`, `REFERENCE_UNRESOLVED` olur. Bir lisansın maddelerini listeleyen özet okuma aynı sürüm ve kimlikle sınırlıdır. Yakın kimlik, başka sürüm veya güncel web sayfası arka planda ikame edilmez.

- **MOD-006** kural paketindeki kimliklerden dayanak maddesini ve gerekli çapraz ilişkileri getirir. Bulunmayan veya bütünlüğü doğrulanamayan zorunlu dayanak kararın belirsiz kalmasına neden olur. Sonuçta `sourceSectionIds` ile kanıt ve gerekçe bağlanır.
- **MOD-010** yalnız çekirdek kararın işaret ettiği resmî maddeleri ve gerekli doğrulanmış ekleri getirir. Madde sınırı korunur, referans zincirinde ziyaret edilen UUID’ler tekrar edilmez. Bağlam sınırına gerekli madde ve istisna birlikte sığmazsa açıklama isteği açılmaz. AI metni `KnowledgeReader` verisini ve çekirdek kararı değiştiremez.
- **MOD-012** seçilen sürüme ait madde referanslarını raporda `LicenseReference` ile gösterir. Eski karar okunurken yeni kural yürütülmez ve eski madde başka sürümden tamamlanmaz.

### KB-03 — Hazırlama, doğrulama ve güncelleme

1. Aday yayım için sabit SPDX veri sürümünü, doğrulanan resmî adresi, kaynak anlık görüntü referansını, gözlem zamanını ve madde sınırlarını kaydet. REV veya sürüm belirsizse kaydı etkinleştirme.
2. Pasajı sabit çıkarım profiliyle üret, saklanan UTF-8 pasaj baytlarının SHA-256 özetini hesapla. Aynı metin için yeniden hesaplanan özet eşleşmeli. Değişmez aday yayım envanterinde kaynak anlık görüntüsü ve yapılandırılmış özelliklerin revizyonunu da bağla. Özet değişikliği tespit eder. Kaynağın meşruiyeti ve hüküm yorumu ayrıca gözden geçirilir.
3. Kimliğin türünü, tekil anahtarları, doğrulanmış madde sınırını, boş olmayan kaynağı ve ilişki hedeflerinin aynı bilgi sürümünde bulunmasını kontrol et. Zorunlu çapraz ilişkinin döngüsü veya anlamı çözülemiyorsa ilgili paket yayımlanmaz. Ek metin ve bileşen bildirimi arasındaki bağ ayrı kanıt ister.
4. Resmî metindeki değişikliği ve küratörlü özelliklerdeki farkı incele. Başarılı yükleme, yeni bilgi sürümü için tek DB-03 işlemiyle yapılır. Kural paketi yeni kaynak sürümüne karşı doğrulandıktan sonra yeni analizlere açılır. Aksaklıkta etkin önceki sürüm korunur. Yeni sürüm geri alınacaksa önceki sürüme yönlendir. Tarihî analiz veya AI atfı tarafından kullanılan eski satırlar değişmez.
5. Sınama vakaları mevcut AC-015, AC-016, AC-020 ve AC-026’ya bağlıdır. Farklı belge sürümü, bozuk özet, kopuk ilişki ve eksik istisna ayrı gözlenir. Ücretli dağıtım olgusu sınıflandırmayı tek başına değiştirmez.

## Çıktılar

KB-01–KB-03, 12 aday lisans için sürüm/kaynak haritası ve MOD-008 ortak okuma sözleşmesi.

## İlgili gereksinimler ve kararlar

FR-019, FR-020, FR-028, FR-029, AI-R-005–AI-R-009 ve [RTM](../03-requirements/requirements-traceability-matrix.md#ayrıntılı-tasarım--des-007des-009).

## Doğrulama kriterleri

Tam eşleşme ve istisna ilişkileri denetlenebilir olmalı. Yanlış sürüm, bozuk bütünlük ve bilinmeyen kaynak, kural veya RAG bağlamında doğrulanmış dayanak olarak kullanılamamalı.

## Sınırlılıklar

Kaynak kimlikleri mevcut envanterden alınmıştır. Metin toplama, hash üretme, veri yükleme ve canlı erişim doğrulaması yapılmadı. İlk etkin veri paketinin kapsamı ve inceleme sorumlusu açıktır.

## Kaynakça

[Kaynak envanteri](../01-domain-research/references.md), [araştırma bilgi tabanı](../01-domain-research/license-knowledge-base-concept.md), [SQLite tasarımı](database-design.md), [ADR-003](../adr/ADR-003-ai-and-rag-approach.md).

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Yazar / görev |
|---|---|---|---|
| 0.1 | 2026-12-15 | İlk tasarım incelemeye sunuldu. | DES-008 |
