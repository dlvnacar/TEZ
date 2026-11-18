"""Ortam kontrolü. Çalıştır: uv run python scripts/check_env.py"""

import platform
import sys

import matplotlib
import numpy as np
import pyroomacoustics as pra
import scipy
import soundfile
import yaml

print(f"{'Python':<16}{sys.version.split()[0]} ({platform.machine()})")
for name, mod in [
    ("numpy", np),
    ("scipy", scipy),
    ("matplotlib", matplotlib),
    ("soundfile", soundfile),
    ("pyyaml", yaml),
    ("pyroomacoustics", pra),
]:
    print(f"{name:<16}{getattr(mod, '__version__', '?')}")

# Duman testi: yansımasız ortamda 4 mikrofon, 1 kaynak.
# Bu sadece kurulumu sınar; gerçek tetrahedral geometri Faz 2.1'de yazılacak.
fs = 16000
room = pra.AnechoicRoom(dim=3, fs=fs)
mics = np.array([[0.05, 0, 0], [-0.05, 0, 0], [0, 0.05, 0], [0, 0, 0.05]]).T
room.add_microphone_array(mics)
room.add_source([10.0, 5.0, 3.0], signal=np.random.default_rng(0).standard_normal(fs))
room.simulate()
print(f"\nSimülasyon tamam: {room.mic_array.signals.shape[0]} kanal, "
      f"{room.mic_array.signals.shape[1]} örnek")
