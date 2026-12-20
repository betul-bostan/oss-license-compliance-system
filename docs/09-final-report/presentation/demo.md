# 12. slaytta uygulama demosu

FIN-009 · 1.0 · 20 Aralık 2026 · İncelemeye hazır

## Dersten önce

[Kurulum](../../07-deployment/README.md) tamamlanmış olmalı. Depodaki [package.json](../../../frontend/package.json) ve [package-lock.json](../../../frontend/package-lock.json) dosyalarını birlikte kullanın. Bunlar 82 bağımlılıklı gerçek örnektir. Ayrı bir kopya üretmeye gerek yok. İnternet gerekmez. Sunumdan önce projeyi yerelde açın, 8000 ve 5173 portlarının boş olduğunu kontrol edin.

İki terminali **depo kökünde** açın. İlkinde aşağıdaki bloğu çalıştırın. Kayıtlı analiz varsa SQLite yedeğini alır. Yoksa boş bir geçici veritabanıyla başlar. Özgün dosyayı değiştirmez. Geçici klasörü paylaşmayın.

```sh
(
  set -e
  cd backend
  unset GEMINI_API_KEY OPENAI_API_KEY PILOT_ENABLED
  demo_dir=$(mktemp -d)
  if test -s .data/gemini-check.sqlite3; then
    sqlite3 -readonly .data/gemini-check.sqlite3 ".backup '$demo_dir/demo.sqlite3'"
  fi
  OSS_AI_PROVIDER=disabled OSS_MAX_REGISTRY_REQUESTS=0 OSS_DATABASE_PATH="$demo_dir/demo.sqlite3" .venv/bin/python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
)
```

İkinci terminalde sağlık yanıtı ok olmalı.

```sh
cd frontend
unset GEMINI_API_KEY OPENAI_API_KEY
curl -fsS http://127.0.0.1:8000/health && npm run dev -- --strictPort
```

Birinci sekmede [kontrol panelini](http://127.0.0.1:5173/), ikincide [önceki Gemini kaydını](http://127.0.0.1:5173/analiz/591daaf7-baa6-4737-9889-53fcbb04a06a#aciklama) açın. Kayıt yoksa ikinci sekme yerine aşağıdaki altıncı görseli kullanın. Açıklama istemeyin. Kapatırken iki terminalde de Ctrl+C kullanın. Her açılışta yeni bir geçici kopya oluşur.

## 2 dakika 30 saniyelik prova ve yedek gösterim

Süreler planlanan geçişlerdir. Bağlantılar, depoyu indirdiğinizde yerel dosya olarak açabileceğiniz gerçek ekran görüntüleridir. Projeksiyon öncesinde sekiz PNG’yi sırayla açın. Sunucu veya tarayıcı çalışmazsa ekranların kayıt olduğunu söyleyin ve aynı sırayı izleyin.

| Zaman | İşlem ve yedek ekran | Göstereceğim kanıt |
|---|---|---|
| 0:00–0:10 | [Kontrol paneli](../../08-user-guide/screens/dashboard.png) | API bağlı göstergesi yerel sunucuyu gösterir. Yeni analiz başlatın. Yedekte geçmiş boştur, kopyada kayıt bulunabilir. |
| 0:10–0:30 | [İki dosya](../../08-user-guide/screens/upload.png) | frontend klasöründeki iki dosyayı ayrı alanlara seçin. Manifest aralığı, kilit dosyası çözümlenen sürümü verir. |
| 0:30–0:45 | [Bağlam](../../08-user-guide/screens/upload.png) | GPL-3.0-only, Birleşik çalışma, Dağıtım, değişiklik Belirtilmedi. Registry kapalı. |
| 0:45–1:00 | [Analizi başlat ve özet](../../08-user-guide/screens/summary.png) | İki geçerli dosya ve analiz kimliği. Eksik isteğe bağlı eş bağımlılık yüzünden kısmi sonuç beklenir. |
| 1:00–1:20 | [Bağımlılıklar ve Lisanslar](../../08-user-guide/screens/dependencies.png) | MIT beyanlı satırı açın. Paket konumu, sürüm ve bildirim koşulunu okuyun. Kayıt görselinde dolaylı paket var. Canlı örnekte react de kullanılabilir. |
| 1:20–1:40 | [Kurum Politikası](../../08-user-guide/screens/policy.png) | Aynı pakette Koşullu ile İnceleme gerekli sonuçlarını ayırın. Bildirimin korunduğunu ekip doğrulamalı. |
| 1:40–2:05 | [Önceden kaydedilmiş açıklama](../../08-user-guide/screens/recorded-explanation.png) | İkinci sekmeye geçin. “Bu farklı bir küçük analizin kayıtlı gerçek Gemini yanıtı.” MIT bildirimi ile GPLv3 §§4–6 atıflarını gösterin. |
| 2:05–2:30 | [Rapor](../../08-user-guide/screens/report.png) ve [Geçmiş](../../08-user-guide/screens/history.png) | İlk sekmeye dönün. Temel rapor AI olmadan da açılır. Geçmişte son kimliği eşleştirip 13. slayta dönün. |

Dosyalar uyuşmazsa aynı commit’teki çifti seçin. Sağlık kontrolü başarısızsa birinci terminali inceleyin. Port doluysa tanımadığınız süreci durdurmayın. Eksik kayıt, internet veya sağlayıcı kesintisinde anahtar tanımlamadan yedek görsele geçin.

## Kanıt sınırı

20 Aralık kontrolünde yerel FastAPI testiyle geçici kopyada önceki rapor 200, yeni analiz 201 ve LOCKED, envanter 82 çıktı. Kayıtlı başarı ve dört atıf SQLite üzerinden kontrol edildi. Yeniden başlatma ve karar tutarlılığı testi 1/1 geçti. Bu kontrol süreli sahne provası değildir.

[Ölçüm tablosu](../README.md) önceki 348/348 backend, 29/29 frontend, toplam 377/377 otomatik test ile 29/39 (%74,36) kabulü ayırır. Çekirdek %95,14, kurallar 15/15, yanlış ALLOW 0/14, REST 8/8. 82 bağımlılıkta yerel p50 115,139 ms ve p95 265,030 ms sürelerine ağ ve canlı model dahil değildir.

INT-006 örneği RES-014 pilotundan ayrıdır. Dört rezervasyon, 26 bekleyen gönderim, sıfır yayımlanan pilot açıklaması ve sıfır çift var. Bağımsız insan değerlendirmesi yok. SUC-004–006 açık, hibrit üstünlük kanıtlanmadı.
