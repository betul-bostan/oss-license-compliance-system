# SPDX ve CycloneDX SBOM Karşılaştırması

| Alan | Değer |
|---|---|
| Doküman kimliği | RES-SBOM-007 |
| Başlık | SPDX ve CycloneDX SBOM Karşılaştırması |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-14 |
| Güncellenme tarihi | 2026-12-14 |

## Amaç ve kapsam

Ortak bir bileşen kaydını iki SBOM biçimiyle ilişkilendirmek. Karşılaştırma SPDX 2.3.1 belge metni ve CycloneDX 1.6 JSON ile sınırlıdır. RES-005’teki SPDX 3.0.1 ifade grameri, burada ele alınan SPDX belge biçimi için ayrı bir sürüm konusudur.

## Girdiler ve yöntem

[Ana araştırma kaynakçası](sca-and-sbom.md#kaynakça). SPDX §§7, 11 ve CycloneDX 1.6 JSON referansı, bileşen ve ilişkiler için incelendi (SRC-066–SRC-068).

## Bulgular ve teknik açıklama

| Boyut | SPDX 2.3 | CycloneDX 1.6 JSON |
|---|---|---|
| Bileşen | `packages`, paket `SPDXID`, ad, sürüm, sağlandığı yerde dış referans ve sağlama bilgisi (SRC-066 §7). | `components`, `bom-ref`, ad, sürüm ve varsa `purl`, `hashes` (SRC-068). |
| Graf | `relationships` kayıtları, `DEPENDS_ON` ve ilgili yönlü ilişki tipleri. Belgenin kök paketi `DESCRIBES` ile ilişkilendirilebilir (SRC-067 §11). | `dependencies` içinde `ref` ve `dependsOn`. Kök için `metadata.component` kullanılabilir. Referanslar bileşen kayıtlarına çözülür (SRC-068). |
| Lisans | `licenseDeclared` ve `licenseConcluded` farklı alanlardır. Lisans yorumları farkı açıklayabilir (SRC-066 §§7.13–7.16). | Bileşenin `licenses` alanı lisans kayıtlarını veya SPDX ifadesini taşır. `evidence.licenses` kanıtı ayrı kaydedebilir. Profilin izin verdiği `acknowledgement` bağlamı korunur (SRC-068). |
| Belirsizlik | Belirlenemeyen durum için ilgili alanın izin verdiği `NOASSERTION` kullanılabilir. `NONE` ilgili alanın anlamına göre farklı bir beyandır (SRC-066 §§7.13–7.15). | Bilinmeyen lisans için hayalî kimlik yazılmaz. İsteğe bağlı veri yoksa boşluk ve neden kaynak analiz raporunda saklanır (SRC-068). |
| Araç örneği | npm CLI v11 örneği SPDX-2.3 gösterir (SRC-054). | Aynı kılavuzdaki CycloneDX örneği 1.5’tir. Tablo, 1.6 referansına dayanır. Çıktı üretilirse araç ve biçim sürümü birlikte doğrulanmalıdır (SRC-054, SRC-068). |

Temsili `uygulama → kutuphane-a 1.2.0` kenarı her iki biçimde kök ve çocuk referansıyla temsil edilebilir. Paket yayımlayıcısı MIT bildirmiş ancak ilgili artefakt incelenmemişse ilan edilen ifade ve inceleme durumu ayrı taşınır. Dış kayıt servisine ait bir alanı aktarırken SPDX §7.15’in paket içindeki lisans bildirimi kapsamı kontrol edilir. Dönüştürme sırasında eşdeğeri bulunmayan alan kaynak raporda korunur.

## Çıktılar ve ilgili gereksinimler ve kararlar

Biçim karşılaştırması Aday-01, Aday-07, Aday-09 ve Aday-11 için alan eşleme girdisi sağlar. Bir dışa aktarım yolu seçildiğinde şema geçerliliği, referans bütünlüğü, lisans ifadesi ve eksik veri aktarımı ayrı doğrulanacaktır.

## Doğrulama kriterleri

Belge biçimi ile lisans ifade sürümü ayırt edilir. Kök, kenar, lisans ve kanıtın kaydedildiği alan kaynakla ilişkilidir.

## Sınırlılıklar

Şema ve dışa aktarım testleri planlanmıştır. Örnek paketlerde gerçek SBOM üretilmedi veya dönüştürülmedi.

## Kaynakça

[RES-007 kaynak ve erişim kayıtları](sca-and-sbom.md#kaynakça).

## Değişiklik geçmişi

| Sürüm | Tarih | Açıklama | Görev |
|---|---|---|---|
| 0.1 | 2026-12-14 | İlk araştırma çıktısı incelemeye sunuldu. | RES-007 |
