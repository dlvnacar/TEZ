# Tetrahedral Mikrofon Dizisiyle Pasif Akustik İHA Lokalizasyonu

Yüksek lisans tezi: kod, deneyler ve çalışma notları.

## Klasörler

| Klasör | İçerik |
|---|---|
| `src/tez/` | Tezin Python kodu (simülasyon, GCC-PHAT, SRP-PHAT, MUSIC, model) |
| `scripts/` | Çalıştırılabilir betikler (veri üretme, deney, grafik) |
| `configs/` | Deney ve simülasyon ayarları (YAML) |
| `notebooks/` | Keşif amaçlı Jupyter defterleri |
| `results/` | Küçük sonuç dosyaları (CSV) ve grafikler |
| `data/` | Veri (git'e girmez, bkz. [data/README.md](data/README.md)) |
| `notes/` | Çalışma notları, plan, deney günlüğü, bkz. [notes/README.md](notes/README.md) |

## Kurulum

```bash
uv sync
uv run python scripts/check_env.py
```

## Kurallar

1. Repo sadece Mac mini'de durur. Laptoptan VS Code Remote-SSH ile bağlanılır.
2. Veri ve büyük dosyalar git'e girmez.
3. Her çalışma oturumunun sonunda commit + push.
4. Her deney: ayar dosyası `configs/`'ta, sonuç `results/`'ta, yorum `notes/10 Tez/Deney Günlüğü/`'nde. Üçü commit kimliğiyle birbirine bağlanır.
