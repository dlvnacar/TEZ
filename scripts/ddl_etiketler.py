"""DDL (Zenodo 6459183) gerçek veri zip'ini İNDİRMEDEN etiket dağılımını çıkarır.
Zip'in sadece içindekiler listesini HTTP range isteğiyle okur; etiketler dosya adlarında kodlu.

Dosya adı örneği: 20210329141240MINI0030240312886R290321-T004-005236.wav
  20210329141240 zaman (YYYYAAGGssddss) | MINI sınıf | 003 azimut (°) | 024 mesafe (m)
  031 irtifa (m) | 2886 sıcaklık (0,1 K) | R gerçek/S sentetik | 290321-T004 oturum | 005236 sıra

Çalıştır:  uv run --with remotezip python scripts/ddl_etiketler.py
Çıktı:     results/ddl_dosyalar.txt (ham liste) + results/ddl_etiketler.csv + ekranda özet
"""

import collections
import csv
import math
import os
import re

from remotezip import RemoteZip

URL = "https://zenodo.org/records/6459183/files/MLSP_2022_Real_Data.zip?download=1"
PAT = re.compile(r"^(\d{14})([A-Z0-9]{4})(\d{3})(\d{3})(\d{3})(\d{4})([RS])(.+)-(\d+)$")

with RemoteZip(URL) as z:
    files = [i for i in z.infolist() if not i.filename.endswith("/")]

os.makedirs("results", exist_ok=True)
with open("results/ddl_dosyalar.txt", "w") as f:
    f.writelines(f"{i.filename}\t{i.file_size}\n" for i in files)

rows, bad = [], []
for i in files:
    m = PAT.match(os.path.splitext(os.path.basename(i.filename))[0])
    if not m:
        bad.append(i.filename)
        continue
    t, cls, az, rng, alt, temp, typ, sess, seq = m.groups()
    rows.append({"dosya": i.filename, "zaman": t, "sinif": cls, "azimut": int(az),
                 "mesafe_m": int(rng), "irtifa_m": int(alt), "sicaklik_K": int(temp) / 10,
                 "tip": typ, "oturum": sess, "sira": int(seq), "boyut_bayt": i.file_size})

with open("results/ddl_etiketler.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)

print(f"{len(files)} dosya, çözülen {len(rows)}, çözülemeyen {len(bad)} {bad[:3]}")
print("Sınıflar:", dict(collections.Counter(r["sinif"] for r in rows)))
drone = [r for r in rows if r["sinif"] != "XXXX"]
print("Oturumlar (drone):", dict(sorted(collections.Counter(r["oturum"] for r in drone).items())))
for key, b in [("azimut", 30), ("mesafe_m", 25), ("irtifa_m", 5)]:
    c = collections.Counter(r[key] // b * b for r in drone)
    print(f"{key} ({b}'lik kutular):", ", ".join(f"{k}:{v}" for k, v in sorted(c.items())))
print(f"irtifa > mesafe olan parça: {sum(r['irtifa_m'] > r['mesafe_m'] for r in drone)} / {len(drone)}"
      " (çoksa 'mesafe' yatay mesafedir)")
