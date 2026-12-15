# UML ve süreç diyagramları

| Alan | Değer |
|---|---|
| Doküman kimliği | DES-003 |
| Başlık | UML ve süreç diyagramları |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

## Amaç

Kullanıcı hedeflerini, karar sahipliğini, analiz akışını ve dağıtım sınırlarını birbirini tamamlayan görünümlerle açıklamak.

## Kapsam

Use Case, Class, Sequence, Activity, Component ve Deployment görünümleri. Operasyonel kurulum, fiziksel tablo şeması ve API sözleşmesi ayrıntıları bu paketin dışındadır.

## Girdiler

[UC-001–UC-008](../03-requirements/use-cases.md), [AC-001–AC-039](../03-requirements/acceptance-criteria.md), [DES-001](../04-architecture/system-architecture-design.md) ve [DES-002](../04-architecture/modular-layered-architecture.md).

## Yöntem

Sistem sınırını ve insan aktörünü kullanım senaryolarından çıkar. Karar ve kanıt ilişkilerini sınıf görünümünde göster. Sıra görünümü çağrı sırasını, aktivite görünümü dallanma koşullarını, bileşen ve dağıtım görünümleri ise mantıksal ve fiziksel sınırları temsil eder.

## Bulgular veya teknik açıklama

### DGM-001 — Use Case

Kesik oklar `«extend»` ilişkisini genişleten senaryodan temel senaryoya gösterir. UC-002 dosya doğrulamasının hata uzantısını, UC-006 açıklama isteğinin hata uzantısını gösterir. UC-003 ve UC-004 yalnız uygun kayıt/karar durumunda incelenir.

```mermaid
flowchart LR
    Dev["Yazılım geliştiricisi<br/>«actor»"]
    Lead["Ekip lideri<br/>«actor»"]
    Oss["OSS Governance ekibi<br/>«actor»"]
    subgraph System["Lisans uyumluluk analiz sistemi"]
        U1(["UC-001 Bağımlılık analizi"])
        U2(["UC-002 Dosya hatasını gör"])
        U3(["UC-003 Belirsiz lisansı incele"])
        U4(["UC-004 Politika riskini incele"])
        U5(["UC-005 Kaynaklı açıklama iste"])
        U6(["UC-006 Açıklama sorununun nedenini gör"])
        U7(["UC-007 Analiz raporunu görüntüle"])
        U8(["UC-008 Geçmiş analizi yeniden aç"])
        U2 -. "«extend» Dosya hatası" .-> U1
        U6 -. "«extend» Kesinti veya ret" .-> U5
    end
    Dev --- U1
    Dev --- U2
    Dev --- U3
    Dev --- U4
    Dev --- U5
    Dev --- U6
    Dev --- U7
    Dev --- U8
    Lead --- U4
    Lead --- U7
    Oss --- U3
    Oss --- U4
```

### DGM-002 — Class

Çarpanlar bir analizde hiç paket bulunmayabileceğini ve AI açıklamasının isteğe ve doğrulamaya bağlı olduğunu gösterir. Teknik ve politika sonuçları uygulanan değerlendirme kapsamındaki bulguları temsil eder. Kanıt ve sürüm referansları anlık görüntüyle korunur.

```mermaid
classDiagram
    class AnalysisSnapshot {
        analysisId
        analyzedAt
        inputScope
        usageContext
        dataVersion
    }
    class Dependency {
        name
        declaredVersion
        resolvedVersion
        packageLocation
    }
    class LicenseEvidence {
        rawDeclaration
        sourceType
        observedVersion
        normalizedExpression
        uncertaintyReason
    }
    class TechnicalDecision {
        status
        ruleVersion
        rationale
    }
    class Obligation {
        triggeringAction
        fulfillmentStatus
    }
    class PolicyDecision {
        status
        policyVersion
        rationale
    }
    class ExplanationResult {
        status
        schemaVersion
        providerModel
    }
    class SourceReference {
        spdxId
        licenseVersion
        sectionId
        sourceAddress
        integrity
    }
    AnalysisSnapshot "1" *-- "0..*" Dependency
    Dependency "1" *-- "0..*" LicenseEvidence
    AnalysisSnapshot "1" *-- "0..*" TechnicalDecision
    TechnicalDecision "1" *-- "0..*" Obligation
    AnalysisSnapshot "1" *-- "0..*" PolicyDecision
    TechnicalDecision "0..*" --> "0..*" SourceReference : dayanak
    Obligation "0..*" --> "0..*" SourceReference : madde
    PolicyDecision "0..*" --> "0..*" TechnicalDecision : bulgu
    ExplanationResult "0..*" --> "1" AnalysisSnapshot : salt okunur analiz
    ExplanationResult "0..*" --> "0..*" SourceReference : doğrulanmış atıf
```

### DGM-003 — Sequence

Çekirdek kararlar, açıklama isteğinden önce kaydedilir. Diyagram analiz ve AI etkileşimini ardışık kullanıcı eylemleri olarak gösterir. Sağlayıcı çağrısı, gerekli kanıt ve etkinleştirme koşulları sağlanınca açılır.

```mermaid
sequenceDiagram
    actor Dev as Geliştirici
    participant API as Web ve API
    participant App as Analiz orkestrasyonu
    participant Core as npm ve karar çekirdeği
    participant KB as Lisans ve kaynak deposu
    participant DB as Rapor ve geçmiş
    participant AI as Açıklama akışı
    participant P as Etkin sağlayıcı
    Dev->>API: Dosyaları ve kullanım bağlamını gönder
    API->>App: Sınırdan geçen girdi
    App->>Core: Statik kapsam ve envanteri çıkar
    alt Kullanılabilir girdi yok
        Core-->>App: Dosya bazında hata
        App-->>API: Gerekçeli ret
        API-->>Dev: Türkçe dosya hatası
    else Kullanılabilir girdi var
        Core-->>App: Envanter ve kapsam
        opt Geçerli manifest ve kullanılabilir kilit yok
            App->>App: Manifest-only kapsam ve doğrulanmamış sürüm
        end
        App->>Core: Kanıtı normalleştir ve ayrı kararları üret
        alt Gerekli lisans kanıtı eksik veya çelişkili
            Core-->>App: UNKNOWN ve bağımsız politika kararı
        else Gerekli kanıt mevcut
            Core-->>App: Teknik, yükümlülük ve politika kayıtları
        end
        App->>DB: Sürümlü çekirdek anlık görüntüyü kaydet
        alt Kayıt başarısız
            DB-->>App: Kayıt hatası
            App-->>API: Kayıt hatası
            API-->>Dev: Kayıt hatasını göster
        else Kayıt başarılı
            DB-->>App: Analiz kimliği
            App-->>API: Temel rapor
            API-->>Dev: Ayrı teknik ve kurum sonucu
            opt Açıklama istenir
                Dev->>API: Analiz için açıklama iste
                API->>AI: Salt okunur teknik özet üzerinden açıkla
                AI->>KB: SPDX kimliği, sürüm ve madde ile getir
                KB-->>AI: Doğrulanmış pasajlar veya kaynak boşluğu
                alt Doğrulanmış kaynak veya etkinleştirme koşulu eksik
                    AI-->>API: Çağrısız AI durumu
                else Çağrıya izin var
                    AI->>P: Asgari özet ve resmî pasajlar
                    alt Sağlayıcı kesintisi
                        P-->>AI: Erişim, kota veya zaman aşımı hatası
                        AI-->>API: Gerekçeli kesinti durumu
                    else Aday çıktı var
                        P-->>AI: Aday açıklama
                        alt Şema veya dayanak geçersiz
                            AI-->>API: Gerekçeli ret, açıklama yayımlanmaz
                        else Şema ve dayanak doğrulandı
                            AI->>DB: Ayrı açıklama kaydını işle
                            DB-->>AI: Kayıt sonucu
                            AI-->>API: Kabul edilen açıklama veya kayıt hatası
                        end
                    end
                end
                API-->>Dev: AI sonucu veya nedeni, temel rapor erişilebilir
            end
        end
    end
```

### DGM-004 — Activity

Karar dalları aynı analiz bağlamında birleşir. Yalnız kilit girişi de kapsamı belirtilerek değerlendirilir. Uyuşmazlık varsa dosyalar tek kilitli envanterde birleşmez.

```mermaid
flowchart TD
    Start((Başla)) --> Validate["Dosya ve bağlamı doğrula"]
    Validate --> Usable{"Kullanılabilir girdi var mı?"}
    Usable -->|Hayır| Error["Gerekçeli dosya hatası"]
    Error --> End((Bitir))
    Usable -->|Evet| Mode{"Kapsam ne?"}
    Mode -->|Yalnız geçerli manifest| Manifest["Sürüm beyanlarını koru ve çözülmemiş kapsamı işaretle"]
    Mode -->|Uyumlu v2 veya v3 dosyaları| Locked["Kilitli envanter çıkar"]
    Mode -->|Yalnız geçerli kök kilit| LockOnly["Sınırlı kilit envanteri çıkar"]
    Mode -->|Uyuşmazlık| Conflict["Uyuşmazlığı bildir, tek çözülmüş envanter oluşturma"]
    Manifest --> Evidence["Bulunabilen kanıtı değerlendir"]
    Locked --> Evidence
    LockOnly --> Evidence
    Conflict --> Evidence
    Evidence --> Valid{"Teknik karar için gerekli dayanak var mı?"}
    Valid -->|Hayır| Unknown["Teknik UNKNOWN"]
    Valid -->|Evet| Rule["Teknik kuralı ve yükümlülüğü değerlendir"]
    Unknown --> Policy["Kurum kararını kendi dayanağıyla üret"]
    Rule --> Policy
    Policy --> Save{"Çekirdek analiz kaydedildi mi?"}
    Save -->|Hayır| PersistError["Kayıt hatası göster"]
    PersistError --> End
    Save -->|Evet| Ask{"Açıklama istendi mi?"}
    Ask -->|Hayır| Report["Temel raporu sun"]
    Ask -->|Evet| Ready{"Kaynak ve çağrı koşulları uygun mu?"}
    Ready -->|Hayır| Status["AI nedenini ayrı göster"]
    Ready -->|Evet| Send["Etkin sağlayıcıdan aday açıklama al"]
    Send --> Outcome{"Yanıt ve dayanak doğrulandı mı?"}
    Outcome -->|Yanıt yok| Status
    Outcome -->|Geçersiz çıktı| Status
    Outcome -->|Evet| Publish{"Doğrulanmış açıklama ayrı kaydedildi mi?"}
    Publish -->|Evet| Published["Açıklamayı sun"]
    Publish -->|Hayır| Status
    Published --> Report
    Status --> Report
    Report --> End
```

### DGM-005 — Component

Kesintisiz oklar katman çağrısını, kesik oklar port sözleşmesinin uygulanmasını gösterir. Portlar uygulama katmanına aittir. Çalışma zamanı ağ ilişkileri dağıtım görünümünde gösterilir.

```mermaid
flowchart LR
    subgraph PR["«layer» Presentation"]
        Web["MOD-001 Web"]
        API["MOD-002 HTTP sınırı"]
    end
    subgraph AP["«layer» Application"]
        Orch["MOD-003 Analiz"]
        AI["MOD-010 Açıklama"]
        Report["MOD-012 Rapor ve geçmiş"]
        Ports["«interface» RegistryReader, KnowledgeReader, ExplanationProvider, AnalysisRepository"]
    end
    subgraph DM["«layer» Domain"]
        Npm["MOD-004 npm çözümleyici"]
        SPDX["MOD-005 SPDX"]
        Rule["MOD-006 Teknik uyumluluk"]
        Policy["MOD-007 Kurum politikası"]
    end
    subgraph IF["«layer» Infrastructure"]
        KB["MOD-008 Lisans ve kaynak deposu"]
        Registry["MOD-009 npm adaptörü"]
        Provider["MOD-011 Sağlayıcı adaptörü"]
        SQLite["MOD-013 SQLite geçmiş adaptörü"]
    end
    Web -->|REST| API
    API --> Orch
    API --> AI
    API --> Report
    Orch --> Npm
    Orch --> SPDX
    Orch --> Rule
    Orch --> Policy
    Orch --> Ports
    Orch --> Report
    AI --> Ports
    AI -->|Yalnız açıklama sonucu| Report
    Report --> Ports
    KB -.-> Ports
    Registry -.-> Ports
    Provider -.-> Ports
    SQLite -.-> Ports
```

### DGM-006 — Deployment

SQLite uygulamanın eriştiği yerel veri dosyasıdır. Web varlıkları önceden derlenir. Ağ ortamı, barındırma ve TLS sonlandırması ayrıntıları bu görünümde kesinleştirilmedi.

```mermaid
flowchart LR
    subgraph Client["«device» Kullanıcı cihazı"]
        Browser["«executionEnvironment» Tarayıcı"]
    end
    subgraph Host["«node» Uygulama ortamı"]
        Static["«artifact» Derlenmiş web varlıkları"]
        API["«executionEnvironment» Python ve FastAPI uygulaması"]
        DB[("«artifact» Yerel SQLite dosyası")]
        API -->|Yerel erişim| DB
    end
    subgraph Outside["Harici hizmet sınırı"]
        Npm["«external» Genel npm registry"]
        Provider["«external» Etkin bulut AI sağlayıcısı"]
    end
    Browser -->|Web varlıkları| Static
    Browser -->|REST| API
    API -->|Uygun paket ve tam sürüm| Npm
    API -->|Koşullu, asgari bağlam| Provider
```

Yerel sağlayıcı seçeneği kullanılırsa aynı sağlayıcı portunun hedefi onaylı yerel çalışma ortamı olur. Fiziksel yerleşim, sağlayıcı doğrulamasından sonra somutlaşır.

## Çıktılar

Altı Mermaid kaynak görünümü. DGM-001 kullanıcı akışlarına, DGM-002 kayıt ilişkilerine, DGM-003 ve DGM-004 hata ve karar yollarına, DGM-005 ve DGM-006 katman ve çalışma ortamı sınırlarına dayanak sağlar.

## İlgili gereksinimler ve kararlar

Gereksinim ve kabul kriteri başına [RTM tasarım ilişkisi](../03-requirements/requirements-traceability-matrix.md) geçerlidir. Karar sahipliği DES-001 ve modül kimlikleri DES-002 ile ortak kullanılır.

## Doğrulama kriterleri

Altı benzersiz görünüm olmalı. Manifest-only, geçersiz dosya, eksik kanıt, sağlayıcı kesintisi ve geçersiz yanıt ayrışmalı. Diyagramların kaynak düzeyi denetimi görsel işleme doğrulamasından ayrı raporlanmalı.

## Sınırlılıklar

Mermaid sınıf ve sıra için özel gösterim sunar. Kullanım senaryosu, aktivite, bileşen ve dağıtım görünümlerinde akış grafiği ile UML anlamları yaklaşık temsil edilir. UML profilinin ve yürütme semantiğinin doğrulaması kapsam dışıdır. Görsel işleme doğrulaması yapılmadı.

## Kaynakça

[SRS](../03-requirements/software-requirements-specification.md), [kullanım senaryoları](../03-requirements/use-cases.md), [kabul kriterleri](../03-requirements/acceptance-criteria.md), [ADR kayıtları](../adr/README.md).

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Yazar / görev |
|---|---|---|---|
| 0.1 | 2026-12-15 | İlk tasarım incelemeye sunuldu. | DES-003 |
