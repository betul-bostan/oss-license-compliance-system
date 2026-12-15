# Türkçe web arayüzü prototip tasarımı

| Alan | Değer |
|---|---|
| Doküman kimliği | DES-012 |
| Başlık | Türkçe web arayüzü prototip tasarımı |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

## Amaç

Geliştiricinin npm dosyası göndermesini, lisans ve kurum kararlarını ayrı incelemesini, açıklama ve geçmişe erişmesini sağlayan ekranları tasarlamak.

## Kapsam

React, TypeScript ve Tailwind CSS ile uygulanacak düşük detaylı Türkçe web prototipi. Mevcut sekiz REST endpoint kullanılır.

## Girdiler

[SRS](../03-requirements/software-requirements-specification.md), [UC-001–UC-008](../03-requirements/use-cases.md), [ADR-002](../adr/ADR-002-software-technology-stack.md), [REST sözleşmesi](api-design.md) ve MOD-001.

## Yöntem

Önce kapsam ve kanıtı, sonra ayrı teknik ve kurum sonuçlarını ve isteğe bağlı AI açıklamasını göster. Wireframe, bileşen ağacı ve durumları belge düzeyinde eşleştir.

## Bulgular veya teknik açıklama

### UI-01 — Navigasyon ve ekran verisi

| Ekran | Kullanıcı işlevi, veri ve endpoint |
|---|---|
| Kontrol paneli | Yeni analiz eylemi ve yakın geçmiş özeti. API-202 `HistoryItem` ve devam imleci. Gösterilen küme son kayıtlarla sınırlıdır. |
| Yeni analiz | Manifest ve kilit dosyasını ayrı gönder. Kullanım bağlamında hedef SPDX, birleşim, dağıtım olguları ve değişiklik durumu. Registry zenginleştirmesi isteğe bağlı. API-201 `CreateAnalysis`, `AnalysisSummary` veya alan/dosya hatası. |
| Analiz özeti | Kapsam, dosya durumları ve eksiklik nedenleri, analiz kimliği/zamanı, bağlam, veri/kural/politika sürümü. API-203. |
| Bağımlılıklar ve lisanslar | Paket adı, konum, doğrudan/dolaylı rol, ham sürüm belirteci, kilitli sürüm, kanıt, teknik durum, yükümlülük ve ifa. API-204. Açılır ayrıntı, aynı paket adındaki farklı kayıtları kimlik ve konumla ayırır. |
| Kurum politikası | Ayrı `ALLOW`, `DENY`, `REVIEW` bilgisi, gerekçe, dayanak ve politika sürümü. API-205. Buradan politika değiştirilemez. Kullanım bağlamı yeni analizde girilir. |
| AI açıklaması | Kayda bağlı açıklama isteği API-206. Son deneme ve durumu API-207. Yalnız doğrulanmış Türkçe açıklama, iddia ve madde bağlantıları gösterilir. |
| Rapor | Sürümlü temel rapor ve ayrı AI durumu. API-208. Kimlik, veri kapsamı, eksik ilişkiler, teknik ve politika gerekçeleri korunur. |
| Analiz geçmişi | Tarih ve kimlikle kayıt listesi ve sayfalama API-202. Seçilen kaydı yeniden açınca API-203 ve ilgili sonuç uçları kullanılır. |

Üst gezinme **Kontrol Paneli**, **Yeni Analiz**, **Analiz Geçmişi**. Başarılı yüklemeden sonra kullanıcı analiz özetine gider. Analiz içi gezinme **Özet**, **Bağımlılıklar ve Lisanslar**, **Kurum Politikası**, **AI Açıklaması**, **Rapor**. Önerilen istemci yolları `/`, `/analiz/yeni`, `/gecmis`, `/analiz/{analysisId}`. Sekme seçimi istemci görünümünü belirler. Kayıt doğrudan URL ile açılırken kimlik aynı API kurallarıyla doğrulanır.

### UI-02 — Düşük detaylı wireframe

```text
┌ Açık Kaynak Lisans Analizi ─ Kontrol Paneli · Yeni Analiz · Analiz Geçmişi ┐
│ Kontrol Paneli                         [Yeni analiz]                     │
│ Son analizler                          Tarih · Kapsam · Aç               │
└─────────────────────────────────────────────────────────────────────────┘

┌ Yeni Analiz ──────────────────────────────────────────────────────────────┐
│ package.json            [Dosya seç]     Dosya durumu veya hata           │
│ package-lock.json       [Dosya seç]     Dosya durumu veya hata           │
│ Kullanım bağlamı        Hedef SPDX · Birleşim · Dağıtım · Değişiklik      │
│ ☐ Genel npm metadata ile zenginleştir                 [Analizi başlat]   │
└─────────────────────────────────────────────────────────────────────────┘

┌ Analiz · kimlik · tarih ─────────────────────────────────────────────────┐
│ Özet · Bağımlılıklar ve Lisanslar · Kurum Politikası · AI Açıklaması · Rapor│
│ [Kapsam ve eksik veri]     [Teknik sonuç]       [Kurum kararı]             │
│ Paket / Konum / Beyan edilen sürüm / Kilitli sürüm / Kanıt / Ayrıntı      │
│ Seçilen paket: Lisans kanıtı · Dayanak · Yükümlülük · İfa                 │
│ AI sekmesi: [Açıklama iste] · Durum · Doğrulanmış iddialar ve kaynaklar     │
│ Rapor sekmesi: Kapsam, sürümler, ayrı kararlar ve açıklama durumu           │
└─────────────────────────────────────────────────────────────────────────┘

┌ Analiz Geçmişi ───────────────────────────────────────────────────────────┐
│ Tarih                 Analiz kimliği              Kapsam           [Aç] │
│ [Sonraki]                                                               │
└─────────────────────────────────────────────────────────────────────────┘
```

### UI-03 — Bileşen ağacı ve durumlar

```text
AppShell
  Dashboard → RecentAnalyses
  AnalysisUpload → FileField, UsageContextForm, SubmitStatus
  AnalysisDetail → AnalysisHeader, AnalysisTabs
    Overview → ScopeNotice, FileStatuses, VersionSummary
    Dependencies → DependencyTable, LicenseEvidencePanel, TechnicalResultPanel
    Policy → PolicyTable, PolicyReason
    Explanation → ExplanationAction, ExplanationStatus, CitationList
    Report → ReportSections
  AnalysisHistory → HistoryTable, CursorNavigation
```

| Durum | Beklenen görünüm |
|---|---|
| Yükleniyor | Yükleme veya sonuç alanına göre kısa durum metni. Aynı yükleme sürerken gönderim engellenir. AI durumu `PENDING` ise “Açıklama hazırlanıyor” yazılır. Temel rapor erişilebilir kalır. |
| Boş | Geçmiş yoksa yeni analiz bağlantısı. Envanter boşsa neden veya kapsam gösterilir. `NOT_REQUESTED` açıklama eylemini gösterir. |
| Hata | 422’de dosya ve alan hatasını yanında göster, odak ilk hataya ilerler. 413 ve 415 ayrı gerekçeli. 404’te geçmişe navigasyon. Depolama hatası “analiz kaydedildi” durumuna dönüşmez. |
| Kısmi analiz | `MANIFEST_ONLY` veya `LOCK_ONLY` kapsamı ve eksik veri gerekçeleri üstte görünür. Bilinmeyen kilitli sürüm “Doğrulanmadı”. `INPUT_CONFLICT` halinde birleşik envanter oluşmadığı açıkça belirtilir. |
| Belirsiz sonuç | Teknik `UNKNOWN` ve politika `REVIEW` ayrı Türkçe etiket ve gerekçe taşır. `REVIEW` için “İnceleme gerekli”, `DENY` için “Kurum politikası reddetti”, `ALLOW` için “Kurum politikası izin verdi” kullanılır. |
| Doğrulanmış açıklama | `SUCCEEDED` için “Kaynaklı açıklama hazır” ve madde bağlantıları gösterilir. |
| AI kesintisi veya ret | `BLOCKED`, `UNAVAILABLE` ve `REJECTED` için neden ayrı gösterilir. 409 veya bilinmeyen gönderim sonucunda API-207 okunur. Geçersiz açıklama metni gösterilmez. Temel rapor erişilebilir. |

TypeScript görünüm modelleri API DTO’larına dayanır. `null` ile boş liste farklı durumdur. React bileşenleri teknik/politika/AI alanlarını kendi kaynaklarından alır. Tailwind CSS ile sade açık yüzeyler, okunur metin hiyerarşisi ve tutarlı durum renkleri kullanılır. Durumlar renk yanında metin taşır. Klavye odağı görünür, sekme ve form sırası mantıklıdır. Dar ekranda ayrıntılar alt alta gelir, geniş tablolar anlaşılır başlıklarla yatay okunabilir. Kullanıcı girdileri ve AI metni düz metin gösterilir.

## Çıktılar

UI-01–UI-03, dört düşük detaylı görünüm ve sekiz endpoint eşlemesi.

## İlgili gereksinimler ve kararlar

FR-034–FR-039, NFR-005, UC-001–UC-008 ve [RTM](../03-requirements/requirements-traceability-matrix.md#ayrıntılı-tasarım--des-010des-013).

## Doğrulama kriterleri

Her endpoint ve zorunlu boş/hata/kısmi durum ekranlarda izlenebilir olmalı. Teknik karar, kurum politikası ve AI alanı ayrılmalı.

## Sınırlılıklar

Wireframe belge düzeyindedir. Görsel tarayıcı doğrulaması, kullanıcı testi ve frontend gerçekleştirmesi yapılmadı.

## Kaynakça

[Kabul kriterleri](../03-requirements/acceptance-criteria.md), [veri sözlüğü](data-dictionary.md), [tasarım katmanları](../04-architecture/modular-layered-architecture.md).

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Yazar / görev |
|---|---|---|---|
| 0.1 | 2026-12-15 | İlk tasarım incelemeye sunuldu. | DES-012 |
