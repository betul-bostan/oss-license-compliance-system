# Teknik savunma rehberi

FIN-008 · 1.0 · 20 Aralık 2026 · İncelemeye hazır

[Sunum](project.pdf) · [Konuşma](speaker-script.md) · [Teknik rehber](../../04-architecture/technical-guide.md) · [Akademik dayanaklar](../academic-report.md#kaynakça)

## 1–21. Teknoloji soruları

Her yanıtı önce kavramı tanımlayarak verin. Ardından işlediği veriyi ve bu projede sağladığı yararı anlatın. Son sütun karşılaştırma içindir. Alternatifleri uygulamada kullanmış gibi anlatmayın.

| Soru | Tanım, işleyiş ve projedeki görev | Seçim gerekçesi ve alternatif |
|---|---|---|
| 1. Neden Python? | Genel amaçlı dil. Yorumlayıcı, modüllerdeki işlevleri çalıştırır. Sunucuda dosyayı okur, grafı gezer ve kuralları uygularım. | Veri işleme ve testleri aynı dilde yazabilirim. Java da kullanılabilirdi. |
| 2. FastAPI ne yapar? | Python web çatısıdır. Uvicorn HTTP trafiğini ASGI üzerinden iletir. FastAPI yöntem ve yolu ilgili işlevle eşleştirir. | Tiplerden API sözleşmesi üretir. Alternatif Flask. |
| 3. Pydantic nerede devreye girer? | Alan tipleri ve kısıtlarıyla veri doğrular. Model yanıtı sözleşmeye uymuyorsa yayından önce hata verir. | Aynı tanımda tip ve doğrulama sağlar. Alternatif Marshmallow. |
| 4. React neden kullanıldı? | Bileşen tabanlı arayüz kütüphanesidir. Analiz durumu değişince ilgili görünümü yeniden hesaplar. | Sonuç alanlarını tekrar kullanabilirim. Alternatif Vue. |
| 5. TypeScript sunucu yanıtını garanti eder mi? | JavaScript’e statik tip ekler. Derlemede örneğin boş olabilen sürümün koşulsuz kullanımını yakalar. Çalışma anında gelen veriyi tek başına doğrulamaz. | Sözleşme hatalarını erken bulur. Alternatif JavaScript ve JSDoc. |
| 6. Vite ne işe yarar? | Geliştirme sunucusu ve derleme aracıdır. Yerelde API yolunu backend’e iletir, dağıtım için statik dosyalar üretir. | Hızlı yerel güncelleme ve vekil ayarı sağlar. Alternatif webpack. |
| 7. Tailwind CSS nasıl çalışır? | Yardımcı sınıflar kullanan CSS aracıdır. Kaynakta bulduğu sınıflara göre stil üretir. Karar renkleri ve aralıkları tutarlı kalır. | Küçük stil kurallarını paylaşırım. Alternatif CSS Modules. |
| 8. Node.js ve npm arasındaki fark nedir? | Node.js JavaScript çalışma ortamıdır. npm paket yöneticisidir. npm ci kilidi esas alarak araçları kurar, npm run dev Vite’ı başlatır. | Aynı kilitle tekrar kurulum sağlar. Alternatif Bun veya pnpm. Yüklenen kullanıcı dosyaları için kurulum yapılmaz. |
| 9. Neden SQLite? | Gömülü ilişkisel veritabanıdır. Analiz ve ilişkili kayıtları dosyada işlemlerle saklar, hata olursa işlemi geri alır. | Yerel demo için ayrı servis gerekmez. Yoğun eşzamanlı yazmada PostgreSQL düşünülebilir. |
| 10. REST API nasıl kullanılıyor? | Kaynak odaklı arayüz yaklaşımıdır. POST ile analiz oluşturulur, GET ile kimliğe bağlı rapor okunur. | İstemci ile sunucuyu HTTP sözleşmesi ayırır. Alternatif GraphQL. |
| 11. OpenAPI ve Swagger UI aynı şey mi? | OpenAPI yolları, veri biçimlerini ve yanıtları tanımlayan standarttır. Swagger UI bu tanımı okuyup etkileşimli belge gösterir. | Sekiz işlemi kontrol etmek kolaylaşır. Belgeleme arayüzü alternatifi ReDoc. |
| 12. SPDX neyi standartlaştırır? | Lisans kimliklerini ve ifadelerini tanımlar. Ham kanıt saklanır, ad ve istisnalar sabit listede aranır. | Araçlar arası ortak gösterim sağlar. Özel ad sözlüğü daha dar bir alternatiftir. |
| 13. İki npm dosyası neden gerekli? | Manifest istenen aralıkları, kilit dosyası çözümlenen paketleri konumlarıyla kaydeder. Kök beyanları karşılaştırırım. | Birlikte daha güçlü kanıt sunar. Yalnız manifestle sınırlı analiz yapılabilir. |
| 14. SemVer neyi çözer? | Ana, alt ve yama sürümlerini tanımlar. npm aralık kurallarıyla ^1.2.3 için 1.4.0 uygundur, 2.0.0 uygun değildir. | Aralık ile kesin sürümü ayırır. Yalnız tam sürüm eşitliği daha dar bir seçenektir. |
| 15. LLM ve Gemini API ne yapar? | Büyük dil modeli bağlamdan sonraki tokenları üretir. Gemini API, seçilmiş kanıt ve kararı alıp Türkçe aday açıklama döndürür. | Sağlayıcı adaptörüyle sınırlı entegrasyon sağlandı. OpenAI adaptörü alternatif, otomatik geçiş yok. |
| 16. RAG nasıl işliyor? | Üretim öncesi bilgi erişimidir. Kimlik, belge sürümü ve madde ile ilgili bölümler seçilir, tekrarlar ayıklanır. | Kesin anahtarlar izlenebilir. Anlamsal arama alternatif olurdu. Embedding, FAISS ve ChromaDB kullanılmıyor. |
| 17. Prompt engineering nedir? | İstem tasarımıdır. Sürümlü yönerge, karar ile kanıtı ayırır ve açıklama biçimini sınırlar. | Denetlenebilir görev tanımı sağlar. Sabit metin şablonu üretimsiz alternatiftir. |
| 18. JSON Schema yeterli mi? | JSON alanlarını, tipleri ve izinli değerleri tanımlayan sözleşmedir. Yapısal doğruluk, iddianın doğru olduğunu göstermez. | Makineyle denetim sağlar. Özel alan denetleyicileri alternatif olabilir. |
| 19. Pytest nasıl test eder? | Python test aracıdır. Fixture ile geçici veritabanı veya sahte sağlayıcı kurar, sonucu beklenen değerle sınar. | Parametreli vakalar tekrarı azaltır. Alternatif unittest. |
| 20. Coverage neyi ölçüyor? | coverage.py yürütülen ölçülebilir satırları izler. Satır kapsamı yürütülen satırların ölçülebilir satırlara oranıdır. | Çalışmayan yolları araştırmayı sağlar. Dal kapsamı ayrı bir ölçüm seçeneğidir. |
| 21. Git ile GitHub’ın görevleri neler? | Git sürüm geçmişini commit nesneleriyle yerelde tutar. GitHub bu depoyu barındırır. Push sonrası uzak dalın kimliğini karşılaştırırım. | Karar ve test geçmişi izlenir. GitLab alternatif barındırma, Mercurial alternatif sürüm kontrol aracıdır. |

## 22–35. Tasarım, güvenlik ve deney soruları

**22. Katmanlı mimaride sorumluluklar nasıl ayrılıyor?** Sunum isteği karşılar, uygulama akışı yönetir, alan kuralları hesaplar, altyapı SQLite ve sağlayıcı erişimini gerçekleştirir. Alan kuralları HTTP olmadan test edilebilir.

**23. Neden mikroservis kullanmadınız?** Bir akademik MVP’de ayrı dağıtım, ağ hatası ve sürüm koordinasyonu ek yük getirirdi. Tek süreçte modül sınırlarını korudum.

**24. Dolaylı bağımlılığı nasıl tanırsınız?** Kök proje A’yı, A da B’yi istiyorsa B dolaylıdır. Kök de B’yi istiyorsa doğrudan ilişkiyi korurum. Sadece klasör derinliğine bakmak yanıltır.

**25. BFS neden sonsuza gitmiyor?** Her konumu ziyaret kümesinde izlerim. A’dan B’ye, B’den A’ya dönsem bile aynı düğümü yeniden genişletmem. Hazır komşuluk listesinde gezinme maliyeti O(V+E) olur.

**26. Lisans normalizasyonunda bilgi kaybı nasıl önlenir?** Ham beyanı ve kaynağı saklarım. MIT gibi doğrulanmış eşlemeyi standartlaştırır, BSD License gibi belirsiz bir metne sürüm atamam.

**27. AND, OR ve WITH nasıl ayrılır?** AND iki dalı birlikte gerektirir. OR seçilen dalı ve gerekçesini gerektirir. WITH yalnız bağlandığı lisansı istisnayla birlikte ele alır.

**28. Uyumlu bir lisans neden incelemeye gidebilir?** Teknik uyumluluk dağıtım bağlamındaki lisans ilişkisini, politika ise kurumun kabul koşullarını değerlendirir. Örneğin bildirimin eklendiğine dair kanıt eksik olabilir.

**29. Model neden karar motorundan izole?** Model olasılıksal metin üretir. Yanlış açıklama çekirdek kararı değiştirememeli. Kararlar önceden kaydedilir, açıklama ayrı doğrulanır ve reddedilebilir.

**30. Geçerli bir atıf neden reddedilebilir?** Gerçek madde yanlış iddiaya bağlanabilir. Kimlik ve sürüm kontrolünden sonra iddianın o maddeyle desteklenmesini ayrıca denetlerim. Bu işlem bağımsız akademik değerlendirme yerine geçmez.

**31. API kesilirse ne olur?** Açıklama kullanılamayabilir. Temel analiz ve rapor okunur. Tüketimi belirsiz çağrı tekrar gönderilmez.

**32. Yanlış ALLOW neden 0/14?** İzin beklenmeyen üç DENY ve on bir REVIEW vakası paydayı oluşturur. Hiçbirine izin verilmedi. Bütün olası paketler için sıfır hata garantisi yok.

**33. 377 test geçtiyse neden tam kabul yok?** Otomatik kontrollerin paydası testlerdir. Kabulün paydası 39 kriterdir. Dördü kısmi, üçü engelli, ikisi ölçülmedi, biri karşılanmadı.

**34. p95 ne demek?** Ölçümlerin yaklaşık yüzde 95’inin altında veya eşit kaldığı süredir. 265,030 ms yerel analiz değeridir. Canlı Gemini gecikmesi bu ölçüme girmez.

**35. Gemini çalıştıysa deney neden eksik?** Tek kayıt bağlantı kanıtıdır. Pilotun iki sürümünde eşleşen çift veya yayımlanmış açıklama oluşmadı. Bağımsız insan değerlendirmesi yapılmadı. SUC-004 şema, SUC-005 atıf doğruluğu ve SUC-006 dayalılık ölçümleri tamamlanmadı.
