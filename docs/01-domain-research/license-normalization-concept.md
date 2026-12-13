# Kavramsal Lisans Normalizasyonu

| Alan | Değer |
|---|---|
| Doküman kimliği | RES-NRM-005 |
| Başlık | Kavramsal Lisans Normalizasyonu |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-13 |
| Güncellenme tarihi | 2026-12-13 |

## Amaç ve kapsam

Ham bildirimin kanıtını koruyarak, biçim, kimlik ve metin eşleştirmesi sonuçlarını tekrarlanabilir biçimde kaydetmek. Araştırma grameri SPDX 3.0.1, karşılaştırma profili 2.3.1 ve veri sürümü License List v3.29.0’dır.

## Girdiler ve yöntem

[SPDX ifade analizi](spdx-expression-analysis.md), [RES-005 kaynakları](spdx-and-osi.md#kaynakça) ve [RES-004 kanıt ayrımı](license-compatibility.md). Önce girdi türü belirlenir. Açık SPDX ifadesi gramerle değerlendirilir. Ad eşleme sözlüğü güvenilir tam ad ve sürümü arar. Tam lisans metni, resmî şablon ve Ek C kurallarıyla karşılaştırılır. Bir adın bulunması tek başına tam metin eşleşmesini sağlamaz.

## Bulgular ve teknik açıklama

| Alan | Önerilen kayıt |
|---|---|
| Ham bildirim | Gelen değer değiştirilmeden saklanır. |
| Standart ifade | Kanonik kimlik ve gruplama ile güvenilir dönüşüm. Geçersiz veya çözülememiş girdilerde gerekçesiyle boş kalabilir. Geçerli özel referansların çözümleme durumu ayrıca kaydedilir. |
| Kanıt kaynağı | Paket ve sürüm, kapsam, manifest alanı veya dosya yolu, konum, mümkünse kaynak sürüm kimliği. Ayrı kaynaklar örtük AND/OR’a çevrilmez. |
| Eşleştirme yöntemi | İfade grameri, sabit kimlik sözlüğü, denetlenmiş ad tablosu, Ek C tam metin eşleştirmesi veya insan incelemesi. |
| Belirsizlik | Eksik, belirsiz, geçersiz, çelişkili, çözümlenmemiş özel referans gibi ayrı durum ve nedenler. |
| Eski kimlik | Ham eski kimlik, kullanımdan kaldırılma durumu, doğrulanmış güncel karşılık ve dönüşüm dayanağı. |
| SPDX veri sürümü | License List etiketi ve kullanılan eşleştirme profili ayrı alanlar. Gerekirse veri içeriği özeti ve sözlük sürümü de kaydedilir. |

Kanonikleştirme harf ve gruplama yazımını düzenleyebilir. Eski SPDX kimliği ile serbest metindeki kısaltma farklı girdilerdir. Örneğin listede eski `GPL-2.0` kimliği ile anlamı belirsiz `GNU GPL` aynı işlemden geçirilmez. Özel lisansın metni veya izin ekinin kapsamı çözülemezse nihaî değerlendirme incelemeye kalır. Eksik veri, geçersiz sözdizimi ve çelişkili kanıt farklı rapor gerekçeleri taşır. Bir lisans metni eşleşmesi, lisansın o bileşene uygulandığının dosya kapsamıyla birlikte doğrulanmasını gerektirir (SRC-022, SRC-041, SRC-044).

### Gelecekteki test adayları

Beklenen sonuçlar temsili test vakalarıdır. Varsayılan profil 3.0.1’dir. Aksi belirtilmedikçe örnek bir bileşene ait lisans bildirimi olarak ele alınır.

| Kimlik | Ham girdi veya kanıt | Sınıf | Beklenen sonuç | Dayanak |
|---|---|---|---|---|
| NRM-001 | `MIT` | Geçerli | `MIT`. Liste kimliği eşleşir. | SRC-041, SRC-022 |
| NRM-002 | `mIt` | Geçerli | `MIT`. Büyük/küçük harf farkı kimliği değiştirmez. | SRC-041, SRC-022 |
| NRM-003 | `Apache License, Version 2.0` | Ad eşleşmesi adayı | Sürümlü ad sözlüğünde `Apache-2.0` adayı. Tam metin doğrulandı olarak işaretlenmez. | SRC-022, SRC-044 |
| NRM-004 | `MIT OR BSD-3-Clause` | Geçerli bileşik | OR kökü ve iki yaprak. Bildirim korunur, dağıtım kararı alınırken dal seçilir. | SRC-041 |
| NRM-005 | `MIT AND Apache-2.0` | Geçerli bileşik | AND kökü. İki dal da değerlendirilir. | SRC-041 |
| NRM-006 | `(MIT OR BSD-3-Clause) AND Apache-2.0` | Geçerli bileşik | AND kökü, solda OR ve sağda Apache-2.0. | SRC-041 |
| NRM-007 | `MIT OR BSD-3-Clause AND Apache-2.0` | Geçerli bileşik | OR kökü, sağda AND. Önceki senaryodan farklı AST. | SRC-041 |
| NRM-008 | `MIT or Apache-2.0` | Profile bağlı | 3.0.1 geçerli ve çıktı `MIT OR Apache-2.0`. 2.3.1 büyük harfli operatör bekler. | SRC-041, SRC-042 |
| NRM-009 | `MIT Or Apache-2.0` | Geçersiz | Karışık harfli operatör işaretlenir. Standart ifade üretilmez. | SRC-041, SRC-042 |
| NRM-010 | `GPL-2.0-only WITH linux-syscall-note` | Geçerli ve ekli | `GPL-2.0-only WITH Linux-syscall-note`. İstisnanın somut kapsamı ayrıca doğrulanır. | SRC-041, SRC-022, RES-002 |
| NRM-011 | `(MIT OR BSD-3-Clause) WITH Linux-syscall-note` | Geçersiz | WITH solunda bileşik ifade. İstisna otomatik olarak dallara dağıtılmaz. | SRC-041 |
| NRM-012 | `CDDL-1.0+` | Geçerli | + sürüm seçeneği olarak saklanır. Otomatik yeni sürüm seçilmez. | SRC-041, SRC-022 |
| NRM-013 | `CDDL-1.0 +` | Geçersiz | + öncesindeki boşluk raporlanır. | SRC-041 |
| NRM-014 | `GPL-2.0` | Eski kimlik | v3.29.0 eski SPDX kimliği bağlamında `GPL-2.0-only` öner. Ham bildirimi koru. | SRC-022, RES-002 |
| NRM-015 | `GPL-2.0+` | Eski kimlikli ifade | Eski SPDX gösteriminde `GPL-2.0-or-later` öner. Sürüm seçeneği korunur. | SRC-022, RES-002 |
| NRM-016 | `BSD License` | Belirsiz | BSD ailesinden varyant seçilmez. İlgili sürümün metni aranır. | SRC-018, RES-003 |
| NRM-017 | `GNU GPL` | Belirsiz | Sürüm ve only/or-later seçilemez. Dosya bildirimi aranır. | SRC-022, RES-002 |
| NRM-018 | `LicenseRef-PartnerTerms ve bağlı tam metin` | Geçerli özel referans | Belge kapsamı ve referans metni saklanır. Liste kimliği veya onay çıkarılmaz. | SRC-041 |
| NRM-019 | `DocumentRef-Partner:LicenseRef-Terms ve erişilemeyen belge` | Çözümlenemeyen referans | Sözdizimi geçerli kalır. Metin kanıtı ve değerlendirme incelemeye gider. | SRC-041 |
| NRM-020 | `MIT WITH AdditionRef-LocalTerms ve bağlı ek` | Profile bağlı | 3.0.1 geçerli ve ek metin saklanır. 2.3.1’de bu sağ operand geçersizdir. | SRC-041, SRC-042 |
| NRM-021 | `MIT AND` | Geçersiz | Eksik sağ operand. Standart ifade üretilmez. | SRC-041 |
| NRM-022 | `(MIT OR Apache-2.0` | Geçersiz | Kapanış parantezi eksik. Standart ifade üretilmez. | SRC-041 |
| NRM-023 | `Aynı kapsama ilişkin manifest MIT ve LICENSE içinde Apache-2.0` | Çelişkili kanıt | İki kaynak ayrı kaydedilir. İnceleme yapılmadan birleşik OR üretilmez. | SRC-044, RES-004 |
| NRM-024 | `Boş manifest lisans alanı ve başka kanıt yok` | Eksik kanıt | Standart ifade yok. İncelemeye yönlendir, serbest kullanım sonucu çıkarma. | RES-001, RES-004 |
| NRM-025 | `Yalnız şablonda değiştirilebilir hak sahibi alanı farklı, tam MIT metni` | Tam metin eşleşmesi adayı | Ek C’ye göre kalan metin ve koşullar eşleşirse MIT tespit et. Özgün hak sahibi bildirimi kanıtta tutulur. | SRC-022, SRC-044 |
| NRM-026 | `MIT metnine ticari kullanım yasağı eklenmiş` | Farklı koşul veya özel lisans | Ek hükmü koru ve kapsamı manuel incele. Standart MIT eşleşmesi üretme. | SRC-044 |

## Çıktılar ve ilgili gereksinimler ve kararlar

Kavramsal kayıt alanları ve 26 test adayı Aday-01, Aday-02, Aday-04, Aday-08–Aday-11 ile ilişkilidir. Ayrıştırma, kanıt çözümleme ve izin kararı farklı doğrulama adımlarıdır.

## Doğrulama kriterleri

Senaryolar geçerli, geçersiz, bileşik, eski, özel, çelişkili ve eksik bildirimleri kapsamalı. Eski kimlik ve istisna kayıtları sabit veride doğrulanabilir olmalı. Geçerli sözdizimi ile çözümlenmiş kanıtın ayrımı korunmalı.

## Sınırlılıklar

Test adayları çalıştırılmadı. Metin şablonlarının işlenmesi, hata raporları ve kanıt önceliği uygulama tasarımında değerlendirilecektir.

## Kaynakça

[RES-005 kaynak ve erişim kayıtları](spdx-and-osi.md#kaynakça).

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Görev |
|---|---|---|---|
| 0.1 | 2026-12-13 | Araştırma çıktısı incelemeye sunuldu. | RES-005 |
