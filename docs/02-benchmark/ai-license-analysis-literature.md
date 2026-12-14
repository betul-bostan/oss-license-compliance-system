# AI destekli lisans analizi literatürü

| Alan | Değer |
|---|---|
| Doküman kimliği | BEN-005 |
| Başlık | AI destekli lisans analizi literatürü |
| Sürüm | 0.1 |
| Durum | İncelemeye hazır |
| Oluşturulma tarihi | 2026-12-14 |
| Güncellenme tarihi | 2026-12-14 |

## Amaç

AI ile lisans metninin yorumlanması, hüküm sınıflandırması, kaynak dayanağı ve bağımlılık uyumluluğu çalışmalarından proje için aktarılabilir yöntemleri belirlemek.

## Kapsam

Yedi yayın incelendi. Bunlar yazılım bağımlılığı uyumluluğu, lisans hükmü sınıflandırması, veri seti lisans yorumu, kod üretiminde lisans bildirimi ve literatür sentezini kapsar.

## Girdiler

Kullanıcının üç başlangıç kaynağı, yazarların erişilebilir sürümleri ve doğrudan yazılım lisansı uyumluluğunu ele alan LARK, LiAgent ve LiDetector çalışmaları. Proje bağlamı için [RAG mimarisi](../01-domain-research/rag-architecture-concept.md) ve [AI değerlendirme planı](../01-domain-research/ai-evaluation-plan.md) kullanıldı.

## Yöntem

Başlangıç DOI’leri ve yazar sürümleri kontrol edildi. Ek yayınlar için yazılım lisansı uyumluluğu, RAG, LLM ve OSS lisans sınıflandırması terimleriyle hedefli tarama yapıldı. Yazar makalesi, açık tam metin ve yazar artefaktları önceliklendirildi. Çalışma bazında ölçüm birimi ve metrik kaydedildi. Sistematik tarama protokolü yürütülmedi.

## Bulgular veya teknik açıklama

### Veri seti ve kod üretimi görevleri

**LicenseGPT — Tan ve diğerleri, FSE Companion 2025, arXiv v2.** Amaç, kamuya açık veri setlerinin ticari kullanımına ilişkin izin, yasak veya belirsizlik ve bunların gerekçelerini yorumlamak. Yazarlar GitHub ve Hugging Face’ten derlenen, uzman etiketli 500 lisansla Chinese-LLaMA tabanlı 7B LawGPT’yi LoRA ile ince ayarladı ve 10 katmanlı çapraz doğrulama kullandı. Uzman yanıtlarına uyumu ölçen Prediction Agreement (PA), anlamsal benzerlik (SS), tekrar ve özgül olmayan yanıt oranları ile yanıt süresi raporlandı. RQ2’de LicenseGPT için PA %64,30, SS %85,80. LawGPT için PA %43,75, Qwen-1.5 için %59,72. Ayrı A/B düzeninde makale 108 ve 6 saniye ortalamaları bildiriyor. Sonuçlar veri seti lisansları, kullanılan istemler ve küçük uzman örneklemiyle sınırlı. Projeye aktarılabilecek yön, uzman etiketi, belirsizlik seçeneği ve karar doğruluğunun dilsel benzerlikten ayrı ölçülmesi. [SRC-154, §§3–6]

**LiCoEval — Xu ve diğerleri, ICSE 2025, arXiv v3.** Amaç, LLM’nin ürettiği kod referansla belirlenen eşiği aşacak kadar benzerse doğru lisans veya telif bilgisi verip vermediğini ölçmek. World of Code sürüm U’dan lisansı belirtilmiş 4.187 Python işlevi seçildi. Yazarlar işlev tamamlama ve ikinci istemle lisans bildirimi alarak GPT-4o, Claude-3.5-Sonnet ve DeepSeek-Coder-V2 dahil 14 modeli değerlendirdi. Benzer çıktı oranı, bu alt kümedeki lisans bildirimi doğruluğu ve bileşik LiCo puanı ayrıdır. Metinde adı geçen üç güçlü kod üretme modelinde eşik üstü benzerlik %0,88–%2,01. GPT-4o için 47 eşik üstü örnekte lisans doğruluğu 0,74. Çift lisanslı örnekler çıkarılmıştır ve örneklemin %62’si Apache-2.0’dır. Benzerlik eşiği lisans veya telif ihlaline ilişkin hukuki karar oluşturmaz. Proje için, modelin bir lisansı ifade etmesinin kaynak doğrulamasının yerini tutmadığını gösterir. [SRC-155, §§III–VI, Tablo IV]

### Lisans sınıflandırması ve literatür

**Montes-Leon, Robles ve Gonzalez-Barahona — JSS 231 (2026), 112628.** Amaç, FOSS lisans tanıma ve sınıflandırma yöntemlerini, araçlarını ve veri setlerini haritalamak. Sistematik derlemenin analiz birimi 50 bilimsel yayındır. Tek bir eğitilen model veya karşılaştırılabilir sınıflandırma metriği yoktur. Yayınların yöntem ve araç dağılımı incelenmiş, örüntü eşleştirme yaygın ve makine öğrenmesi kullanımı görece seyrek bulunmuştur. Derleme kendi örneklem ve seçim kapsamıyla sınırlıdır. Projede kural tabanlı bir baz çizgi ve veri kaynağına duyarlı bir deney tasarımı kullanma gerekçesi sağlar. DOI ve yayıncı tam metnine doğrudan erişilemedi. Yazarların kurumsal depo kaydı ve yayıncı özeti kullanıldı. [SRC-156]–[SRC-157]

**LiSum — Li ve diğerleri, ASE 2023, arXiv v2.** Amaç, OSS lisans metnini özetlemek ve önceden tanımlı hükümleri (örneğin dağıtım) metindeki tutuma göre sınıflandırmak. Choosealicense ve TLDRLegal üzerinden toplanan 210 lisans, özet ve hüküm etiketleriyle kullanıldı. BART-Base ve BART-Large omurgaları özetleme ve sınıflandırma için çok görevli eğitildi. Yazarlar özetlemede dört ölçütün F1 değerinde karşılaştırma modellerine göre en az 5 puan artış ve LiSum-Base için hüküm sınıflandırmasında %95,13 mikro-F1 ile %60,47 makro-F1 raporladı. Küçük örneklem ve önceden belirlenmiş hüküm sınıfları genellenebilirliği sınırlar. Projeye aktarılabilecek yön, hüküm kategorilerinin ayrı ölçülmesi ve az örnekli kategoriler için makro-F1 raporlanmasıdır. [SRC-158, §§V–VIII, Tablolar III–IV]

### Doğrudan yazılım lisansı uyumluluğu

**LiDetector — Xu ve diğerleri, arXiv 2204.10502 ve yazar veri sayfası.** Amaç, standart ve özel OSS lisanslarını okuyup uyumsuzlukları belirlemek. Öğrenmeye dayalı dizi etiketleyici lisans terimlerini çıkarır. Olasılıksal bağlamdan bağımsız dilbilgisi (PCFG) hak ve yükümlülük çıkarımına, yapılandırılmış terimler uyumsuzluk kontrolüne girer. 400 etiketli lisansın 80’i lisans anlama testine ayrılmıştır. 1.846 GitHub projesinden seçilen 200 örnek elle incelenen uyumsuzluk testini oluşturur. Makale terim çıkarmada %93,28 precision, hak/yükümlülük çıkarımında %91,09 accuracy, uyumsuzluk tespitinde %10,06 yanlış pozitif ve %2,56 yanlış negatif oranı bildirir. Proje örneklemi ve kapsamı genelleme sınırıdır. Projeye aktarım, her alt aşama için ayrı ölçüm ve hata türü kaydıdır. [SRC-159], [SRC-160]

**LARK — Ben Khalifa, Ben Messaoud ve Mkaouer, Information and Software Technology 197 (2026), 108164.** Doğrudan yazılım bağımlılıklarında lisans uyumsuzluğu ve atıflı açıklama hedefler. Yazar artefaktı Neo4j bilgi grafı ve GPT-4o ile RAG akışını, özel lisans hükümlerinin çıkarılmasını ve kanıt geri getirmeyi belgeler. Makale özeti 4.000 Python açık kaynak ve 100 tescilli proje üzerinde lisans tespit doğruluğu %98,1 ve uyumluluk F1 değeri %96,2 bildirir. Uzmanların açıklama açıklığı ve faydasına ilişkin puanı 4,8/5 olarak verilir. Bunlar çalışma kapsamına aittir. Python dışı genelleme, tescilli örneklerin yeniden erişimi ve alıntı doğruluğunun bağımsız doğrulanması bu incelemede gösterilemedi. Yayıncıdan tam metin ve Zenodo arşivi erişilemediğinden, ayrıntılar indekslenmiş yayıncı özeti ve yazar deposuyla sınırlı. Aktarılabilecek fikir, lisans maddesini karar gerekçesine bağlamak ve açıklama kalitesini karar doğruluğundan ayrı ölçmektir. [SRC-161], [SRC-162]

**LiAgent — Hidden Licensing Risks in the LLMware Ecosystem, arXiv:2602.10758v1 (2026).** Amaç, OSS bileşeni, model ve veri setinden oluşabilen tedarik zincirlerinde lisans uyuşmazlıklarını incelemek. Bir LLM ajanı metinden 23 tanımlı terimin tutumunu ve destekleyici cümleyi çıkarır. İkinci ajan çelişkili çıktıları yeniden değerlendirir. Yönlü graf üzerindeki ilişkiler için uyumluluk kuralları uygulanır. Değerlendirme 124 OSS, 16 AI lisansı ve sırasıyla 620 ve 176 değiştirilmiş varyantı kapsar. GPT-4o, GPT-4o-Mini, DeepSeek-V3 ve Qwen-Max test edildi. Tablo 6’da DeepSeek-V3 için terim/tutum F1 değeri OSS’de %88, AI lisanslarında %89. Bu değerler uçtan uca uyumluluk doğruluğu olarak kullanılamaz. Önceden tanımlı terimler, yapay varyantlar ve ön baskı statüsü genellemeyi sınırlar. Aktarılabilir yön, destekleyici cümlenin ve çelişki kontrolünün ayrı kaydıdır. [SRC-163, §§5–8, Tablo 6]

### Çalışmalar birlikte nasıl okunmalı?

Veri seti lisans izni, üretilmiş kod atfı, hüküm sınıflandırması, lisans tespiti ve bağımlılık çifti uyumluluğu farklı görevlerdir. PA, mikro/makro-F1, uyumluluk F1 ve eşik üstü benzerlik oranı farklı paydalara sahiptir. Yayınların puanları ortak bir sıralama oluşturmak için kullanılmadı. LARK’ın açıklama puanı da tek başına madde atfının doğruluğunu ölçmez.

## Çıktılar

Projede denenebilecek yöntemler, dosya ve lisans maddesi kökenini saklamak, lisans kuralı sonucunu sabit tutup AI ile gerekçeyi açıklamak, eksik veya çelişkili kaynakta incelemeye yönlendirmek ve karar ile atıf doğruluğunu ayrı ölçmek.

## İlgili gereksinimler ve kararlar

Aday-04 belirsizlik, Aday-08 teknik sonuç/politika ayrımı, Aday-09 kaynak ve veri sürümü, Aday-11 dayanak ve inceleme kaydıyla ilişkilidir. Çalışmalar model veya teknoloji tercihini kesinleştirmez. [Gereksinim adayları](../01-domain-research/domain-research-report.md).

## Doğrulama kriterleri

Her çalışma için görev, yöntem, model veya uygulanamazlık, veri, metrik, yayımlanmış sonuç, sınırlılık ve proje ilişkisi görülebilmeli. Doğrudan uyumluluk çalışmaları atıf veya sınıflandırma görevlerinden ayırt edilebilmeli.

## Sınırlılıklar

Literatür taraması seçicidir. DOI erişim engeli ve LARK tam metin/artefakt sınırlılığı yukarıda işaretlendi. Veri setleri indirilmedi, modeller çalıştırılmadı ve yayımlanan sayılar yeniden üretilmedi.

## Kaynakça

| Kimlik | Kaynak | Sürüm veya kapsam | Erişim |
|---|---|---|---|
| SRC-154 | [LicenseGPT, yazar tam metni](https://arxiv.org/html/2501.00106v2) | arXiv v2, 2026-05-07 | 2026-12-14 |
| SRC-155 | [LiCoEval, yazar tam metni](https://arxiv.org/html/2408.02487v3) | arXiv v3, 2025-02-25 | 2026-12-14 |
| SRC-156 | [FOSS lisans tanıma ve sınıflandırma derlemesi](https://burjcdigital.urjc.es/items/6e456d38-e604-42f7-88f6-21274ab52afb) | Kurumsal depo, JSS 231, DOI 10.1016/j.jss.2025.112628 | 2026-12-14 |
| SRC-157 | [FOSS lisans derlemesi, yayıncı kaydı](https://www.sciencedirect.com/science/article/pii/S0164121225002973) | İndekslenmiş özet, JSS 231 (2026) | 2026-12-14 |
| SRC-158 | [LiSum, yazar tam metni](https://arxiv.org/pdf/2309.05074v2) | arXiv v2, ASE 2023 | 2026-12-14 |
| SRC-159 | [LiDetector, yazar makalesi](https://arxiv.org/abs/2204.10502) | arXiv:2204.10502 | 2026-12-14 |
| SRC-160 | [LiDetector, yazar veri ve replikasyon sayfası](https://sites.google.com/view/lidetector/home) | Yaşayan artefakt sayfası | 2026-12-14 |
| SRC-161 | [LARK, yayıncı kaydı](https://www.sciencedirect.com/science/article/abs/pii/S0950584926001539) | İndekslenmiş özet, IST 197 (2026), DOI 10.1016/j.infsof.2026.108164 | 2026-12-14 |
| SRC-162 | [LARK, yazar artefaktı](https://github.com/ilyes-bk/LARK-Python-Specialized-License-Analysis-with-RAG-and-Knowledge-Graphs) | Yaşayan depo | 2026-12-14 |
| SRC-163 | [Hidden Licensing Risks in the LLMware Ecosystem](https://arxiv.org/html/2602.10758v1) | arXiv v1 (2026) | 2026-12-14 |

## Değişiklik geçmişi

| Sürüm | Tarih | Değişiklik | Yazar / görev |
|---|---|---|---|
| 0.1 | 2026-12-14 | İlk belge incelemeye hazırlandı. | BEN-005 |
