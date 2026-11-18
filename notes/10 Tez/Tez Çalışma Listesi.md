---
title: Tez Çalışma Listesi
date: 2026-11-17
tags: [tez, plan]
aliases: [Tez yapılacaklar, Tez iş planı]
---

# Tez Çalışma Listesi

Bu not tezin **ne yapılacak, hangi sırayla ve ne zaman bitmiş sayılır** haritası. Tarihli işler TickTick'e girer, burada sadece kutucuğu işaretlersin.

**Haftalık ritim:** Çarşamba–Cumartesi tez blokları (haftada ~23 saat). **Cuma'nın bir bloğu her zaman yazıma ayrılır.** İki haftada bir danışmana 5 satırlık bir ilerleme e-postası gider.

---

## Faz 0: Hazırlık (18–23 Kasım)

- [ ] **0.1** Danışmandan Cuma için randevu iste
- [ ] **0.2** Zotero kur
- [ ] **0.3** Geliştirme ortamı: Tailscale, SSH, VS Code Remote, GitHub (gizli repo), `uv`
- [ ] **0.4** Repo klasör yapısı: `src/`, `configs/`, `scripts/`, `notebooks/`, `results/`, `data/` (`data/` git'e girmez)
- [ ] **0.5** Danışman görüşmesi. Görüşmeden şunlarla çık:
  - [ ] Simülasyon öncelikli yaklaşım onaylandı
  - [ ] Donanımın net geliş tarihi
  - [ ] **Mikrofon modeli, dizinin gerçek yarıçapı, ses kartının örnekleme hızı**
  - [ ] **Ses kartı 4 kanalı aynı saatle (senkron) kaydediyor mu?** TDOA için şart. 4 ayrı USB mikrofon bu iş için kullanılamaz.
  - [ ] B planı yazılı hale getirildi (15 Ocak'ta donanım yoksa)
  - [ ] Bölüm planı ve enstitünün yazım şablonu
- [ ] **0.6** Drone: Ödünç var mı sor, yoksa Mini 4K sipariş ver

**Faz 0 bitti:** Yaklaşım onaylı, donanım bilgileri elde, ortam çalışıyor.

---

## Faz 1: Literatür (T3), 18–30 Kasım, ~12 saat

- [ ] **1.1** Tarama: Google Scholar, IEEE Xplore, Semantic Scholar → 30 aday makale Zotero'da
  - Arama terimleri: *acoustic UAV localization microphone array* · *drone direction of arrival estimation* · *tetrahedral microphone array DOA* · *sound source localization deep learning survey* · *DCASE SELD*
- [ ] **1.2** Özetlerden eleme → 15–20 makale [okuma listesinde](Literatür/Literatür.md) (0.5'ten önce bitir)
- [ ] **1.3** Hepsine 10 dakikalık ilk okuma (özet, şekiller, sonuç)
- [ ] **1.4** En önemli 5 makaleyi tam oku ve şablonla not al (en az 3'ü akustik İHA lokalizasyonu)
- [ ] **1.5** Klasik yöntemlerin temel kaynakları Zotero'da: GCC-PHAT (Knapp & Carter), MUSIC (Schmidt), SRP-PHAT (DiBiase)
- [ ] **1.6** DCASE STARSS23 veri setinin **tetrahedral (MIC) formatını** incele: Gerçek tetrahedral kayıtlar var mı, nasıl indirilir, etiket yapısı nasıl?
- [ ] **1.7** **Boşluk paragrafı:** "Mevcut çalışmalar X yapıyor, Y eksik, ben Z yapacağım" → [Tez](10%20Tez.md) notuna yaz

**Faz 1 bitti:** Boşluk paragrafı yazılı ve danışmanla paylaşıldı.

---

## Faz 2: Simülasyon altyapısı (T4), 24 Kasım – 7 Aralık, ~16 saat

- [ ] **2.1** Dizi geometrisi: 4 mikrofonun koordinatları, parametrik yarıçap, 3B grafik
- [ ] **2.2** Drone sesleri: Açık veri setlerinden en az 10 temiz klip, aynı örnekleme hızı, normalize
- [ ] **2.3** Tek örnek simülasyon: pyroomacoustics, yansımasız açık alan (`max_order=0`), 10–100 m mesafe → 4 kanallı wav
- [ ] **2.4** **Sağlamlık testi:** Teorik varış zamanı farkları ile simülasyondakiler örtüşüyor. **Bu adımı atlama.**
- [ ] **2.5** Toplu veri üreteci: YAML ayar dosyası + seed. Rastgele azimut (0–360°), yükseliş (0–90°), mesafe, SNR. Etiketler CSV'de, `multiprocessing` ile paralel
- [ ] **2.6** Gürültü: Rüzgar ve ortam gürültüsü, kontrollü SNR
- [ ] **2.7** İlk [deney günlüğü](Deney%20Günlüğü/Deney%20Günlüğü.md) kaydı + commit

**Faz 2 bitti:** 1000 örneklik veri seti tek komutla üretiliyor ve 2.4 testi geçti.

---

## Faz 3: Klasik yöntemlerle taban çizgisi (T5), 1–14 Aralık

- [ ] **3.1** GCC-PHAT: 6 mikrofon çifti için varış zamanı farkı (TDOA)
- [ ] **3.2** TDOA'dan yöne geçiş: Dizi geometrisiyle en küçük kareler çözümü. **Bunu kendin yaz**, teori bölümü için gerekli.
- [ ] **3.3** SRP-PHAT ve MUSIC: `pyroomacoustics.doa` modülündeki hazır uygulamaları kullan, sıfırdan yazma
- [ ] **3.4** Metrikler: Azimut hatası, yükseliş hatası ve ikisini birleştiren toplam açısal hata (derece)
- [ ] **3.5** Değerlendirme: SNR (−10…+20 dB) ve mesafeye göre hata
- [ ] **3.6** **Sonuç tablosu ve "hata – SNR" grafiği** (tezin 5. bölümüne doğrudan girecek)
- [ ] **3.7** (İsteğe bağlı) Aynı yöntemleri STARSS23 tetrahedral kayıtlarında dene: gerçek veride çalışıyor mu?

**Faz 3 bitti:** Üç yöntemin sonuçları tabloda. Asıl modelin geçmesi gereken çizgi belli.

---

## Faz 4: Asıl model (T7), 15 Aralık – 31 Ocak

- [ ] **4.1** Girdi: 6 çiftin GCC-PHAT vektörleri (istersen faz farkı/IPD özellikleri ekle)
- [ ] **4.2** Çıktı: Yönü **birim vektör (x, y, z)** olarak tahmin et. Böylece 359° ile 1°'nin birbirine çok uzak sanılması sorunu ortadan kalkar.
- [ ] **4.3** Model: **Küçük başla.** Basit bir CNN ya da DCASE'deki gibi bir CRNN. Transformer'la başlama.
- [ ] **4.4** Veri: 20–50 bin sentetik örnek. **Eğitim/doğrulama/test ayrımını drone ses klibine göre yap.** Aynı klip hem eğitimde hem testte olursa sonuçlar sahte iyi çıkar.
- [ ] **4.5** Eğitim altyapısı: Mac mini (MPS), sabit seed, her deneyde metrikleri CSV'ye kaydet
- [ ] **4.6** 🚩 **10 Ocak karar noktası:** Model taban çizgisini geçiyor mu?
  - Evet → 4.7'ye geç
  - Hayır → Problemi sadeleştir (sadece azimut), veri ya da özellikleri değiştir, danışmanla konuş. **Sonsuza kadar ayar yapma.**
- [ ] **4.7** Dayanıklılık deneyleri: SNR, mesafe, yere yansıma, eğitimde görülmemiş drone sesleri, **mikrofon konumunda ±birkaç mm hata** (gerçek donanımda mutlaka olacak)
- [ ] **4.8** Ablasyon: Hangi özellik ve hangi model boyutu ne kadar katkı sağlıyor?

**Faz 4 bitti:** Model taban çizgisini geçiyor, dayanıklılık tabloları hazır.

---

## Faz 5: Donanım ve gerçek veri (T10), Ocak – Şubat

**Donanımı beklerken (Aralık):**
- [ ] **5.1** Tetrahedral dizi için 3B baskı çerçevesini Fusion 360'ta tasarla (yarıçap belliyse). Yorgun olduğun akşamlar için iyi bir iş.

**Donanım gelince:**
- [ ] **5.2** Ses kartı testi: 4 kanal senkron mu? Bir el çırpmasıyla TDOA'lar tutarlı mı?
- [ ] **5.3** Diziyi monte et, mikrofonların gerçek konumlarını kumpasla ölç
- [ ] **5.4** Hoparlörle kalibrasyon: Bilinen ve ölçülmüş konumlardan ses çal, yöntemleri test et
- [ ] **5.5** Uçuş protokolü: Sabit noktalarda havada durma (ör. 8 azimut × 2 yükseklik × 2 mesafe) + yavaş düz geçişler. Her uçuşta uçuş kaydı.
- [ ] **5.6** Senkronizasyon: Motor çalışma anıyla ses ve uçuş kayıtlarını hizala
- [ ] **5.7** Gerçek konum verisi: Uçuş kaydından diziye göre azimut ve yükseliş hesapla
- [ ] **5.8** Değerlendirme: Klasik yöntemler + model gerçek veride. Simülasyon ile gerçek arasındaki farkın analizi. Gerekirse az miktarda gerçek veriyle ince ayar (fine-tuning).

**🚩 15 Ocak: Donanım yoksa B planı:** Simülasyon + STARSS23 tetrahedral gerçek kayıtlarla doğrulama + kendi drone'unun ses kayıtları. Tez "simülasyon tabanlı, gerçek tetrahedral kayıtlarla doğrulanmış" olarak çerçevelenir.

- [ ] **5.9** (İsteğe bağlı, en son) Modeli Jetson'a taşı

---

## Faz 6: Yazım (paralel yürür)

- [ ] **6.1** Literatür bölümü (Aralık – Ocak, her Cuma bloğu)
- [ ] **6.2** Teori bölümü: TDOA, GCC-PHAT, SRP-PHAT, MUSIC, tetrahedral geometri (Ocak)
- [ ] **6.3** **Literatür bölümünü Ocak sonunda danışmana gönder.** Geri bildirimi erken al.
- [ ] **6.4** Yöntem bölümü (Şubat)
- [ ] **6.5** Sonuçlar bölümü (Mart)
- [ ] **6.6** Giriş, Sonuç, Özet ve İngilizce Abstract (Nisan başı)
- [ ] **6.7** 🚩 **Tam taslak danışmana: 10 Nisan**

**Grafik kuralı:** İlk günden itibaren bütün grafikleri koddan, aynı stille ve PDF/SVG olarak üret. Mart'ta tek tek elle grafik çizmekle uğraşmazsın.

---

## Faz 7: Teslim (10 Nisan – Mayıs 2. hafta)

- [ ] **7.1** Enstitünün teslim prosedürünü **Mart'ta** öğren: intihal raporu eşiği, imzalar, format kontrolü, ciltleme
- [ ] **7.2** Danışman düzeltmeleri
- [ ] **7.3** İntihal raporu
- [ ] **7.4** Format kontrolü
- [ ] **7.5** Teslim

---

## Riskler ve önlemler

| Risk | Önlem |
|---|---|
| Donanım gecikir | Simülasyon öncelikli yaklaşım + 15 Ocak B planı |
| Model taban çizgisini geçemez | 10 Ocak karar noktası, problemi sadeleştirme |
| Yazıma zaman kalmaz | Her hafta Cuma yazım bloğu, Ocak'tan itibaren bölüm bölüm yazım |
| Danışmanın geri bildirimi gecikir | Bölümleri erken gönder, iki haftada bir ilerleme e-postası |
| Ses kartı senkron değil | 0.5'te sor, değilse hemen alternatif iste |

Related: [Tez](10%20Tez.md) · [Tez Taslak Yapısı](Tez%20Taslak%20Yapısı.md) · [Danışman Görüşmeleri](Danışman%20Görüşmeleri/Danışman%20Görüşmeleri.md)
