# Gereksinim izlenebilirlik matrisi

| Alan | Değer |
|---|---|
| Doküman kimliği | REQ-008 |
| Başlık | Gereksinim izlenebilirlik matrisi |
| Sürüm | 0.26 |
| Durum | Aktif |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-19 |

## Amaç

Araştırma ve karar kaynaklarından gereksinim ve kabul kriterine, kullanıcı akışlarından da aynı kabul kayıtlarına ulaşılmasını sağlamak.

## Kapsam

73 araştırma bulgusu, 11 aday, 39 FR, 15 NFR, 14 AI-R, 8 UC, 8 US ve 39 AC. Tasarım, uygulama ve test kanıtları gelecek aşamalarda eklenir.

## Girdiler

RES-009, REQ-002–REQ-007, SCP-007, SCP-009, ADR-001–ADR-003 ve BEN bulguları.

## Yöntem

Aday satırları REQ-002’deki kaynağı korur. FR, NFR ve AI-R satırlarında özgün kaynak hücresi ile REQ-007’de her gereksinime dönen AC kayıtları eşlendi. UC ve US sütunları doğrudan belirtilen gereksinimleri gösterir. AC sütunu senaryonun kabul kanıtı bağlamıdır.

## Bulgular veya teknik açıklama

### Araştırma bulgusu → aday → FR

| Aday | Mevcut araştırma izi | FR karşılığı |
|---|---|---|
| Aday-01 | FND-001, FND-009, FND-035, FND-037, FND-043, FND-045, FND-048, FND-050, FND-057, FND-059, FND-061, FND-069 | FR-002, FR-006, FR-008, FR-012, FR-015 |
| Aday-02 | FND-002, FND-018, FND-020, FND-025, FND-027, FND-031, FND-039, FND-041, FND-052, FND-062 | FR-019, FR-025 |
| Aday-03 | FND-003 | FR-020 |
| Aday-04 | FND-004, FND-016, FND-023, FND-032, FND-035, FND-042–FND-044, FND-050, FND-053, FND-058–FND-059, FND-061, FND-063–FND-064, FND-067–FND-068, FND-071 | FR-001, FR-003–FR-004, FR-010, FR-013–FR-014, FR-018, FR-023, FR-027 |
| Aday-05 | FND-005, FND-013, FND-019, FND-023, FND-028–FND-029, FND-035, FND-039, FND-044, FND-047–FND-048, FND-051, FND-058 | FR-021–FR-023 |
| Aday-06 | FND-006, FND-010, FND-014, FND-018, FND-020–FND-023, FND-025, FND-028–FND-029, FND-031, FND-036, FND-039–FND-041, FND-047, FND-052 | FR-024–FR-025 |
| Aday-07 | FND-007, FND-017, FND-034, FND-038, FND-055–FND-056, FND-060, FND-070 | FR-005–FR-006, FR-009, FR-016, FR-018, FR-035–FR-036 |
| Aday-08 | FND-008, FND-024, FND-027, FND-033, FND-038–FND-039, FND-044, FND-049, FND-051, FND-055, FND-063, FND-065, FND-068, FND-071 | FR-022, FR-026–FR-028, FR-032, FR-035 |
| Aday-09 | FND-011–FND-012, FND-025, FND-030, FND-032, FND-035, FND-037, FND-042, FND-045–FND-046, FND-050, FND-054, FND-057, FND-060, FND-062, FND-066, FND-069–FND-070, FND-073 | FR-014–FR-016, FR-019, FR-028–FR-029, FR-036–FR-039 |
| Aday-10 | FND-015, FND-022, FND-030, FND-035, FND-040, FND-042, FND-053, FND-064, FND-067 | FR-017, FR-022 |
| Aday-11 | FND-026, FND-034, FND-036, FND-043, FND-045–FND-046, FND-051, FND-054, FND-056, FND-059–FND-060, FND-062–FND-070, FND-072–FND-073 | FR-019, FR-028–FR-029, FR-031, FR-035–FR-036, FR-039 |

### Gereksinim → kaynak ve kabul kriteri

Kaynak kimliklerinin ayrıntıları [türetme kaydı](requirements-derivation.md) ile FR, NFR ve AI-R belgelerinin kaynakçalarında yer alır.

| Gereksinim | Kaynak kaydındaki kimlikler | AC |
|---|---|---|
| FR-001 | ADR-001, Aday-04, RSK-011 | AC-001 |
| FR-002 | ADR-001, Aday-01, RSK-012 | AC-002 |
| FR-003 | ADR-001, Aday-04, RSK-012 | AC-003 |
| FR-004 | ADR-001, Aday-04 | AC-004 |
| FR-005 | ADR-001, Aday-07 | AC-005 |
| FR-006 | ADR-001, Aday-01, Aday-07 | AC-003, AC-006 |
| FR-007 | ADR-001, RSK-011 | AC-007 |
| FR-008 | ADR-001, Aday-01, RES-007 | AC-002 |
| FR-009 | ADR-001, Aday-07, RES-007 | AC-009 |
| FR-010 | ADR-001, Aday-04, RES-007 | AC-009 |
| FR-011 | ADR-001, SCP-009, RSK-010 | AC-007 |
| FR-012 | ADR-001, Aday-01, RSK-010 | AC-006, AC-010 |
| FR-013 | ADR-001, Aday-04, RSK-004 | AC-011 |
| FR-014 | ADR-001, Aday-04, Aday-09, RSK-001 | AC-012 |
| FR-015 | Aday-01, Aday-09, BEN-003 | AC-010, AC-012 |
| FR-016 | Aday-07, Aday-09, RES-005 | AC-013 |
| FR-017 | Aday-10, RES-005 | AC-013 |
| FR-018 | Aday-04, Aday-07, RSK-001 | AC-014 |
| FR-019 | Aday-02, Aday-09, Aday-11, SCP-006 | AC-015 |
| FR-020 | Aday-03, FND-003, SCP-006 | AC-015 |
| FR-021 | Aday-05, RES-004, SCP-006 | AC-016 |
| FR-022 | Aday-05, Aday-10, RES-004 | AC-016 |
| FR-023 | Aday-04, Aday-05, RSK-007 | AC-014, AC-016 |
| FR-024 | Aday-06, RES-004 | AC-017 |
| FR-025 | Aday-02, Aday-06, RSK-002 | AC-017 |
| FR-026 | Aday-08, RES-006, BEN-001 | AC-018 |
| FR-027 | Aday-04, Aday-08, RSK-007 | AC-019 |
| FR-028 | Aday-09, Aday-11, BEN-002 | AC-018 |
| FR-029 | ADR-003, Aday-09, Aday-11 | AC-020 |
| FR-030 | CR-001, ADR-003, RSK-005, RSK-010, AI-R-001, AI-R-002 | AC-021, AC-022, AC-028 |
| FR-031 | ADR-003, Aday-11, RSK-006 | AC-021, AC-025, AC-026 |
| FR-032 | CR-001, ADR-003, Aday-08, RSK-007 | AC-027 |
| FR-033 | ADR-003, RSK-004, RSK-006 | AC-024, AC-030 |
| FR-034 | SCP-006, REQ-001, BEN-006 | AC-001, AC-032 |
| FR-035 | Aday-07, Aday-08, Aday-11, BEN-006 | AC-032 |
| FR-036 | SCP-006, Aday-09, Aday-11 | AC-033 |
| FR-037 | SCP-006, Aday-09, ADR-002 | AC-034 |
| FR-038 | SCP-006, REQ-001 | AC-034 |
| FR-039 | SCP-006, Aday-09, Aday-11 | AC-035 |
| NFR-001 | SCP-007, SCP-009, FR-036 | AC-008, AC-036 |
| NFR-002 | ADR-001, RSK-011, FR-007 | AC-001, AC-007, AC-008 |
| NFR-003 | RSK-004, FR-013, FR-033 | AC-011, AC-030 |
| NFR-004 | SUC-003, RSK-007, FR-027 | AC-019 |
| NFR-005 | REQ-001, FR-034, FR-035, FR-038 | AC-032 |
| NFR-006 | ADR-002, ADR-003, FR-032 | AC-023 |
| NFR-007 | SUC-001, FR-001, FR-039 | AC-037 |
| NFR-008 | SUC-002, FR-022, FR-026 | AC-016 |
| NFR-009 | SUC-007, ADR-002 | AC-038 |
| NFR-010 | ADR-002, RSK-012 | AC-039 |
| NFR-011 | RSK-010, ADR-003, FR-030 | AC-028 |
| NFR-012 | Aday-09, Aday-11, FR-028, FR-039 | AC-012, AC-018, AC-033, AC-035 |
| NFR-013 | SUC-004, ADR-003, FR-031 | AC-025 |
| NFR-014 | SUC-005, SUC-006, FR-031 | AC-031 |
| NFR-015 | SCP-007, RSK-009, ADR-003 | AC-029 |
| AI-R-001 | CR-001, FR-030, SCP-009 | AC-021 |
| AI-R-002 | ADR-003, RSK-005, FR-030 | AC-022 |
| AI-R-003 | ADR-002, ADR-003, NFR-006 | AC-023 |
| AI-R-004 | ADR-003, RSK-010, FR-033 | AC-030 |
| AI-R-005 | ADR-003, FR-029, Aday-09 | AC-020 |
| AI-R-006 | ADR-003, Aday-11, FR-029 | AC-020 |
| AI-R-007 | RES-012, ADR-003, RSK-009 | AC-024 |
| AI-R-008 | FR-031, NFR-013, SUC-004 | AC-021, AC-025 |
| AI-R-009 | FR-031, NFR-014, RSK-006 | AC-021, AC-026 |
| AI-R-010 | FR-032, Aday-08, RSK-007 | AC-027 |
| AI-R-011 | RES-014, RSK-011, FR-032 | AC-027 |
| AI-R-012 | ADR-003, RSK-010, NFR-011 | AC-028 |
| AI-R-013 | RSK-009, NFR-015, ADR-003 | AC-029 |
| AI-R-014 | FR-033, RSK-004, NFR-003 | AC-030 |

### Kullanım senaryosu ve kullanıcı hikâyesi → gereksinim ve AC

| UC | US | UC’nin doğrudan izi | US’nin doğrudan izi | Senaryo AC kayıtları |
|---|---|---|---|---|
| UC-001 | US-001 | FR-002–FR-006, FR-008–FR-013, FR-034, NFR-001, NFR-003, NFR-005 | FR-002–FR-006, FR-008–FR-013, NFR-001, NFR-003 | AC-002, AC-003, AC-004, AC-005, AC-006, AC-007, AC-009, AC-010, AC-011, AC-032, AC-036 |
| UC-002 | US-002 | FR-001, FR-003, FR-007, FR-034, NFR-002, NFR-005 | FR-001, FR-003, FR-007, FR-034, NFR-002, NFR-005 | AC-001, AC-003, AC-007, AC-008, AC-032 |
| UC-003 | US-003 | FR-014–FR-019, FR-023, FR-035, NFR-004, NFR-012 | FR-014–FR-019, FR-023, NFR-004, NFR-012 | AC-012, AC-013, AC-014, AC-015, AC-019 |
| UC-004 | US-004 | FR-021–FR-028, FR-035, NFR-004, NFR-012 | FR-022–FR-028, FR-035, NFR-004, NFR-005, NFR-012 | AC-016, AC-017, AC-018, AC-019, AC-032 |
| UC-005 | US-005 | FR-029–FR-033, NFR-011, NFR-013–NFR-015, AI-R-001–AI-R-012 | FR-029–FR-032, FR-035, NFR-011, NFR-013–NFR-014, AI-R-001, AI-R-005–AI-R-010, AI-R-012 | AC-020, AC-021, AC-022, AC-023, AC-024, AC-025, AC-026, AC-027, AC-028, AC-029, AC-031, AC-032, AC-036 |
| UC-006 | US-006 | FR-031–FR-033, FR-035–FR-036, NFR-003, NFR-013, AI-R-002, AI-R-004, AI-R-009–AI-R-010, AI-R-013–AI-R-014 | FR-031–FR-033, FR-036, NFR-003, NFR-004, NFR-015, AI-R-002, AI-R-004, AI-R-009–AI-R-010, AI-R-013–AI-R-014 | AC-022, AC-024, AC-025, AC-026, AC-027, AC-029, AC-030, AC-032 |
| UC-007 | US-007 | FR-015, FR-028, FR-035–FR-036, NFR-005, NFR-012 | FR-015, FR-028, FR-035–FR-036, NFR-005, NFR-012 | AC-018, AC-032, AC-033 |
| UC-008 | US-008 | FR-036–FR-039, NFR-005, NFR-012 | FR-037–FR-039, NFR-005, NFR-012 | AC-032, AC-034, AC-035 |

NFR-006–NFR-010 gibi süreç veya teslim kalitesi hedeflerinin kanıtı AC tablosunda bulunur. Bir kullanıcı hikâyesine bağlanması gerekli olmayan koşu ve ortam kontrolleri de izlenir.

### Kapsam ve tutarlılık denetimi

| Kontrol | Sonuç |
|---|---|
| Kaynağı olmayan gereksinim | 0. Her FR, NFR ve AI-R mevcut bulgu, aday, karar, risk, başarı hedefi veya başka bir gereksinime bağlı. |
| Kapsanmayan aday veya bulgu | 0. Adayların 11’i FR’ye bağlı. Özgün 73 bulgunun tamamı araştırma zincirinde izlenebilir. Bu sayı doğrudan 73 ürün davranışı anlamına gelmez. |
| AC bağlantısı olmayan gereksinim | 0. 68 gereksinimin her biri en az bir AC’ye bağlı. Her AC en az bir geçerli gereksinimi işaret eder. |
| Canlı AI ile kesinti yolunun tutarlılığı | Canlı açıklama zorunlu teslim hedefidir. Sağlayıcı etkinliği ADR-003 koşullarına bağlıdır. Kesinti sırasında temel rapor korunur. AC-021 ve AC-022, AC-030’dan ayrı kanıt ister. |
| Teknik ve kurum kararları | Eksik teknik bağlam `UNKNOWN` olabilir. Yeterli dayanak olmadan `ALLOW` verilemez. Doğrulanmış bağımsız yasak varsa `DENY` uygulanır. FR-023, FR-027 ve AC-019. |
| AI yayın denetimi ve kalite hedefleri | Geçersiz açıklama tekil vakada reddedilir. Kaynak doğruluğu ve kaynağa dayalılık, yayımlanan açıklamalarda ayrı paydalarla ölçülür. AC-025, AC-026 ve AC-031. |
| Açık kararlar | Sayısal boyut, süre, token ve bütçe sınırları ile canlı servis ve model koşulları beklemede. Bu alanlar çalışma sonucu olarak puanlanmaz. |

### Gereksinim ve AC → mimari tasarım

İlişkiler DES-001–DES-003 sürüm 0.1 için belge düzeyindedir. Gereksinim satırı, bağlı kabul kriterlerinin ele aldığı mimari sınırları toplar. Kabul kriteri satırı, sınırın hangi davranış için kullanılacağını belirtir. MOD kimlikleri arayüz ve sorumluluklara, DGM kimlikleri görünümlere karşılık gelir. Karar tabanı ADR-001 ve ADR-002 ile koşullu ADR-003’tür. [Sistem mimarisi](../04-architecture/system-architecture-design.md), [modül sözleşmeleri](../04-architecture/modular-layered-architecture.md) ve [diyagramlar](../05-design/uml-and-process-diagrams.md).

#### Gereksinim görünümü

| Gereksinim | İlgili AC | İlgili modüller | Diyagramlar |
|---|---|---|---|
| FR-001 | AC-001 | MOD-001, MOD-002, MOD-003, MOD-004 | DGM-001, DGM-003, DGM-004 |
| FR-002 | AC-002 | MOD-003, MOD-004 | DGM-003, DGM-004 |
| FR-003 | AC-003 | MOD-001, MOD-002, MOD-003, MOD-004 | DGM-003, DGM-004 |
| FR-004 | AC-004 | MOD-003, MOD-004 | DGM-004 |
| FR-005 | AC-005 | MOD-003, MOD-004 | DGM-004 |
| FR-006 | AC-003, AC-006 | MOD-001, MOD-002, MOD-003, MOD-004, MOD-009 | DGM-003, DGM-004 |
| FR-007 | AC-007 | MOD-002, MOD-004, MOD-009 | DGM-005, DGM-006 |
| FR-008 | AC-002 | MOD-003, MOD-004 | DGM-003, DGM-004 |
| FR-009 | AC-009 | MOD-003, MOD-004 | DGM-002, DGM-004 |
| FR-010 | AC-009 | MOD-003, MOD-004 | DGM-002, DGM-004 |
| FR-011 | AC-007 | MOD-002, MOD-004, MOD-009 | DGM-005, DGM-006 |
| FR-012 | AC-006, AC-010 | MOD-003, MOD-004, MOD-005, MOD-009 | DGM-002, DGM-003, DGM-004, DGM-005, DGM-006 |
| FR-013 | AC-011 | MOD-003, MOD-009 | DGM-005, DGM-006 |
| FR-014 | AC-012 | MOD-003, MOD-005, MOD-012 | DGM-002, DGM-005 |
| FR-015 | AC-010, AC-012 | MOD-003, MOD-005, MOD-009, MOD-012 | DGM-002, DGM-005, DGM-006 |
| FR-016 | AC-013 | MOD-005, MOD-008 | DGM-002, DGM-005 |
| FR-017 | AC-013 | MOD-005, MOD-008 | DGM-002, DGM-005 |
| FR-018 | AC-014 | MOD-005, MOD-006 | DGM-002, DGM-003, DGM-004 |
| FR-019 | AC-015 | MOD-005, MOD-008 | DGM-002, DGM-005 |
| FR-020 | AC-015 | MOD-005, MOD-008 | DGM-002, DGM-005 |
| FR-021 | AC-016 | MOD-003, MOD-006, MOD-007 | DGM-002, DGM-003, DGM-004 |
| FR-022 | AC-016 | MOD-003, MOD-006, MOD-007 | DGM-002, DGM-003, DGM-004 |
| FR-023 | AC-014, AC-016 | MOD-003, MOD-005, MOD-006, MOD-007 | DGM-002, DGM-003, DGM-004 |
| FR-024 | AC-017 | MOD-006, MOD-012 | DGM-002, DGM-005 |
| FR-025 | AC-017 | MOD-006, MOD-012 | DGM-002, DGM-005 |
| FR-026 | AC-018 | MOD-006, MOD-007, MOD-012, MOD-013 | DGM-002, DGM-005 |
| FR-027 | AC-019 | MOD-005, MOD-006, MOD-007 | DGM-003, DGM-004 |
| FR-028 | AC-018 | MOD-006, MOD-007, MOD-012, MOD-013 | DGM-002, DGM-005 |
| FR-029 | AC-020 | MOD-008, MOD-010 | DGM-002, DGM-003, DGM-005 |
| FR-030 | AC-021, AC-022, AC-028 | MOD-002, MOD-008, MOD-010, MOD-011, MOD-012, MOD-013 | DGM-003, DGM-004, DGM-005, DGM-006 |
| FR-031 | AC-021, AC-025, AC-026 | MOD-008, MOD-010, MOD-011, MOD-012 | DGM-002, DGM-003, DGM-006 |
| FR-032 | AC-027 | MOD-006, MOD-007, MOD-010, MOD-011, MOD-013 | DGM-002, DGM-005 |
| FR-033 | AC-024, AC-030 | MOD-008, MOD-010, MOD-011, MOD-012 | DGM-001, DGM-003, DGM-004 |
| FR-034 | AC-001, AC-032 | MOD-001, MOD-002, MOD-003, MOD-004, MOD-012 | DGM-001, DGM-003, DGM-004 |
| FR-035 | AC-032 | MOD-001, MOD-002, MOD-012 | DGM-001, DGM-003 |
| FR-036 | AC-033 | MOD-001, MOD-005, MOD-006, MOD-007, MOD-012, MOD-013 | DGM-002, DGM-005 |
| FR-037 | AC-034 | MOD-001, MOD-012, MOD-013 | DGM-001, DGM-002, DGM-005 |
| FR-038 | AC-034 | MOD-001, MOD-012, MOD-013 | DGM-001, DGM-002, DGM-005 |
| FR-039 | AC-035 | MOD-002, MOD-012, MOD-013 | DGM-001, DGM-002, DGM-005 |
| NFR-001 | AC-008, AC-036 | MOD-002, MOD-003, MOD-010 | DGM-003, DGM-005 |
| NFR-002 | AC-001, AC-007, AC-008 | MOD-001, MOD-002, MOD-003, MOD-004, MOD-009 | DGM-001, DGM-003, DGM-004, DGM-005, DGM-006 |
| NFR-003 | AC-011, AC-030 | MOD-003, MOD-009, MOD-010, MOD-011, MOD-012 | DGM-001, DGM-003, DGM-004, DGM-005, DGM-006 |
| NFR-004 | AC-019 | MOD-005, MOD-006, MOD-007 | DGM-003, DGM-004 |
| NFR-005 | AC-032 | MOD-001, MOD-002, MOD-012 | DGM-001, DGM-003 |
| NFR-006 | AC-023 | MOD-008, MOD-010, MOD-011 | DGM-005 |
| NFR-007 | AC-037 | MOD-001, MOD-002, MOD-003, MOD-004, MOD-005, MOD-006, MOD-007, MOD-008, MOD-009, MOD-010, MOD-011, MOD-012, MOD-013 | DGM-005 |
| NFR-008 | AC-016 | MOD-003, MOD-006, MOD-007 | DGM-002, DGM-003, DGM-004 |
| NFR-009 | AC-038 | MOD-004, MOD-005, MOD-006, MOD-007 | DGM-005 |
| NFR-010 | AC-039 | MOD-001, MOD-002, MOD-013 | DGM-006 |
| NFR-011 | AC-028 | MOD-002, MOD-010, MOD-011, MOD-012, MOD-013 | DGM-005, DGM-006 |
| NFR-012 | AC-012, AC-018, AC-033, AC-035 | MOD-001, MOD-002, MOD-003, MOD-005, MOD-006, MOD-007, MOD-012, MOD-013 | DGM-001, DGM-002, DGM-005 |
| NFR-013 | AC-025 | MOD-010, MOD-012 | DGM-002, DGM-003 |
| NFR-014 | AC-031 | MOD-008, MOD-010 | DGM-002, DGM-003 |
| NFR-015 | AC-029 | MOD-010, MOD-011 | DGM-003, DGM-004, DGM-006 |
| AI-R-001 | AC-021 | MOD-008, MOD-010, MOD-011 | DGM-003, DGM-006 |
| AI-R-002 | AC-022 | MOD-010, MOD-011 | DGM-003, DGM-004, DGM-006 |
| AI-R-003 | AC-023 | MOD-008, MOD-010, MOD-011 | DGM-005 |
| AI-R-004 | AC-030 | MOD-010, MOD-011, MOD-012 | DGM-001, DGM-003, DGM-004 |
| AI-R-005 | AC-020 | MOD-008, MOD-010 | DGM-002, DGM-003, DGM-005 |
| AI-R-006 | AC-020 | MOD-008, MOD-010 | DGM-002, DGM-003, DGM-005 |
| AI-R-007 | AC-024 | MOD-008, MOD-010 | DGM-003, DGM-004 |
| AI-R-008 | AC-021, AC-025 | MOD-008, MOD-010, MOD-011, MOD-012 | DGM-002, DGM-003, DGM-006 |
| AI-R-009 | AC-021, AC-026 | MOD-008, MOD-010, MOD-011 | DGM-002, DGM-003, DGM-006 |
| AI-R-010 | AC-027 | MOD-006, MOD-007, MOD-010, MOD-011, MOD-013 | DGM-002, DGM-005 |
| AI-R-011 | AC-027 | MOD-006, MOD-007, MOD-010, MOD-011, MOD-013 | DGM-002, DGM-005 |
| AI-R-012 | AC-028 | MOD-002, MOD-010, MOD-011, MOD-012, MOD-013 | DGM-005, DGM-006 |
| AI-R-013 | AC-029 | MOD-010, MOD-011 | DGM-003, DGM-004, DGM-006 |
| AI-R-014 | AC-030 | MOD-010, MOD-011, MOD-012 | DGM-001, DGM-003, DGM-004 |

#### Kabul kriteri görünümü

| Kabul kriteri | İlgili modüller | Diyagramlar | Tasarım karşılığı |
|---|---|---|---|
| AC-001 | MOD-001, MOD-002, MOD-003, MOD-004 | DGM-001, DGM-003, DGM-004 | Dosya hatası ve analiz reddi. |
| AC-002 | MOD-003, MOD-004 | DGM-003, DGM-004 | Kök kilit sürümü ve paket konumu. |
| AC-003 | MOD-001, MOD-002, MOD-003, MOD-004 | DGM-003, DGM-004 | Kilit hatasında geçerli manifestle devam. |
| AC-004 | MOD-003, MOD-004 | DGM-004 | Uyuşmayan dosyaların ayrı tutulması. |
| AC-005 | MOD-003, MOD-004 | DGM-004 | Yalnız kök kilit kapsamı. |
| AC-006 | MOD-003, MOD-004, MOD-009 | DGM-003, DGM-004 | Beyan ile kurulu sürüm ayrımı. |
| AC-007 | MOD-002, MOD-004, MOD-009 | DGM-005, DGM-006 | Statik işleme ve izinli ağ hedefi. |
| AC-008 | MOD-002 | DGM-005 | Boyut denetimi, eşik açık. |
| AC-009 | MOD-003, MOD-004 | DGM-002, DGM-004 | Rol, işaret ve ilişki kapsamı. |
| AC-010 | MOD-003, MOD-005, MOD-009 | DGM-002, DGM-005, DGM-006 | Tam sürüm metadata ve kaynak kökeni. |
| AC-011 | MOD-003, MOD-009 | DGM-005, DGM-006 | Registry kesintisinde statik envanter. |
| AC-012 | MOD-003, MOD-005, MOD-012 | DGM-002, DGM-005 | Çelişen ve saklanan kanıtlar. |
| AC-013 | MOD-005, MOD-008 | DGM-002, DGM-005 | Sürümlü SPDX ve ifade yapısı. |
| AC-014 | MOD-005, MOD-006 | DGM-002, DGM-003, DGM-004 | Belirsiz kanıt ve teknik UNKNOWN. |
| AC-015 | MOD-005, MOD-008 | DGM-002, DGM-005 | Lisans sürümü ve madde, ücret bağımsızlığı. |
| AC-016 | MOD-003, MOD-006, MOD-007 | DGM-002, DGM-003, DGM-004 | Yönlü kural, bağlam ve sabit doğrulama girdileri. |
| AC-017 | MOD-006, MOD-012 | DGM-002, DGM-005 | Yükümlülük ve ifa kanıtının ayrımı. |
| AC-018 | MOD-006, MOD-007, MOD-012, MOD-013 | DGM-002, DGM-005 | Politika sürümü ve teknik kararın korunması. |
| AC-019 | MOD-005, MOD-006, MOD-007 | DGM-003, DGM-004 | Eksik dayanakta REVIEW ve doğrulanmış yasakta DENY. |
| AC-020 | MOD-008, MOD-010 | DGM-002, DGM-003, DGM-005 | Madde ve kaynak bütünlüğü kapısı. |
| AC-021 | MOD-008, MOD-010, MOD-011 | DGM-003, DGM-006 | Canlı açıklama yolu, sağlayıcı doğrulaması açık. |
| AC-022 | MOD-010, MOD-011 | DGM-003, DGM-004, DGM-006 | Etkinleştirme kapısı. |
| AC-023 | MOD-008, MOD-010, MOD-011 | DGM-005 | Sağlayıcı portu ve değiştirilebilir adaptör. |
| AC-024 | MOD-008, MOD-010 | DGM-003, DGM-004 | Bağlam sınırı, eşik açık. |
| AC-025 | MOD-010, MOD-012 | DGM-002, DGM-003 | Sürümlü şema ve yayın kapısı. |
| AC-026 | MOD-008, MOD-010 | DGM-002, DGM-003 | Getirilen maddeyle iddia ve atıf denetimi. |
| AC-027 | MOD-006, MOD-007, MOD-010, MOD-011, MOD-013 | DGM-002, DGM-005 | Salt okunur karar, dış araç yetkisi yok. |
| AC-028 | MOD-002, MOD-010, MOD-011, MOD-012, MOD-013 | DGM-005, DGM-006 | Asgari aktarım, güvenli log ve geçmiş. |
| AC-029 | MOD-010, MOD-011 | DGM-003, DGM-004, DGM-006 | Çağrı öncesi bütçe ve üst maliyet, eşik açık. |
| AC-030 | MOD-010, MOD-011, MOD-012 | DGM-001, DGM-003, DGM-004 | Kesinti ve redden bağımsız rapor. |
| AC-031 | MOD-008, MOD-010 | DGM-002, DGM-003 | İzlenebilir iddia–atıf çifti, kalite ölçümü bekliyor. |
| AC-032 | MOD-001, MOD-002, MOD-012 | DGM-001, DGM-003 | Türkçe durumlar ve ayrı sonuç görünümleri. |
| AC-033 | MOD-001, MOD-005, MOD-006, MOD-007, MOD-012, MOD-013 | DGM-002, DGM-005 | Sürümlü ve gerekçeli analiz raporu. |
| AC-034 | MOD-001, MOD-012, MOD-013 | DGM-001, DGM-002, DGM-005 | Tarihli ve benzersiz geçmiş kaydı. |
| AC-035 | MOD-002, MOD-012, MOD-013 | DGM-001, DGM-002, DGM-005 | Kayıt anına göre rapor ve bulunamayan kayıt. |
| AC-036 | MOD-003, MOD-010 | DGM-003, DGM-005 | Ayrı çekirdek ve AI ölçüm sınırı, süre eşiği açık. |
| AC-037 | MOD-001, MOD-002, MOD-003, MOD-004, MOD-005, MOD-006, MOD-007, MOD-008, MOD-009, MOD-010, MOD-011, MOD-012, MOD-013 | DGM-005 | Modül sınırları üzerinden kabul planı, yürütüm bekliyor. |
| AC-038 | MOD-004, MOD-005, MOD-006, MOD-007 | DGM-005 | Çekirdek birim testi sınırı, kesin ölçüm kapsamı ve yürütüm bekliyor. |
| AC-039 | MOD-001, MOD-002, MOD-013 | DGM-006 | Derleme, başlatma ve SQLite, hedef ortam doğrulaması bekliyor. |

### Ayrıntılı tasarım — DES-004–DES-006

Aşağıdaki ayrıntılı tasarım köprüsü mevcut gereksinim → AC ilişkisini kullanır. Üstteki 68 gereksinim ve 39 AC için modül/diyagram kayıtları geçerlidir. Bu bölümde 37 AC’nin ayrıntılı tasarım sınırı belirtilir. AC-037 ve AC-038 yürütüm ve kapsam ölçümüdür. Önceki mimari izleri bu ölçütler için korunur. Yeni üç görev ve dört belge 0.1 sürümündedir.

| Kabul kriterleri | Ayrıntılı tasarım | Gereksinim davranışına karşılık |
|---|---|---|
| AC-001, AC-003, AC-004, AC-005, AC-006, AC-008 | ALG-01, API-201, API-04, DD-02 | Dosya kabulü, sınır kontrolü, devam/reddetme, uyuşmazlık, lock-only ve manifest-only kapsam. |
| AC-002, AC-009 | ALG-02, ALG-04, DD-02, API-204 | v2/v3 konum envanteri, bağlantı doğrulaması, BFS ile rol ve eksik kenar. |
| AC-007, AC-010, AC-011, AC-012 | ALG-01, ALG-03, DD-03, API-204 | Statik sınır, tam sürüm sorgusu, metadata kesintisi, sürüm ve çelişkili kanıt. |
| AC-013, AC-014, AC-015 | DD-03, DB-02, API-03 | SPDX ifade ve sürüm alanı, belirsizliğin saklanması ve resmî madde temsili. Ayrıştırma algoritmasının ayrıntıları bu tasarım grubunun kapsamı dışındadır. |
| AC-016, AC-017, AC-018, AC-019 | DD-03, DB-03, API-204, API-205 | Ayrı teknik ve kurum kayıtları, gerekçe, yön, sürüm, yükümlülük ve ifa alanları. Kural içeriği ve yürütüm doğrulaması bekliyor. |
| AC-020, AC-024, AC-026 | DD-03, DD-04, API-206, API-04 | Sürümlü madde ve atıf, doğrulanmış bağlam yetersizse açıklama engeli ve dayanak reddi. |
| AC-021, AC-022, AC-023, AC-025 | DB-03, DD-04, API-206, API-207 | Koşullu çağrı, sağlayıcıdan bağımsız yanıt alanları, şema doğrulanmadan yayın yok. Canlı erişim ve doğrulama beklemede. |
| AC-027, AC-028, AC-029, AC-030, AC-031 | DB-02, DB-03, DD-04, API-01, API-04 | Karar yazma izolasyonu, veri minimizasyonu, bütçe rezervasyonu, kesintide rapor ve kalite ölçümünde iddia/atıf kayıtları. |
| AC-032, AC-033, AC-034, AC-035 | API-201–API-208, DB-03, DD-02, DD-04 | Türkçe hata ve durum gösterimi, ayrı sonuçlar, rapor ve anlık görüntüden geçmiş. |
| AC-036, AC-039 | DB-03, DD-02, DD-04, ALG-04 | Çekirdek ve AI süre alanları, SQLite okuma/yazma sınırları. Ölçüm ve hedef ortam doğrulaması bekliyor. |

[Tasarım veritabanı](../05-design/database-design.md), [veri sözlüğü](../05-design/data-dictionary.md), [REST API](../05-design/api-design.md) ve [npm algoritması](../05-design/manifest-dependency-analysis-design.md).

### Ayrıntılı tasarım — DES-007–DES-009

Grup 3 ilişkileri önceki mimari ve DES-004–DES-006 ayrıntılı tasarım bağlarını tamamlar. Aşağıdaki 13 kabul kriteri mevcut gereksinim kimlikleriyle kullanılır. Üç tasarım belgesi 0.1 sürümündedir.

| Kabul kriterleri | Tasarım | İzlenen davranış |
|---|---|---|
| AC-012, AC-013, AC-014 | SPDX-01–SPDX-03, RULE-02 | Ham kanıt ve çelişki, SPDX 3.0.1 grameri, sürümlü kimlik, AST, eski/özel kimlik ayrımı. NRM-001–NRM-026 araştırma test adayları korunur. |
| AC-015 | KB-01–KB-03 | 12 lisansın ayrı işlevsel alanları, sürümlü madde kaydı ve ücret olgusundan bağımsız sınıflandırma. |
| AC-016, AC-017, AC-018, AC-019 | RULE-01–RULE-04 | Yön ve bağlam, AND/OR/WITH, dal gerekçesi, yükümlülük/ifa, ayrı politika sürümü ve yanlış ALLOW denetimi. CMP-001–CMP-013 araştırma dayanağıdır. |
| AC-020, AC-024, AC-026 | KB-01–KB-03 | Madde, istisna ve özet doğrulaması, yanlış sürümün reddi ve gerekli kaynak sığmazsa çağrının engellenmesi. |
| AC-027, AC-033 | RULE-03, RULE-04, KB-02 | AI için salt okunur karar ve raporun sürümlü kaynak referansları. |

[SPDX normalizasyonu](../05-design/spdx-normalization-and-parser-design.md), [bilgi tabanı tasarımı](../05-design/license-knowledge-base-design.md), [teknik uyumluluk ve politika motoru](../05-design/rule-based-policy-engine-design.md).

#### Korunan doğrulama izleri

| Konu | Mevcut AC ve tasarım izi | Beklenen gözlem |
|---|---|---|
| SQLite bileşik anahtarları | AC-002, AC-009, AC-039. DB-02 ve DD-02. | Bir analizden diğerinin düğümüne kenar yazılamaz. NULL kök/hedef davranışı ve aynı paketin farklı konumu korunur. Hedef temiz ortamda FK denetimi ve yerel yazma ayrı doğrulanır. |
| AI rezervasyon kurtarma | AC-029, AC-030. DB-03, DD-04 ve API-206–API-207. | Kesinti sonrası bilinmeyen tüketim kullanılabilir bütçeye iade edilmez. Yalnız gerçekleşen tüketim ya da çağrının gönderilmediği doğrulanırsa rezervasyon kapatılır. Geçmiş rapor erişilebilir kalır ve otomatik sağlayıcı çağrısı açılmaz. |
| npm semver doğrulaması | AC-002, AC-006, AC-009, AC-010. ALG-02, ALG-03 ve ALG-05. | En yakın konumdaki sürüm beyanla çeliştiğinde ilişki çözümlenmemiş kalır. Manifest-only tam görünümlü belirteç, kurulu sürüm veya registry isteği için dayanak oluşturmaz. Desteklenen aralık ve ön sürüm sınamaları bu iz altında yürütülür. |

Bu izler mevcut kabul kriterlerine bağlıdır. Test yürütümü ve doğrulama sonucu alanları beklemededir.

### Ayrıntılı tasarım — DES-010–DES-013

| Kabul kriterleri | Ayrıntılı tasarım | İzlenen davranış |
|---|---|---|
| AC-020–AC-024 | LLM-01–LLM-03, SEC-01, SEC-02, TP-05 | Madde sürümü, çapraz referans, sağlayıcı sözleşmesi, etkinleştirme ve bağlam sınırı. AC-021 yetkili canlı koşu bekliyor. |
| AC-025–AC-031 | LLM-03, SEC-01–SEC-04, TP-06 | Şema, atıf kimliği ve iddia desteği, karar tutarlılığı, veri minimizasyonu, bütçe ve kurtarma ile açıklama kalite ölçümü. |
| AC-001, AC-003, AC-006, AC-019, AC-030, AC-032–AC-035 | UI-01–UI-03, TP-07 | Yükleme, kısmi kapsam, ayrı kurum/teknik sonuç, AI durumları ve tarihî rapor. |
| AC-001–AC-039 | TEST-01–TEST-04, TP-01–TP-08, BASE-01–BASE-03 | 68 gereksinimin mevcut AC bağlantıları üzerinden test seviyeleri, kanıt ve onay önkoşulları. Yürütüm ve kabul sonuçları beklemede. |

[LLM/RAG tasarımı](../05-design/llm-and-rag-architecture-design.md), [AI güvenlik tasarımı](../05-design/ai-output-validation-and-security-design.md), [web prototipi](../05-design/web-ui-prototype-design.md), [test stratejisi](../06-testing/test-strategy.md), [sistem taban çizgisi](../05-design/system-design-baseline.md).

### Uygulama ve birim test izleri — DEV-001–DEV-003

| Görev | Tasarım ve gereksinim izi | Yerel test kanıtı |
|---|---|---|
| DEV-001 | MOD-002, ADR-002, NFR-010 ve AC-039’un backend başlatma/SQLite alt kapsamı | [Sağlık testi](../../backend/tests/test_health.py). ASGI ve Uvicorn loopback sağlık kontrolü ile SQLite bellek içi okuma/yazma. Ön yüz ve hedef ortam kabul koşusu açık. |
| DEV-002 | MOD-004, ALG-01/02, DD-02, FR-001/006/007/009/011 ve AC-001/006/007/008/009’un statik girdi alt kapsamı | [Manifest testleri](../../backend/tests/test_manifest.py). UTF-8, nesne/anahtar/alan doğrulaması, yerel boyut/derinlik, optional önceliği ve kaynak türü. AC-008'in nihai eşikleri açık. |
| DEV-003 | MOD-003/004, ALG-01/02/04/05, DD-02, FR-002–FR-011 ve AC-002–AC-007, AC-009’un statik graf alt kapsamı | [Lockfile graf testleri](../../backend/tests/test_npm_analysis.py) ve [semver testleri](../../backend/tests/test_npm_semver.py). Karma konum ve döngü, dört kapsam modu, çözülemeyen ilişki ve sürüm beyanı ayrımı. Registry için AC-010/011’in ağ/metadata kısmı açık. |

Bu satırlar tasarım ve birim test uygulamasına bağlanır. Tam uçtan uca kabul, canlı sağlayıcı ve performans ölçümü beklemededir. [Geliştirme Grup 1 koşu kaydı](../00-project-management/progress-log.md#geliştirme-grup-1-teslimi).

### Uygulama ve birim test izleri — DEV-004–DEV-006

| Görev | Tasarım ve gereksinim izi | Yerel test kanıtı |
|---|---|---|
| DEV-004 | MOD-009, DES-006 ALG-03, DD-02/03, FR-012–FR-015 ve AC-006/007/010–012’nin veri erişimi alt kapsamı | [Registry testleri](../../backend/tests/test_npm_registry.py). Tam sürüm, scoped ad, tekilleştirme, sınırlar, kesinti ve ayrı kökenli lisans kanıtı. |
| DEV-005 | MOD-005, SPDX-01, DD-03, FR-014–FR-018 ve AC-012–AC-014 | [Katalog](../../backend/tests/test_spdx_catalog.py) ve [normalizasyon](../../backend/tests/test_spdx_normalization.py). Sürüm, bütünlük, bilinen ve eski kimlik, aday ad ve kanıt durumları. |
| DEV-006 | MOD-005, SPDX-02/03, FR-016–FR-018, AC-013/014, NRM-001–NRM-026 | [Ayrıştırıcı ve NRM vakaları](../../backend/tests/test_spdx_normalization.py). AST, öncelik, profil, sınır, referans ve ret davranışı. NRM-025/026 tam metin adayının ham kanıt olarak korunmasını ve eşleştirme yapılmadığı durumunu doğrular. |

Çalıştırılan 57 yeni test ve 67 önceki test geçti. npm semver karşılaştırmasının 594 vakası yerel npm üzerinde tekrar doğrulandı. Tam kabul ve aktif bilgi tabanı doğrulaması beklemededir. [Koşu kaydı](../00-project-management/progress-log.md#geliştirme-grup-2-teslimi).

### Uygulama ve birim test izleri — DEV-007–DEV-009

| Görev | Tasarım ve gereksinim izi | Yerel test kanıtı |
|---|---|---|
| DEV-007 | DES-004 DD-03, DES-008 KB-01–03, MOD-008, FR-019/028/029 ve AC-015/020/026’nın bilgi ve madde doğrulama alt kapsamı | [Bilgi tabanı testleri](../../backend/tests/test_knowledge.py). Sürümlü kaynak, SQLite kalıcı okuma, SHA-256 ve kopuk çapraz bağ. |
| DEV-008 | DES-007 AST, DES-009 RULE-01/02/04, MOD-006, FR-021–FR-025 ve AC-016/017 | [Teknik kural testleri](../../backend/tests/test_compatibility.py). CMP-001–CMP-013, yön, AND/OR/WITH, sürüm, yükümlülük ve ifa. |
| DEV-009 | DES-009 RULE-03, MOD-007, FR-026–FR-028, NFR-004/008/012 ve AC-018/019 | [Uyumluluk ve politika testleri](../../backend/tests/test_compatibility.py). Eksik kanıt, kaynak bozulması, yanlış ALLOW ve ayrı kurum kararı. |

Bilgi tabanı ve karar alt kapsamında 51 yeni test, 124 regresyon testi ve toplam 175 test geçti. Tam kabul koşusu, canlı sağlayıcı ve gerçek kurum verileriyle doğrulama beklemededir. [Koşu kaydı](../00-project-management/progress-log.md#geliştirme-grup-3-teslimi).

### Uygulama ve birim test izleri — DEV-010–DEV-012

| Görev | Tasarım ve gereksinim izi | Yerel test kanıtı |
|---|---|---|
| DEV-010 | DD-02–DD-04, DB-03, API-201–205/208, AC-001/003–008/018/030/032–035 | [REST ve SQLite testleri](../../backend/tests/test_analysis_api.py). Geçmişi yeniden açma, dört sürüm alanını koruma, analizler arası bileşik FK, atomik rollback, kısmi ve çelişkili girdi, ayrı karar ve rapor. |
| DEV-011 | DB-03, API-206/207, AI-R-001/002/008/010–014, AC-021–023/027–030/039 | [Sahte sağlayıcı testleri](../../backend/tests/test_explanations.py). Sunucu kapıları, sabit HTTPS, anahtar izolasyonu, kesinti, rezervasyon ve kurtarma. Canlı erişim, gerçek maliyet ve model kalitesi ölçülmedi. |
| DEV-012 | KB-01–03, AI-R-003–007/009, AC-015/020/024–026/031 | [Kaynak ve yayın kapıları](../../backend/tests/test_explanations.py). Sürüm ve kimlik, SHA-256, eksik istisna, çapraz bağ, bağlam sınırı, kaynak tekilleştirme, iddia desteği ve çekirdek kararın korunması. |

175 regresyon ve 27 yeni test geçti. Kabul, canlı kullanım ve AI kalite ölçümleri bekliyor. [Koşu kaydı](../00-project-management/progress-log.md#geliştirme-grup-4-teslimi).

### Uygulama ve test izleri — DEV-013–DEV-015

| Görev | Kapsam | Kanıt |
|---|---|---|
| DEV-013 | FR-029–033, AI-R-001–007, API-206–208, AC-020–024 | [Türkçe açıklama akışı](../../backend/app/application/create_explanation.py) ve [yerel HTTP testi](../../backend/tests/test_ai_publication.py). AC-021 canlı doğrulama bekliyor. |
| DEV-014 | AI-R-008–014, SEC-01–04, AC-025–031 | [Aday doğrulaması](../../backend/app/application/rag_context.py), [yayın ve geri alma](../../backend/tests/test_ai_publication.py), [kesinti ve rezervasyon](../../backend/tests/test_explanations.py). AC-031 bağımsız ölçüm bekliyor. |
| DEV-015 | TP-01–08, NFR-009, AC-037/038, API-201–208 | [Koşu ve kapsam](../06-testing/README.md). NRM-001–026 ve CMP-001–013 test kimlikleri doğrulandı. AC-038 yerel ölçümü hedefi geçti. AC-037 tam kabul açık. |

### Web arayüzü uygulama izleri — UI-001–UI-003

| Görev | Tasarım ve gereksinim | Doğrulanan alt kapsam |
|---|---|---|
| UI-001 | ADR-002, MOD-001, DES-012, NFR-005, AC-032 | [Uygulama kabuğu](../../frontend/src/main.tsx), Türkçe gezinme, klavye odağı, mobil genişlik ve derleme |
| UI-002 | API-202, FR-038, UC-008, AC-034 | [Panel](../../frontend/src/Dashboard.tsx), boş durum ve iki ayrı gerçek kaydın kimlik, zaman ve kapsamı |
| UI-003 | API-201, FR-001–006, FR-034, AC-001–006, AC-032 | [Form](../../frontend/src/AnalysisForm.tsx), iki dosya ve yalnız manifest gönderimi, [alan ve istek testleri](../../frontend/tests/api.test.ts) |

[Tarayıcı ve test kaydı](../../frontend/README.md). Tam kabul ve diğer ekranlar açık.

### Web arayüzü uygulama izleri — UI-004–UI-006

| Görev | Sözleşme ve gereksinim | Uygulama kanıtı |
|---|---|---|
| UI-004 | API-203, FR-021/034/035, AC-003–006/032 | [Özet](../../frontend/src/AnalysisDetail.tsx), yükleme sonrası yönlendirme, dosya durumu, gerçek tanı kodu, bağlam ve sürümler |
| UI-005 | API-204, FR-009–018/022–025/028/035, AC-009–017/032 | [Paket ayrıntısı](../../frontend/src/Results.tsx), sürüm ayrımı, lisans kanıtları, teknik yükümlülük ve ifa |
| UI-006 | API-205, FR-026–028/035, AC-018/019/032 | [Kimlik ve imleç eşleştirme](../../frontend/src/analysis.ts), kurum gerekçesi ve kaynakları, teknik durumdan ayrı politika kararı |

[Dokuz yeni test](../../frontend/tests/analysis.test.ts) ve [tarayıcı kapsamı](../../frontend/README.md#analiz-ayrıntıları) arayüz alt kapsamını doğrular. Tam kabul açık.

### Web arayüzü uygulama izleri — UI-007–UI-009

| Görev | İlişki | Arayüz kanıtı |
|---|---|---|
| UI-007 | UC-005/006, FR-029–033/035, AC-020/024/030/032, API-206/207 | [Son deneme ve atıflar](../../frontend/src/Explanation.tsx), [yayın denetimi](../../frontend/src/explanationApi.ts). AC-021 canlı kabulü açık. |
| UI-008 | UC-007, FR-036, AC-033, API-208 | [Kayıtlı rapor](../../frontend/src/Report.tsx), kesintide erişim |
| UI-009 | UC-008, FR-037–039, AC-034/035, API-202/203 | [Geçmiş](../../frontend/src/History.tsx), imleç ve kayıt açma |

[İstemci testleri](../../frontend/tests/screens.test.ts) ve [tarayıcı kontrolleri](../../frontend/README.md#açıklama-rapor-ve-geçmiş) kısmi doğrulama sağlar. Tam kabul koşusu açıktır.

### UI-010 arayüz doğrulaması

[TP-07 ve TV-009 gözlemleri](../06-testing/README.md#ui-010--16-aralık-2026) yukarıdaki UI-001–009 izlerini UC-001–008 ile ilişkilendirir. FR-034–039 ve NFR-005 için AC-032–035, FR-033 için AC-030 izlendi. Canlı ve bağımsız kalite kabulü açıktır.

### Aşama 08 entegrasyon izleri

- INT-001, ADR-002 ve NFR-010 için [LTS ortamı ve çalışma adımları](../../frontend/README.md). Yalnız macOS ARM64 doğrulandı.
- INT-002, API-201–208, FR-001–028/034–039 ve AC-032–035 için [uçtan uca örnek ve kalıcılık](../../backend/tests/test_system_integration.py). [Test sınırları](../06-testing/README.md#aşama-08-grup-1).
- INT-003, FR-029–033 ve AC-025/030 için sahte yanıtlar. [API hazırlığı](../../backend/README.md#int-003--canlı-bağlantıya-hazırlık) AC-021 veya AC-031 kabulü sağlamaz.

### Gemini ve bağlam doğrulaması

| Görev | Gereksinim ve kabul | İz |
|---|---|---|
| INT-004 | FR-029–033, AI-R-002–004, AC-020–023 | [Ortak port adaptörü](../../backend/app/infrastructure/gemini_provider.py), [koşullu karar](../adr/ADR-003-ai-and-rag-approach.md) |
| INT-005 | AI-R-005–007, AC-024 | [Tam madde erişimi](../../backend/app/application/rag_context.py) ve [82 paketli test](../../backend/tests/test_gemini_integration.py) |
| INT-006 | AI-R-001/008–014, AC-021/025–031 | [Sahte sağlayıcı ve yerel engel kanıtı](../06-testing/README.md#aşama-08-grup-2). AC-021 canlı bağlantı ve rapor örneği kullanıcı çağrısı `591daaf7-baa6-4737-9889-53fcbb04a06a` ile doğrulandı. AC-031 açık. |
| INT-007 | UC-005/006, FR-029–033, AC-020/021/024, API-201–208 | [İnceleme kanıtları](../06-testing/README.md#aşama-08-grup-3). Gerçek kaydın dört atfı iki görünümde eşleşti. Büyük analizde sahte taşıma kullanıldı. |
| INT-008 | AI-R-008–014, AC-025–030 | [Hata ve kalıcılık testleri](../../backend/tests/test_gemini_integration.py) ile tek gönderim, ret, rapor ve yeniden açılış denetlendi. |
| INT-009 | NFR-014, AC-031 | [İnceleme kanıtları](../06-testing/README.md#aşama-08-grup-3). 243 + 28 test regresyon kanıtıdır. Bağımsız kalite ölçülmedi. |

### Aşama 09 Grup 1 test izleri

[TST-001 planı](../06-testing/group-one-test-plan.md) · [Koşu ve ölçüm](../06-testing/README.md#aşama-09-grup-1)

39 FR, 15 NFR, 14 AI-R ve 39 AC arasındaki 87 ilişki iki yönde eşleşti. Her AC'nin girdi ve bekleneni [kabul belgesinde](acceptance-criteria.md), koşu kanıtı aşağıdadır. TV09 numaraları test günlüğüne, kısa dosya adları backend/tests/test_*.py dosyalarına gider. Bu tablo test karşılığını gösterir. Tekil kontroller tüm kabul oturumunun yerini almaz.

| AC | Test karşılığı veya planlanan gözlem | Grup 1 kanıtı ve sınırı |
|---|---|---|
| AC-001 | manifest, analysis_api, frontend/tests/api.test.ts | Bozuk dosya ve ret sınandı. Türkçe ekran yeniden incelenmedi. |
| AC-002 | TV09-01 | v2/v3 konum ve sürüm denetimi geçti. |
| AC-003 | npm_analysis, TV09-06 | Hatalı kilit, geçerli manifest ve kullanılabilir girdi yokluğu sınandı. |
| AC-004 | analysis_api | INPUT_CONFLICT ve boş envanter doğrulandı. |
| AC-005 | npm_analysis | LOCK_ONLY sınandı. |
| AC-006 | npm_analysis, npm_registry | Kesin sürüm ve çağrı üretilmedi. |
| AC-007 | manifest, npm_analysis, ai_publication | Özel köken ve sentetik girdiler sınandı. Tam süreç/ağ gözlemi açık. |
| AC-008 | manifest, analysis_api | Yerel boyut ve derinlik denendi. Nihai eşik onayı bekleniyor. |
| AC-009 | TV09-01/02 | Döngü, doğrudan ve dolaylı roller, eksik hedefler sınandı. |
| AC-010 | npm_registry | Sahte sürümlü scoped istek ve tekilleştirme geçti. |
| AC-011 | npm_registry | Hata ve zaman aşımında envanter korundu. |
| AC-012 | TV09-03, compatibility | Çelişki korundu, izin üretilmedi. |
| AC-013 | TV09-03 | Liste ve AST öncelik testleri geçti. |
| AC-014 | TV09-03/05 | Eksik, özel ve belirsiz bildirime kesin kimlik verilmedi. |
| AC-015 | TV09-05 | Sürümlü kaynak sınandı. Ücret farkına göre eş örnek açık. |
| AC-016 | TV09-04 | SUC-002 15/15. |
| AC-017 | compatibility | Eksik ve tam ifa ayrı değerlendirildi. |
| AC-018 | compatibility, TV09-08 | Politika değişse de teknik kayıt korundu. |
| AC-019 | TV09-04 | SUC-003 yanlış izin 0/14. |
| AC-020 | knowledge, gemini_integration | Çapraz referans ve kaynak bütünlüğü doğrulandı. |
| AC-021 | INT-006/007 | Önceki kullanıcı çağrısı ve kayıtlı rapor. Canlı tekrar yapılmadı. |
| AC-022 | gemini_integration, explanations | Eksik etkinleştirme koşulları gönderimi önledi. |
| AC-023 | explanations, gemini_integration | Adaptör testleri geçti. Aynı kayıt üzerinde iki adaptörün eşleştirilmiş kabulü açık. |
| AC-024 | gemini_integration | Dar bağlamda rapor korundu. Nihai sınır açık. |
| AC-025 | ai_publication, TV09-09 | Negatif şema testleri geçti. SUC-004 bağımsız denetimi açık. |
| AC-026 | ai_publication | İlgisiz madde ve bozuk atıf reddedildi. |
| AC-027 | TV09-09, ai_publication | Karar dayatması yayımlanmadı. |
| AC-028 | ai_publication, gemini_integration | Sentetik işaretler sınandı. Tüm günlüklerin bağımsız denetimi açık. |
| AC-029 | explanations, ai_publication | Sahte bütçe ve belirsiz rezervasyon sınandı. Gerçek maliyet açık. |
| AC-030 | TV09-09 | Kesintide kararlar ve rapor korundu. |
| AC-031 | RES-014, EV09-01–07 | SUC-005/006 ölçülmedi. |
| AC-032 | frontend/tests/analysis.test.ts, INT-007 | Etiket ayrımı geçti. Tam ekran kabulü yeniden çalıştırılmadı. |
| AC-033 | TV09-06/08 | Kısmi rapor ve kayıtlı sürümler doğrulandı. |
| AC-034 | TV09-07, analysis_api | Boş geçmiş ve çoklu kayıt sınandı. |
| AC-035 | TV09-08/10, frontend/tests/screens.test.ts | Eski sürüm korundu, bulunamayan analiz ayrıldı. |
| AC-036 | TP-08 | Ortam ve zaman eşiği açık. p50/p95 çalıştırılmadı. |
| AC-037 | SUC-001 | Tam 39 vaka kabul koşusu yapılmadı. |
| AC-038 | SUC-007 | 174 çekirdek testinde %95,14. Geniş ölçüm %95,13. |
| AC-039 | TP-08, INT-001 | Önceki kurulum kanıtı var. Temiz hedef ortam kabulü bu grupta tekrarlanmadı. |

### Aşama 09 Grup 2 test izleri

[Grup 2 test raporu](../06-testing/group-two-evaluation.md) · 68 gereksinim ve 39 AC için izleme kapsamı korunur. Son gözlemler Grup 1 satırlarını tamamlar. Nihai kabul için tüm alt koşullar birlikte sınanmalıdır.

| Görev | İlgili AC | Kanıt ve kalan koşul |
|---|---|---|
| TST-004 | AC-001–006, 009, 013, 017–019 | WEB-01–06. Gerçek dosyalar ve örnek ek kanıtla üç politika etiketi görüldü. Masaüstü bozuk JSON odağı açık. |
| TST-004 | AC-030, 032–035 | WEB-07–09. Kesintide rapor, 390/1280 piksel, geçmişte Enter, odak ve yeniden açma sınandı. Ekran okuyucu ve fiziksel cihaz sınanmadı. |
| TST-005 | AC-020–030 | SEC09-01–04. Çapraz referans, istisna, olumsuz yanıt ve rezervasyon regresyonları geçti. AC-021 için yalnız önceki kullanıcı kanıtı var. AC-025 için bağımsız yöntem hazır. Tam yayın kümesi ölçülmedi. |
| TST-006 | AC-031, 036–039 | Dört veri kümesinde 30'ar seri ölçüm. Gecikme eşiği açık. RES-014 yürütülmedi. Tam kabul ve temiz ortam açık. AC-038 için Grup 1 ölçümü korunur. |

### Aşama 09 Grup 3 test izleri

[Pilot sonuçları ve koşullar](../06-testing/academic-pilot.md) önceki grup kanıtlarını tamamlar.

| İz | İlgili AC | Yeni kanıt ve sınır |
|---|---|---|
| WEB-02 | AC-001, AC-032 | [422 odak regresyonu](../../frontend/tests/api.test.ts) ve 1280 piksel tarayıcıda 3/3 doğru odak. Fiziksel cihaz ve ekran okuyucu açık. |
| TST-007 | AC-020–030 | [Sahte sağlayıcı ve rezervasyon](../../backend/tests/test_pilot.py) deney modunu sınar. Üretim 24 saat koruması sürer. AC-021 için yeni canlı kanıt yok. |
| TST-008 | AC-016, AC-019, AC-031 | A ve C çekirdeği yedi ayrı aday referansla eşleşti. B ölçülmedi. Model gecikmesi ve kalite karşılaştırması açık. |
| TST-009 | AC-025, AC-037, AC-038 | Geçmiş yayımlanan şema 1/1, ilk ham yanıt yok. İnsan puanlaması bekleniyor. Çekirdek kapsamı %95,14. Tüm kabul koşulları kapanmadı. |

18 Aralık [keşifsel v2](../06-testing/academic-pilot.md) güncellemesinde AC-016/019 için etiketler korundu. AC-025 ve AC-031 için otomatik şema ve madde kapsamı kontrolleri ayrıldı. Canlı pilot çıktısı ve bağımsız insan puanı yok. SUC-004–006 kapanmadı. AC-037 tam kabul açık.

TST-008/009 [otomatik pilot testleri](../../backend/tests/test_pilot_batch.py) AC-020–030 kapsamındaki sağlayıcı, gizlilik, rezervasyon ve kesinti davranışlarına ek çevrimdışı kanıt sağlar. 30 sahte yanıt canlı AC-021 kanıtına katılmadı. AC-031 için bağımsız insan değerlendirmesi ve AC-037 için tam kabul açık.

[İlk canlı pilotta](../06-testing/academic-pilot.md#ilk-gerçek-koşu-ve-durma-nedeni) iki B adayı yerel şemadan geçmedi. C zaman aşımı gözlemi açık rezervasyondur. AC-025 için adaylar 0/2, yayımlanan açıklama paydası boş. AC-031 ve AC-037 açık. [Sahte kurtarma deneyi](../../backend/tests/test_pilot_batch.py) gerçek uzlaştırma kanıtı sayılmadı.

[Keşifsel v3](../06-testing/academic-pilot.md#onaylanan-exploratory-v3-protokolü) için [sahte sağlayıcı testleri](../../backend/tests/test_pilot_v3.py) AC-020–030 kapsamında çekimserliği, karar korumasını ve zaman aşımını sınar. AC-025 için çekimserlik şema başarısı değildir. AC-031 bağımsız kalite ve AC-037 nihai kabul açık. V2 ve v3 etiket başarıları birleştirilmez.

[Dördüncü rezervasyon](../06-testing/academic-pilot.md#dördüncü-rezervasyon-ve-teslim-etkisi) EV09-03-B-1, UNCERTAIN / PROVIDER_UNAVAILABLE, 3.568,545 ms. Ön kontrol ve tekrar engeli dahil 80/80 çevrimdışı pilot testi geçti. Dört yer korunuyor, 26 bekliyor. RES-014 pilotu tamamlanamadı. SUC-004–006 açık.

### Aşama 09 Grup 4 kabul izleri

19 Aralık son durumu için [kriter → gereksinimler → kanıt → sonuç](../06-testing/acceptance-status.csv) tablosunu kullanın. Önceki grup satırları tarihsel koşulardır. 68/68 gereksinim ve 39/39 kriter için 87 bağ iki yönde karşılaştırıldı. [Ek kabul testleri](../../backend/tests/test_final_acceptance.py) AC-003, AC-006/007, AC-010, AC-018, AC-023, AC-028 ve AC-029 kanıtlarını genişletti.

[Kabul tablosunda](../06-testing/final-test-evaluation.md#tst-010--kabul-tablosu) 29/39 geçti. Kısmi AC-015/027/028/036, engelli AC-008/024/039, ölçülmeyen AC-025/031, başarısız toplu AC-037. AC-021 önceki kullanıcı kanıtına dayanır. SUC-004–006 açık.

### İleride doldurulacak alanlar

| Alan | Kaydedileceği aşama | Bu teslimdeki durum |
|---|---|---|
| Gereksinim ve AC → tasarım bileşeni, arayüz, karar ve sürüm | Tasarım | DES-001–DES-013 mimari, veri/API, algoritma, AI güvenliği, arayüz ve test planı ilişkileri işlendi. Taban çizgisi kullanıcı incelemesine hazır. |
| Gereksinim ve AC → uygulama modülü, değişiklik ve commit | Uygulama | DEV-001–DEV-015 için yukarıdaki alt kapsam kayıtlı. Diğer uygulama izleri beklemede. |
| AC → test vakası, veri/ortam sürümü ve koşu kimliği | Test hazırlığı ve yürütüm | Test aileleri ve kritik vaka taslakları DES-013’te. Ayrıntılı vakalar, veri/ortam sürümü ve koşu kimliği beklemede. |
| AC → geçme/kalma/engelli durumu, kanıt, tarih ve inceleyen | Test ve kabul | Beklemede |

Gelecekteki kayıtlar gereksinim sürümünü ve AC kimliğini korur. Uygulanabilir ilişki kanıtlandığında doldurulur.

## Çıktılar

Kaynak, kullanıcı akışı, kabul ve tasarım görünümleri ile izlenebilirlik denetimi.

## İlgili gereksinimler ve kararlar

Aday-01–Aday-11 ve ADR-001–ADR-003. İlgili normatif kayıtlar SRS’de bir araya getirilmiştir.

## Doğrulama kriterleri

Her matris kimliği tanımlı olmalı. Aday izi korunmalı, tüm gereksinimler kaynak ve AC’ye bağlı olmalı, sekiz UC ve sekiz US görünmeli. 68 gereksinim ve 39 AC mevcut modül ve diyagram kimliklerine bağlanmalı.

## Sınırlılıklar

Matristeki bağlantılar belge düzeyinde doğrulandı. Tasarım eşleştirmesi kavramsal düzeydedir. DEV-001–DEV-009 için çalıştırılan birim, entegrasyon ve smoke testleri kayıtlıdır. Tam kapsamlı uygulama ve kabul alanları beklemededir.

## Kaynakça

| Kimlik | Kaynak | Kapsam |
|---|---|---|
| RES-009 | [Araştırma ve aday matrisi](../01-domain-research/domain-research-report.md#çıktılar-ve-ilgili-gereksinimler-ve-kararlar) | 73 bulgu, 11 aday |
| REQ-002 | [Gereksinim türetme](requirements-derivation.md) | Adaydan FR’ye |
| REQ-003 | [Fonksiyonel gereksinimler](functional-requirements.md) | 39 FR |
| REQ-004 | [Fonksiyonel olmayan gereksinimler](non-functional-requirements.md) | 15 NFR |
| REQ-005 | [AI gereksinimleri](ai-requirements.md) | 14 AI-R |
| REQ-006 | [Kullanım senaryoları](use-cases.md) | 8 UC |
| REQ-US-006 | [Kullanıcı hikâyeleri](user-stories.md) | 8 US |
| REQ-007 | [Kabul kriterleri](acceptance-criteria.md) | 39 AC |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Yazar / görev |
|---|---|---|---|
| 0.1 | 2026-12-15 | İlk belge incelemeye sunuldu. | REQ-008 |
| 0.2 | 2026-12-15 | 68 gereksinim ve 39 AC mimari modül ve diyagramlara bağlandı. | DES-001–DES-003 |
| 0.3 | 2026-12-15 | 37 kabul kriterine veri, API veya npm algoritması tasarım izi eklendi. | DES-004–DES-006 |
| 0.4 | 2026-12-15 | SPDX, bilgi tabanı ve karar tasarımı için 13 kabul kriteri izi eklendi. Grup 2 doğrulama izleri korundu. | DES-007–DES-009 |
| 0.5 | 2026-12-15 | DES-010–DES-013 ayrıntılı tasarımı, 39 AC test stratejisi ve taban çizgisi bağlantıları eklendi. | DES-010–DES-013 |
| 0.6 | 2026-12-15 | DEV-001–DEV-003 için uygulama ve yerel test izleri eklendi. | DEV-001–DEV-003 |
| 0.7 | 2026-12-15 | Registry erişimi, SPDX normalizasyonu, ayrıştırıcı ve regresyon izleri eklendi. | DEV-004–DEV-006 |
| 0.8 | 2026-12-15 | Bilgi tabanı, CMP vakaları ve kurum politikası test izleri eklendi. | DEV-007–DEV-009 |
| 0.9 | 2026-12-15 | Analiz saklama, sağlayıcı portu ve RAG test izleri eklendi. | DEV-010–DEV-012 |
| 0.10 | 2026-12-16 | Türkçe açıklama, güvenlik ve çekirdek kapsam kanıtları eklendi. | DEV-013–DEV-015 |
| 0.11 | 2026-12-16 | Panel ve form uygulama izleri eklendi. | UI-001–UI-003 |
| 0.12 | 2026-12-16 | Özet, bağımlılık ve politika arayüz izleri eklendi. | UI-004–UI-006 |
| 0.13 | 2026-12-16 | Açıklama, rapor ve geçmiş izleri eklendi. | UI-007–UI-009 |
| 0.14 | 2026-12-16 | Tarayıcı ve regresyon kanıtları bağlandı. | UI-010 |
| 0.15 | 2026-12-17 | İlk entegrasyon kanıtları bağlandı. | INT-001–INT-003 |
| 0.16 | 2026-12-17 | Gemini ve bağlam izleri eklendi. | INT-004–006 |
| 0.17 | 2026-12-17 | Canlı örnek ve entegrasyon testleri bağlandı. | INT-006–009 |
| 0.18 | 2026-12-17 | 39 kabul kriterinin test izi ve açık gözlemleri eklendi. | TST-001–003 |
| 0.19 | 2026-12-17 | Tarayıcı, güvenlik ve gecikme kanıtları ilişkilendirildi. | TST-004–006 |
| 0.20 | 2026-12-17 | Pilot ölçümü ve odak regresyonu bağlandı. | TST-007–009 |
| 0.21 | 2026-12-18 | Keşifsel pilot ile bağımsız kabul ayrıldı. | TST-008–009 |
| 0.22 | 2026-12-18 | Otomatik akademik deney güvenlik kanıtları bağlandı. | TST-008–009 |
| 0.23 | 2026-12-18 | İlk keşifsel pilot retleri ve zaman aşımı bağlandı. | TST-008–009 |
| 0.24 | 2026-12-18 | V3 çekimserlik ve sürüm ayrımı testleri bağlandı. | TST-008–009 |
| 0.25 | 2026-12-18 | Dördüncü rezervasyon ve yayın paydası ayrıldı. | TST-008–009 |
| 0.26 | 2026-12-19 | Kabul durumları, ek testler ve açık izler bağlandı. | TST-010–012 |
