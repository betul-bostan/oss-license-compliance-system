# CR-001 — Yapay Zekâ Entegrasyonu ve Teknoloji Öğrenme Planı

| Alan | Değer |
|---|---|
| Doküman kimliği | CR-001 |
| Sürüm | 0.1.0 |
| Durum | Akademik beklentiler kaydedildi, teknik kararlar açık |
| Oluşturulma tarihi | 2026-12-14 |
| Güncellenme tarihi | 2026-12-14 |
| Değişiklik kaynağı | Öğretim elemanıyla 14 Aralık 2026 tarihinde yapılan görüşme, proje öğrencisinin aktarımı |

## Gerekçe

Öğretim elemanı uygulamaya yapay zekâ entegre edilmesini ve sunumda kullanılan bütün teknolojilerin açıklanmasını istedi. Öğrenci bu teknolojilerin çalışma mantığını, seçilme nedenlerini ve sistemdeki yerlerini açıklayabilmelidir.

## Kapsam etkisi

Manifest analizi, lisans eşleştirme ve raporlama mevcut çekirdek kapsamdır. Yapay zekâ entegrasyonu akademik teslim beklentisine eklendi. Entegrasyonun hangi kullanıcı senaryosunu destekleyeceği, MVP’deki yeri ve kabul ölçütleri araştırma, yapılabilirlik ve gereksinim aşamalarında belirlenecek.

[Araştırma planındaki](../../01-domain-research/research-plan.md) RES-010–RES-014, RES-007 sonrasında ve RES-008 ile RES-009 öncesinde yürütülecek. Seçim kesinleştiğinde, kullanılan her teknoloji için [öğrenme şablonundan](../../templates/technology-study-template.md) ayrı bir belge oluşturulacak. Dil, framework, depolama, çalışma ortamı, model veya servis ve yardımcı araçlar sunum hazırlığında kullanılan teknoloji envanteriyle karşılaştırılacak.

## Teknik etkiler

Araştırılacak öneri **kural tabanlı analiz + büyük dil modeli (LLM) + erişim destekli üretim (RAG)** yaklaşımıdır. Kural tabanlı bölüm lisans bulgusunu, dayanağını ve mevcut politika sonucunu üretir. RAG, sürümü ve kaynağı bilinen belgelerden ilgili pasajları getirmeyi hedefler. LLM, bu kanıtla bir açıklama veya inceleme önerisi taslağı hazırlayabilir. Kullanıcıya gösterilen AI açıklaması, doğrulanmış bulgu ve kurum kararıyla ayrı alanlarda izlenir.

AI çıktısı, doğrulama olmadan lisans eşleşmesini, teknik uyumluluk sonucunu veya kurum politikası kararını değiştiremez. Yeni bir bulgu önerisi kaynak ve maddeyle doğrulanmalı, ilgili kural yeniden değerlendirilmeli ve gerektiğinde yetkili kişi incelemelidir. Kanıtı bulunmayan veya çelişen öneri incelemede kalır. İzlenebilirlik için kural, kaynak, model ve yapılandırma sürümlerinin hangi düzeyde kaydedileceği araştırılacak.

## Maliyet ve yapılabilirlik

Tahmin için henüz model, servis, kullanım hacmi ve belge kümesi seçilmedi. Karşılaştırma araştırma ve uygulama süresini, öğrenme ve sunum hazırlığını, belge hazırlama ve dizin güncellemelerini, istek başına maliyet ve gecikmeyi, donanım veya barındırma giderini ve değerlendirme bakımını kapsayacak. Yerel ve servis tabanlı seçenekler aynı görev ve veri koşulları altında değerlendirilecek.

## Riskler

| Risk | Etki | Yanıt önerisi |
|---|---|---|
| Uydurma veya yanlış lisans açıklaması | Kullanıcı yanlış sonuca dayanabilir. | Kaynak ve madde doğrulaması, belirsizlik kaydı ve gerektiğinde insan incelemesi. |
| Güncel olmayan ya da çelişkili belge erişimi | Açıklama yanlış sürüme dayanabilir. | Belgelerin kaynağını ve sürümünü kaydet, çelişkileri incelemeye yönlendir. |
| Hassas girdinin dış hizmete aktarılması | Gizlilik ve kullanım koşulları riski doğar. | Veri sınıflandırması, asgari girdi ve yerel/servis seçeneklerinin karşılaştırılması. |
| Güvenilmeyen belge içeriğinin AI davranışını yönlendirmesi | Açıklama veya kaynak atfı bozulabilir. | Belge içeriğini kanıt olarak işle, alıntı ve çıktı doğrulamasını değerlendir. |
| Maliyet, gecikme ve öğrenme yükü | Teslim süresi ve sunum hazırlığı etkilenebilir. | Dar kullanım senaryosu, ölçülebilir değerlendirme ve erken öğrenme kayıtları. |

## Alternatifler

| Seçenek | Değerlendirme konusu |
|---|---|
| Kural tabanlı çekirdek ve şablon açıklaması | Tekrarlanabilir karşılaştırma temeli. Tek başına AI entegrasyonu beklentisini karşılamaz. |
| Kural tabanlı çekirdek ve sınırlı NLP yardımı | Dar görevlerde öğrenme, çalışma maliyeti ve güvenilirlik açısından karşılaştırılacak. |
| Kural tabanlı çekirdek ve LLM | Açıklama üretiminin kalitesi, modelin kendi bilgisine dayanma riski ve doğrulama maliyeti ölçülecek. |
| Kural tabanlı çekirdek, LLM ve RAG | Kaynağa dayalı açıklama için araştırma önerisi. Belge erişimi doğruluğu, bakım ve gecikme ayrıca ölçülecek. |

## Karar durumu

Öğretim elemanının iki beklentisi kaydedildi. Entegrasyon kapsamı, model ve teknoloji seçimi, yerel veya servis tabanlı çalışma, belge erişim yöntemi ve değerlendirme eşikleri açıktır. Araştırma ve fizibilite sonuçlarından sonra önemli teknik seçimler ADR ile gerekçelendirilecektir.

## Değişiklik geçmişi

| Sürüm | Tarih | Açıklama |
|---|---|---|
| 0.1.0 | 2026-12-14 | Kapsam değişikliği ve araştırma yönü kaydedildi. |
