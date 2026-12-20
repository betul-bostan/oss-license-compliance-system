# Sunum konuşma metni

FIN-008 · 1.0 · 20 Aralık 2026 · İncelemeye hazır

Yaklaşık 9–11 dakika konuşma ve 2–3 dakika [demo](demo.md) planlayın. 12. slaytta demoya geçin. Süre bir prova hedefidir.

## 1. Yapay Zekâ Destekli Açık Kaynak Lisans Uyumluluk Analiz Sistemi

Merhaba, ben Betül Bostan. Bugün size bir yazılımı paylaşmadan önce karşıma çıkabilecek bir soruyu anlatacağım. Projemde kullandığım paketlerin lisans koşullarını nasıl takip edebilirim? Bu soruyu kendi uygulamamın kullandığı paketler üzerinden ele aldım. Önce sistemin hangi kanıta baktığını, sonra kararı nasıl verdiğini ve yapay zekâyı hangi noktada kullandığımı göstereceğim.

## 2. Dolaylı bağımlılıkları kim inceleyecek?

Kendi arayüzümün paket listesini açtığımda doğrudan seçtiğim birkaç araç görüyorum. Kilit dosyasına baktığımda ise bu araçların kendi gereksinimleri de ortaya çıkıyor. Yerel örneğimde 82 bağımlılık var. Aynı isim farklı sürümlerde bile bulunabiliyor. Sadece paket adına bakarak karar verirsem yanlış sürümün lisansını esas alabilirim. Bu yüzden ilk sorum hangi paketin, hangi konumda ve hangi sürümde yer aldığı.

## 3. Açık kaynak lisansları ve kurum sorumluluğu

MIT lisansını düşünelim. Geniş kullanım izni veriyor fakat kopyalarda veya yazılımın önemli bölümlerinde telif ve izin bildirimini koruma koşulu var. Peki bu bildirimi dağıtım paketine kim koydu ve kim kontrol etti? Açık kaynak yönetişimi, yani OSS Governance, tam burada devreye giriyor. OpenChain yaklaşımından envanter ve karar kaydı fikrini aldım. Uygulama bir yükümlülüğü saptayabilir. Ekibin onu gerçekten yerine getirdiğini ayrıca kanıtlaması gerekir.

## 4. Geliştiricinin dağıtım öncesi incelemesi

Birincil kullanıcım npm ile çalışan geliştirici. İki dosyayı yükleyip hedef lisansını ve kullanım biçimini seçiyor. Sonra ekip lideri kurumun hangi konuları incelemek istediğine, yönetişim ekibi de kararın dayandığı maddeye bakabiliyor. Bir ekibin aynı analizi daha sonra açıklayabilmesi için sürümleri kaydediyorum. Proje ders süresine uygun bir karar destek uygulaması. Kaynak kodunun tamamını tarama veya kesin hukuki görüş verme iddiam yok.

## 5. Mevcut araçlar hangi soruları yanıtlıyor?

Karşılaştırmayı dokümanlar üzerinden yaptım. ORT analiz ile politika değerlendirmesini ayırıyor. FOSSology inceleme kararını kaydediyor. ScanCode dosyalardaki lisans metinlerini bulabiliyor. GitHub Dependency Review ise değişiklikle gelen bağımlılıkları gösteriyor. LicenseGPT veri lisanslarına, LiCoEval ise üretilen koda odaklanıyor. Bu farklı görevlerin doğruluklarını karşılaştırmadım. Benim katkım paket kanıtı, kurum kararı ve Türkçe açıklamayı aynı analiz kaydında izlenebilir hale getirmek.

## 6. Bir gereksinimin test kanıtına kadar izlenmesi

Araştırmadan 73 bulgu ve 11 aday elde ettim. Bunları kapsam ve risklerle birlikte değerlendirerek gereksinimlere dönüştürdüm. Örneğin kilit dosyası yoksa sürüm aralığını kesin sürüm gibi göstermemeliyim. Bu gereksinim hem ayrıştırma tasarımını hem de testte kontrol ettiğim boş sürüm değerini belirledi. 68 gereksinimin tamamı için iz sürebiliyorum. Buna rağmen on kabul kriteri açık. Bir testin hangi gereksinime ait olduğunu bilmek ile o gereksinimin bütünüyle karşılandığını göstermek farklı şeyler.

## 7. Teknoloji seçimleri

Sunucu tarafında Python ile kuralları yazdım. Uvicorn HTTP isteğini FastAPI’ye iletiyor. Pydantic alanları kontrol ediyor. OpenAPI sözleşmesini Swagger UI üzerinden inceleyebiliyorum. SQLite sayesinde ayrı veritabanı sunucusu kurmadım. Tarayıcıda React bileşenleri, TypeScript ile tip denetimi ve Tailwind CSS ile tutarlı durum renkleri kullandım. Node.js üzerinde npm ile paketleri kurdum, Vite ile geliştirme ve derleme yaptım. Pytest davranışı, coverage.py çalışan satırları ölçüyor. Git ve GitHub üzerinden değişiklikleri izliyorum.

## 8. Katmanlı modüler monolit

Tek bir backend içinde dört katman kullandım. Sunum katmanı isteği alıyor. Uygulama katmanı işlem sırasını belirliyor. Alan katmanı uyumluluk kurallarını çalıştırıyor. Altyapı ise SQLite ve dış servis ayrıntılarını üstleniyor. Böylece veri tabanının nasıl açıldığını bilmeden bir kuralı test edebiliyorum. Örneğin Gemini bağlantısı kesildiğinde önceden kaydedilmiş teknik sonuç ve kurum kararı raporda kalıyor. Arayüz bu kayda aynı analiz kimliğiyle ulaşabiliyor.

## 9. Bağımlılık grafı ve SPDX ifadeleri

Manifestte şapka işaretli bir sürüm aralığı görüyorum. SemVer ile kilitli sürümün buna uyup uymadığını denetliyorum. Genişlik öncelikli arama önce köke yakın paketleri geziyor. Ziyaret edilen konumları saklayarak döngülerde tekrar işlem yapmıyorum. Lisans tarafında ham metni saklıyorum. SPDX ifadesini küçük parçalara ayırıp ağaç kuruyorum. Ekrandaki örnekte parantez içinden bir seçim yapılıyor ve Apache koşulları da geçerliliğini koruyor. Bilinmeyen bir BSD sürümünü tahmin etmiyorum.

## 10. Aynı paket için iki ayrı karar

Örnekte MIT lisanslı bir paketi GPLv3 hedefli birleşik çalışmayla dağıtmayı ele alıyorum. Teknik motor bildirimi koruma koşulunu buluyor. Kurum ise bunun yerine getirildiğine dair kanıt istediği için inceleme isteyebiliyor. Bu iki sonuç birbiriyle tutarlı. Yönü tersine çevirdiğimde aynı kuralı kullanamam. Bir de önemli güvenlik sınırım var. Kanıtlar çelişiyorsa veya bağlam eksikse uygulama gerekçesiz izin vermiyor. İnsan incelemesi gereken noktayı açık bırakıyor.

## 11. Gemini açıklaması hangi kanıta dayanıyor?

RAG, model yazmadan önce ilgili kaynakların bulunması demek. Burada lisans kimliği, sürüm ve maddeyle doğrudan arama yapabiliyorum. Bu nedenle embedding, FAISS veya ChromaDB kullanmadım. İstemde modele sadece doğrulanmış sonucu açıklama görevi veriyorum. JSON Schema beklenen biçimi tarif ediyor. Pydantic ile biçimi, ayrıca atfın varlığını ve iddiayla ilişkisini kontrol ediyorum. Geçerli biçimde yazılmış yanlış bir açıklamayı da reddetmem gerekiyor. Modelin çekirdek kararı değiştirebileceği bir çıktı alanı yok.

## 12. Uygulamada kanıt ve açıklama

Şimdi iki ayrı kayda bakalım. İlkinde arayüz projemdeki dolaylı paketin MIT beyanını ve teknik koşulunu görüyoruz. İkinci ekran daha önce küçük bir analiz için kaydedilen gerçek Gemini 3.5 Flash-Lite yanıtı. MIT bildirimi ve GPLv3’ün dört, beş ve altıncı maddelerine dört atıf var. Bu örnek bağlantının çalıştığını gösteriyor. Yeni bir istek göndermeyeceğim. Kayıtlı yanıtın hangi analize ait olduğunu göstermek için kimlikleri ayrı tutuyorum.

## 13. Otomatik testler ve sistem kabulü

Backend tarafında 348 testin, arayüzde 29 testin tamamı geçti. Toplam 377 başarılı otomatik test var. Sekiz REST işlemi ve 15 zorunlu kural vakası doğrulandı. İzin beklenmeyen 14 vakada yanlış ALLOW çıkmadı. Çekirdek kapsamı yüzde 95,14. Kabulde ise 39 kriterden 29’u karşılandı. 82 bağımlılıklı yerel analizde ölçümlerin ortanca süresi 115,139 milisaniye. Yüzde 95’lik dilim 265,030 milisaniye. Ağ ve canlı model gecikmesi bu ölçüme dahil değil.

## 14. RES-014 pilotunda karşılaştırma sınırı

Yedi vakada kural motorunu, yalnız dil modelini ve hibrit yaklaşımı üç tekrarla karşılaştırmayı planladım. İkinci protokolde iki yanıt yerel doğrulamadan geçmedi, bir çağrı zaman aşımına uğradı. Üçüncü protokolde HTTP hatası aldım. Dört rezervasyonu korudum, 26 gönderim bekliyor. Yayınlanan açıklama ve eşleşen çift yok. İnsan değerlendirmesi de yapılamadı. Dolayısıyla şema, atıf doğruluğu ve kaynağa dayalılık ölçümleri tamamlanmadı. Hibrit yöntemin daha iyi olduğunu söyleyemem.

## 15. Sonuç ve sonraki çalışmalar

Başlangıçtaki soruya dönersem, bir paketi neden incelemem gerektiğini artık sürümüyle, lisans maddesiyle ve kurum kararıyla birlikte gösterebiliyorum. Bu sonuç, açıklama servisi çalışmadığında da erişilebilir. Sıradaki araştırma ihtiyacı aynı vakaları bağımsız değerlendiricilerle incelemek ve eksik kabul kanıtlarını tamamlamak. Burada temel kaynakları görüyorsunuz. Ayrıntılı liste akademik raporumda bulunuyor. Teşekkür ederim, sorularınızı alabilirim.

## Prova sırasında sayı kontrolü

13. slaytta backend 348/348, frontend 29/29 ve toplam 377/377 otomatik test ile REST 8/8, zorunlu kural 15/15, yanlış ALLOW 0/14 ve çekirdek kapsamı %95,14 değerlerini ayırın. Kabul 29/39 (%74,36). 82 bağımlılık için p50 115,139 ms ve p95 265,030 ms yalnız yerel analize aittir.

14. slaytta dört rezervasyon ve 26 bekleyen gönderimi belirtin. SUC-004–006 ölçümleri açık. INT-006 kaydı pilotun dışında kalır.
