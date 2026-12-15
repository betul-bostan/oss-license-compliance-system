# Proje başarı kriterleri

| Alan | Değer |
|---|---|
| Doküman kimliği | SCP-CRIT-007 |
| Başlık | Proje başarı kriterleri |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-15 |
| Güncellenme tarihi | 2026-12-15 |

## Amaç

Akademik MVP için gözlenebilir kabul hedeflerini, paydalarını ve ölçüm sınırlarını tanımlamak.

## Kapsam

Zorunlu kabul ve kural testleri, yanlış güvenli karar, AI şema ve kaynak denetimi, çekirdek test kapsamı, sunum ve açık işletim eşikleri.

## Girdiler

SCP-001, SCP-006, CR-001, risk kaydı ve RES-014 değerlendirme yöntemi.

## Yöntem

Test kimlikleri, zorunlu senaryolar, sınıf dağılımı, çalışma sürümleri ve paydalar yürütümden önce dondurulur. Referans sonuçları, uygulama çıktısından bağımsız olarak lisans maddesi ve temsili politikayla kontrol edilir. Başarı oranları yuvarlanmamış sayılardan hesaplanır.

## Bulgular veya teknik açıklama

### Nicel hedefler

| Kimlik | Önerilen hedef | Ölçüm ve payda | Açıklama ve sınır |
|---|---|---|---|
| SUC-001 | Zorunlu kabul testlerinde %100 | Son kayıtlı kabul koşusunda geçen zorunlu vaka / dondurulmuş zorunlu kabul vakalarının tamamı. | Atlanan, engellenen, çalıştırılmayan veya başarısız test geçmez. Çekirdek akış, geçmiş, hata ve kesinti senaryoları dahildir. |
| SUC-002 | Zorunlu kural testlerinde %100 | Beklenen teknik etiket, kurum etiketi ve gerekli kanıtı birlikte veren zorunlu kural vakası / dondurulmuş zorunlu kural vakalarının tamamı. | Sürümler, yön, bağlam, istisna ve bilinmeyen örnekler yer alır. Başarı sadece kapsanan kurallar içindir. |
| SUC-003 | Tanımlı kümede 0 yanlış güvenli karar | Referansı `DENY` veya `REVIEW` iken görünen politika sonucu `ALLOW` olan deneme sayılır. Oran paydası bu iki referans sınıfındaki tüm planlı denemelerdir. | Toplam, sınıf başına destek ve yanıt kapsamı ayrıca raporlanır. Bir arızanın güvenli çekimserlik sayılması için görünebilir inceleme sonucu gerekir. Örneklem dışı güvence sonucu çıkarılmaz. |
| SUC-004 | Kabul edilen AI çıktılarında %100 şema doğrulaması | Sürümü kayıtlı bağımsız şema denetiminden geçen yayımlanmış AI çıktısı / yayımlanmış AI çıktılarının tamamı. | Geçersiz örneklerin yayımlanmadığı ayrı negatif testle kontrol edilir. Reddedilen, eksik ve kesintide alınamayan yanıtlar ayrıca sayılır. |
| SUC-005 | En az %95 kaynak doğruluğu | Doğru lisans, sürüm, madde ve ilgili iddiaya destek veren atıf / kabul edilen AI açıklamalarındaki tüm iddia–atıf çiftleri. | Bir iddianın her atfı ayrı kontrol edilir. Bozuk, yanlış sürümlü veya ilgisiz atıf hatadır. Atıfsız iddia SUC-006’da saptanır. |
| SUC-006 | En az %90 kaynağa dayalılık | Doğrulanmış sunulan kaynaklarla gerçekten desteklenen denetlenebilir lisans iddiası / kabul edilen açıklamalardaki bütün denetlenebilir lisans iddiaları. | Atıfsız ya da dolaylı biçimde çelişen iddia paya girmez. İddia birimleri ve uyuşmazlık çözümü ölçüm öncesinde tanımlanır. |
| SUC-007 | En az %80 çekirdek test kapsamı | Zorunlu çekirdek testlerinde yürütülen çalıştırılabilir kaynak satırı / önceden tanımlanmış çekirdek modüllerdeki tüm çalıştırılabilir kaynak satırları. | Çekirdek, ayrıştırma, SPDX, kural ve politika değerlendirme ve açıklama doğrulamasını kapsar. Üretilen dosya ve dış bağımlılık hariç tutulur. Satır kapsamı dal kapsamı veya doğruluğu kanıtlamaz. Araç ve sürüm uygulama aşamasında kayıt edilir. |

Paydası sıfır olan bir sonuç **ölçülemedi** olarak yazılır. AI açıklama kapsaması, planlı uygun vakalarda yayımlanan açıklama oranı ve red nedenleriyle birlikte gösterilir. Bu sayede çıktı yayımlamayan bir yol şema, kaynak veya dayalılık hedefini karşıladı sayılmaz. Her sonuçta pay, payda ve tekrar sayısı verilir. Yapay tekrarlar bağımsız yeni vaka olarak sayılmaz. Değerlendirme vakaları ve beklenen yanıtları üretim istemi ve RAG dizininden ayrı tutulur.

### Akademik teslim ve açık eşikler

Öğrenci, çalışan örnek akışta girdi, kural kararı, atıf ve kesinti davranışını gösterebilmeli. Kullanılan teknolojilerin çalışma mantığı ve seçim gerekçesi 10–15 dakikalık sunumda açıklanmalı. Kanıt olarak sürümlü test raporu, teknoloji envanteri ve prova kaydı beklenir.

Teslim takvimi, ayrılabilir çalışma süresi, yanıt süresi hedefi ve harcama üst sınırı doğrulama ve kullanıcı onayı bekler. Gecikme ve maliyet için deneme sayısı, hata ve yeniden deneme, model, tarife ve ücretlendirilen tokenlar kaydedilir. Tarihli maliyet senaryoları tahmindir.

## Çıktılar

Yedi nicel hedef, kanıt ve ölçüm kuralları ve açık eşiklerin listesi.

## İlgili gereksinimler ve kararlar

CR-001, Aday-04, Aday-08, Aday-09 ve Aday-11. RSK-001, RSK-004–RSK-013 için ilgili ölçüm ve kabul bağları [taban çizgisinde](scope-and-technology-baseline.md) izlenir.

## Doğrulama kriterleri

Her ölçütün eşik, payda ve başarısızlık/ölçülememe koşulu görülmeli. Hedefler uygulama ve değerlendirme sonuçlarından ayrı tutulmalı.

## Sınırlılıklar

Test kümesi, kapsama aracı ve vaka sayısı kesinleşmedi. Bu görevde test, model ölçümü veya faturalandırma gözlemi yapılmadı.

## Kaynakça

| Kayıt | Kaynak | Kapsam |
|---|---|---|
| SCP-006 | [MVP kapsamı](mvp-scope-definition.md) | Gelecekteki kabul kanıtları |
| RES-014 | [AI değerlendirme planı](../01-domain-research/ai-evaluation-plan.md) | Deney ve yanlış güvenli oranı |
| RES-014 | [AI güvenilirliği ve ölçüm sözlüğü](../01-domain-research/ai-reliability-and-evaluation.md) | Atıf ve dayalılık |
| CR-001 | [Akademik AI ve sunum beklentisi](../00-project-management/change-requests/CR-001-ai-integration.md) | Teslim ölçütü |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Yazar / görev |
|---|---|---|---|
| 0.1 | 2026-12-15 | İlk belge incelemeye sunuldu. | SCP-007 |
