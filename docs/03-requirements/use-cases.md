# Kullanım senaryoları

| Alan | Değer |
|---|---|
| Doküman kimliği | REQ-006 |
| Başlık | Kullanım senaryoları |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

## Amaç

MVP etkileşimlerini aktör, giriş koşulu, akış ve sonuç üzerinden belgelemek.

## Kapsam

Girdi, hata, lisans, kurum politikası, AI, rapor ve geçmiş. Paydaş rolü tek başına uygulama yetkisi tanımlamaz.

## Girdiler

REQ-001, REQ-003–REQ-005 ve SCP-009.

## Yöntem

Birincil geliştirici akışı ve ikincil inceleme ihtiyaçları sekiz senaryoda birleştirildi.

## Bulgular veya teknik açıklama

### UC-001 — npm girdilerini analiz etme

| Alan | Değer |
|---|---|
| Aktör | Yazılım geliştiricisi |
| Amaç | Paketleri ve sürüm kanıtını görmek. |
| Ön koşullar | Desteklenen manifest veya v2/v3 kök kilit dosyası var. |
| Tetikleyici | Dosya gönderilir. |
| Temel akış | Dosyalar doğrulanır. Uyumlu girdilerden beyanlar, kilitli sürümler ve bilinen ilişkiler çıkarılır. İstenirse genel registry tam sürüm kanıtı eklenir. |
| Alternatif akış | Yalnız manifestte sürüm aralığı ve bilinmeyen dolaylı kapsam, yalnız kilitte manifest uyumu bilinmeyen envanter gösterilir. |
| Hata akışı | Dosyalar uyuşmazsa birleştirilmez. Registry kesintisinde statik envanter korunur. Geçersiz giriş UC-002’ye gider. |
| Son koşullar | Girdi modu, envanter ve eksik kapsam görünür. |
| İzlenebilirlik | FR-002–FR-006, FR-008–FR-013, FR-034, NFR-001, NFR-003, NFR-005 |

### UC-002 — Geçersiz dosyayı düzeltme

| Alan | Değer |
|---|---|
| Aktör | Yazılım geliştiricisi |
| Amaç | Girdi hatasını bulup geçerli dosyayla devam etmek. |
| Ön koşullar | Yükleme görünümü açıktır. |
| Tetikleyici | Bozuk JSON, hatalı şema veya desteklenmeyen kilit gönderilir. |
| Temel akış | Sistem dosyaya özgü Türkçe gerekçeyi gösterir. |
| Alternatif akış | Kilit geçersiz ve manifest geçerliyse sınırlı manifest analizi yapılır. |
| Hata akışı | Geçerli girdi kalmadığında analiz başlatılmaz. |
| Son koşullar | Geçersiz dosya çözülmüş envanter olarak kullanılmaz. |
| İzlenebilirlik | FR-001, FR-003, FR-007, FR-034, NFR-002, NFR-005 |

### UC-003 — Belirsiz lisansı inceleme

| Alan | Değer |
|---|---|
| Aktör | Yazılım geliştiricisi, OSS Governance ekibi |
| Amaç | Belirsiz veya çelişkili lisansın dayanağını görmek. |
| Ön koşullar | Envanterde incelenebilir bir paket vardır. |
| Tetikleyici | Kullanıcı lisans bulgusunu açar. |
| Temel akış | Sistem ham beyanı, varsa SPDX ifadesini, paket sürümünü ve kaynakları gösterir. |
| Alternatif akış | Çelişen beyanlar birlikte görünür. Desteklenmeyen lisans açıkça işaretlenir. |
| Hata akışı | Kanıt yetersizse teknik sonuç UNKNOWN olur ve gerekçe gösterilir. |
| Son koşullar | Kullanıcı ek kanıt gereksinimini görür. |
| İzlenebilirlik | FR-014–FR-019, FR-023, FR-035, NFR-004, NFR-012 |

### UC-004 — Politika riskini inceleme

| Alan | Değer |
|---|---|
| Aktör | Yazılım geliştiricisi, ekip lideri, OSS Governance ekibi |
| Amaç | Teknik bulgu ile kurum kararı arasındaki ilişkiyi değerlendirmek. |
| Ön koşullar | Analiz ve sürümlü örnek politika vardır. |
| Tetikleyici | Kullanıcı politika sonucunu inceler. |
| Temel akış | Kullanım bağlamına dayalı teknik sonuç ve ayrı ALLOW, DENY veya REVIEW alanı dayanaklarıyla gösterilir. |
| Alternatif akış | Kanıt eksik ve uygulanabilir doğrulanmış yasak yoksa REVIEW, doğrulanmış yasak varsa DENY gösterilebilir. |
| Hata akışı | Gerekli bağlam veya kural yoksa teknik sonuç UNKNOWN kalır. Teslim kanıtı yoksa yükümlülük ifası doğrulanmadı görünür. |
| Son koşullar | Kural/politika sürümleri ve gerekçeler ayrı incelenebilir. |
| İzlenebilirlik | FR-021–FR-028, FR-035, NFR-004, NFR-012 |

### UC-005 — Kaynaklı AI açıklamasını okuma

| Alan | Değer |
|---|---|
| Aktör | Yazılım geliştiricisi |
| Amaç | Teknik bulgunun kaynak destekli Türkçe gerekçesini anlamak. |
| Ön koşullar | Teknik sonuç ve kaynak vardır, canlı kullanım koşulları doğrulanmıştır. |
| Tetikleyici | Kullanıcı açıklama ister. |
| Temel akış | Eşleşen pasaj getirilir. Etkin sağlayıcıdan gelen şemalı açıklama ve atıflar doğrulanıp ayrı alanda gösterilir. |
| Alternatif akış | Bağlam sınırında yalnız denetlenebilir pasajlar kullanılır. Gerekli kanıt sığmazsa UC-006 uygulanır. |
| Hata akışı | Geçersiz yanıt veya yanlış atıf reddedilir. Temel rapor korunur. |
| Son koşullar | Teknik sonuç ve kurum kararı değişmeden kalır. |
| İzlenebilirlik | FR-029–FR-033, NFR-011, NFR-013–NFR-015, AI-R-001–AI-R-012 |

### UC-006 — AI kesintisinde devam etme

| Alan | Değer |
|---|---|
| Aktör | Yazılım geliştiricisi |
| Amaç | AI kullanılamadığında temel raporu okumak. |
| Ön koşullar | Deterministik sonuç hazırdır. |
| Tetikleyici | Açıklama yolu erişim, kota, kaynak ya da doğrulama nedeniyle tamamlanamaz. |
| Temel akış | Sistem AI durumunu ve gerekçeyi gösterir. Kullanıcı teknik ve politika sonuçlarına erişir. |
| Alternatif akış | Bütçe veya erişim koşulu açıkken sağlayıcı çağrısı başlatılmaz. |
| Hata akışı | Zaman aşımı veya geçersiz çıkışta açıklama yayımlanmaz ve başka sağlayıcıya otomatik aktarım yapılmaz. |
| Son koşullar | Temel rapor ve önceki kararlar korunur. |
| İzlenebilirlik | FR-031–FR-033, FR-035–FR-036, NFR-003, NFR-013, AI-R-002, AI-R-004, AI-R-009–AI-R-010, AI-R-013–AI-R-014 |

### UC-007 — Analiz raporunu inceleme

| Alan | Değer |
|---|---|
| Aktör | Yazılım geliştiricisi, ekip lideri |
| Amaç | Kapsam, lisans kanıtı ve kararları tek raporda görmek. |
| Ön koşullar | Tam veya kısmi analiz üretilmiştir. |
| Tetikleyici | Kullanıcı raporu açar. |
| Temel akış | Analiz kimliği, paket ve sürüm kanıtı, teknik durum, politika kararı ve varsa doğrulanmış AI açıklaması ayrı gösterilir. |
| Alternatif akış | Kısmi sonuçta eksik metadata, kesinleşmeyen sürüm veya bulunmayan pasaj belirtilir. |
| Hata akışı | Analiz kaydı kullanılamıyorsa durum bildirilir. |
| Son koşullar | Rapor dayanakları ve eksikleri yeniden incelenebilir. |
| İzlenebilirlik | FR-015, FR-028, FR-035–FR-036, NFR-005, NFR-012 |

### UC-008 — Analiz geçmişini açma

| Alan | Değer |
|---|---|
| Aktör | Yazılım geliştiricisi, araştırmacı |
| Amaç | Önceki analizin o tarihteki kanıt ve kararlarını görmek. |
| Ön koşullar | Geçmiş görünümü erişilebilirdir. |
| Tetikleyici | Kullanıcı geçmişi açar ve varsa bir kayıt seçer. |
| Temel akış | Sistem kimlik ve zamanla kayıtları listeler. Seçilen rapor, kaydedilen kural, politika ve kanıt sürümleriyle açılır. |
| Alternatif akış | Geçmiş boşsa durum bildirimi gösterilir. Güncel politika değişse de geçmiş kendi sürümüyle okunur. |
| Hata akışı | Kayıt bulunamazsa hata gösterilir ve yerine başka rapor açılmaz. |
| Son koşullar | Eski sonuç sessizce yeniden hesaplanmaz. |
| İzlenebilirlik | FR-036–FR-039, NFR-005, NFR-012 |

## Çıktılar

Sekiz kullanım senaryosu ve ilişkili [kullanıcı hikâyeleri](user-stories.md).

## İlgili gereksinimler ve kararlar

REQ-003–REQ-005, ADR-001, ADR-003 ve onaylı SCP-009.

## Doğrulama kriterleri

Her senaryoda aktör, amaç, koşullar, tetikleyici, üç akış, sonuç ve geçerli gereksinim izi bulunmalı.

## Sınırlılıklar

Senaryolar planlanmıştır. Nihai kabul kriterleri REQ-007’ye aittir.

## Kaynakça

| Kimlik | Kaynak | Kapsam |
|---|---|---|
| REQ-001 | [Kullanıcı rolleri](stakeholder-and-user-analysis.md) | Birincil ve ikincil kullanıcı |
| REQ-003 | [Fonksiyonel gereksinimler](functional-requirements.md) | 39 FR |
| REQ-004 | [Fonksiyonel olmayan gereksinimler](non-functional-requirements.md) | 15 NFR |
| REQ-005 | [AI gereksinimleri](ai-requirements.md) | 14 AI-R |
| SCP-009 | [Kapsam](scope-and-technology-baseline.md) | Onaylanan MVP |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Yazar / görev |
|---|---|---|---|
| 0.1 | 2026-12-15 | İlk belge incelemeye sunuldu. | REQ-006 |
