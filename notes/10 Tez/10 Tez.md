---
title: Tez
tags: [tez]
aliases: [Tez Ana Sayfa]
---

# Tez: Tetrahedral Mikrofon Dizisiyle Pasif Akustik İHA Lokalizasyonu

**Teslim:** Mayıs 2027, 2. hafta. **Tam taslak danışmana:** En geç 10 Nisan.

## Yaklaşım

- **Simülasyon öncelikli:** `pyroomacoustics` ile kendi tetrahedral dizinin simülasyonu. Ses kaynağı olarak gerçek drone sesleri (kendi drone'unun kayıtları dahil).
- **Klasik yöntemlerle taban çizgisi:** GCC-PHAT, SRP-PHAT, MUSIC. Asıl model bunları geçmeli.
- **Gerçek veri doğrulama içindir.** Donanım gelince (mikrofon, ses kartı, Jetson Nano) gerçek kayıtlar alınır.
- **Jetson'a taşımak isteğe bağlı son adım.** Eğitim ve test Mac mini'de yapılır.

## Kilometre taşları

| Tarih | Hedef | Durum |
|---|---|---|
| 17–23 Kas | Danışman görüşmesi, bölüm başlıkları, 15–20 temel makale | ☐ |
| 24 Kas – 14 Ara | Simülasyon altyapısı ve klasik yöntemler çalışıyor | ☐ |
| 15 Ara – 31 Oca | Asıl model ve sentetik veri deneyleri. Literatür ve yöntem bölümleri yazılıyor | ☐ |
| 15 Ocak | **Donanım kontrolü: Gelmediyse B planı devreye girer** | ☐ |
| Şubat | Gerçek veriyle doğrulama (ya da B planı), sonuç tabloları | ☐ |
| Mart – 10 Nisan | Yazım, tam taslak danışmana | ☐ |
| 10 Nis – Mayıs | Düzeltmeler, intihal raporu, format, teslim | ☐ |

## Bölümler

- [Aralık 2026 Planı](Aralık%202026%20Planı.md): **Bu ayın haftalık hedefleri.**
- [Kararlar](Kararlar.md): Verilmiş ve açık kararlar, gerekçeleriyle.
- [Tez Çalışma Listesi](Tez%20Çalışma%20Listesi.md): **Adım adım bütün iş planı.** Ne yapacağını bilmediğinde buraya bak.
- [Literatür](Literatür/Literatür.md): Okuma listesi ve makale notları.
- [Deney Günlüğü](Deney%20Günlüğü/Deney%20Günlüğü.md): Her deneyin ayarları, sonuçları ve yorumu.
- [Danışman Görüşmeleri](Danışman%20Görüşmeleri/Danışman%20Görüşmeleri.md): Her toplantının notları ve kararları.
- [Tez Taslak Yapısı](Tez%20Taslak%20Yapısı.md): Bölüm planı ve hangi bölümün ne zaman yazılacağı.

Related: [Plan 2027](../Plan%202027.md)
