"""İlk gerçek grafik: Western Sydney 11 Ekim, 1. cihaz, 4 mikrofonlu alt dizi, GCC-PHAT."""
import soundfile as sf
from tez.features import gcc_phat
from tez.geometry import mic_pairs
import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as  plt




WAV = "data/raw/western_sydney/Oct_11_2024/device_1_nosync.wav"
FS = 48000      # örnekleme hızı: saniyede 48000 örnek
CH= [0, 3, 4, 5] # 1, 4, 5, 6 numaralı mikrofonlar (Python 0'dan sayar)
T0= 82.0 + 30.0 # # 82 s atla (JSON'daki skip_seconds), sonra 30 s daha ilerle
DUR = 1.0 # # 1 saniyelik pencere
MAX_TAU = 0.000903 # alt dizimizin en büyük gecikmesi ( geometry.py den)
audio, fs = sf.read(WAV, start=int(T0 * FS), frames=int(DUR * FS), dtype="float64")
print(" okunan verinin şekli:", audio.shape)

x = audio[:, CH]
print("Seçilen 4 kanalın şekli:", x.shape)

fig, axes = plt.subplots(2, 3, figsize=(12, 6), sharex=True)

for ax, (i, j) in zip(axes.ravel(), mic_pairs(4)):
    tau, cc, lags = gcc_phat(x[:, i], x[:, j], FS, max_tau=MAX_TAU)
    print(f"mik {CH[i]+1}-{CH[j]+1}: {tau*1000:+.3f} ms ({round(tau*FS):+d} örnek)")
    ax.plot(lags * 1000, cc) # GCC-PHAT eğrisi
    ax.axvline(tau * 1000, color="r", ls="--")
    ax.set_title(f"mik {CH[i]+1}-{CH[j]+1}: {round(tau*FS):+d} örnek")
    ax.set_xlabel("gecikme (ms)")


fig.suptitle(f"GCC-PHAT, {T0:.0f}-{T0+DUR:.0f}. saniye")
fig.tight_layout()
fig.savefig("results/ilk_grafik.png", dpi=120)
print("Grafik kaydedildi: results/ilk_grafik.png")