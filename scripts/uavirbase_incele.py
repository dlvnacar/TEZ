"""UaVirBASE zip'ini açmadan özetler: etiket dağılımı, WAV formatı, mikrofon koordinatları,
en düzgün 4 mikrofonlu (tetrahedron) alt kümeler.

Çalıştır:  uv run python scripts/uavirbase_incele.py [zip_yolu]
"""

import collections
import itertools
import json
import math
import struct
import sys
import zipfile

ZIP = sys.argv[1] if len(sys.argv) > 1 else "data/raw/uavirbase/Microphone_array.zip"
R_EARTH = 6371008.8

z = zipfile.ZipFile(ZIP)
labels = [json.loads(z.read(i)) for i in z.infolist() if i.filename.endswith("label.json")]
drone = [r["drone"] for r in labels if r["drone"]["sound_source"] == "Drone"]
print(f"Kayıt: {len(labels)} (drone: {len(drone)}, ortam gürültüsü: {len(labels) - len(drone)})")
for key in ["type", "movement", "distance", "height", "azimuth", "rotation"]:
    print(f"  {key:9s}", dict(collections.Counter(d[key] for d in drone)))
pos = collections.Counter((d["distance"], d["height"], d["azimuth"]) for d in drone)
print(f"Benzersiz (mesafe, yükseklik, azimut) konumu: {len(pos)}")

# WAV formatı (ilk drone kaydı)
wav = next(i for i in z.infolist() if i.filename.endswith(".wav"))
head = z.open(wav).read(4096)
p = 12
while p < len(head) - 8:
    cid, size = head[p:p + 4], struct.unpack("<I", head[p + 4:p + 8])[0]
    if cid == b"fmt ":
        _, ch, fs, _, _, bits = struct.unpack("<HHIIHH", head[p + 8:p + 24])
    if cid == b"data":
        print(f"WAV: {ch} kanal, {fs} Hz, {bits} bit, {size / (ch * fs * bits / 8):.1f} s")
        break
    p += 8 + size

# Mikrofon koordinatları: dizi merkezine göre doğu, kuzey, yükseklik (m)
ma = labels[0]["microphone_array"]
lat0, lon0 = float(ma["center_latitude"]), float(ma["center_longitude"])
mic = {}
for m in ma["microphones"]:
    e = math.radians(float(m["longitude"]) - lon0) * R_EARTH * math.cos(math.radians(lat0))
    n = math.radians(float(m["latitude"]) - lat0) * R_EARTH
    mic[m["channel"]] = (e, n, float(m["height"]))
print("\nMikrofonlar (doğu, kuzey, yükseklik) [m]:")
for ch, xyz in mic.items():
    print(f"  {ch}: ({xyz[0]:+.3f}, {xyz[1]:+.3f}, {xyz[2]:.2f})")


def volume(q):
    a, b, c, d = (mic[i] for i in q)
    u, v, w = ([x[j] - a[j] for j in range(3)] for x in (b, c, d))
    return abs(u[0] * (v[1] * w[2] - v[2] * w[1]) - u[1] * (v[0] * w[2] - v[2] * w[0])
               + u[2] * (v[0] * w[1] - v[1] * w[0])) / 6


res = []
for q in itertools.combinations(sorted(mic), 4):
    edges = [math.dist(mic[a], mic[b]) for a, b in itertools.combinations(q, 2)]
    regular = (sum(edges) / 6) ** 3 / (6 * math.sqrt(2))
    res.append((volume(q) / regular, q, sorted(edges)))
res.sort(reverse=True)
print("\nEn düzgün tetrahedron alt kümeleri (1.00 = düzgün tetrahedron):")
for ratio, q, edges in res[:4]:
    print(f"  kanallar {q}: hacim oranı {ratio:.2f}, kenarlar {[round(e, 2) for e in edges]} m")
