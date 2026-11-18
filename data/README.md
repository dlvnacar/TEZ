# data/

Bu klasörün içeriği **git'e girmez**. Sadece bu açıklama dosyası takip edilir.

- `raw/drone_audio/`: Açık veri setlerinden ve kendi drone'undan ses kayıtları
- `sim/`: Simülasyonla üretilen veri setleri (`configs/` içindeki ayar dosyası ve seed ile her zaman yeniden üretilebilir)
- `real/`: Donanım geldikten sonra alınan gerçek kayıtlar ve uçuş kayıtları

**Yedek:** `raw/` ve `real/` klasörlerini haftada bir harici diske kopyala. `sim/` için yedek gerekmez.
