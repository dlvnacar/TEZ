"""Mikrofon dizisi geometrisi: konumlar, mikrofon çiftleri, en büyük gecikme."""
from itertools import combinations

import numpy as np

SPEED_OF_SOUND = 343.0  # m/s (yaklaşık 20 °C)


def tetrahedron_vertices(edge: float) -> np.ndarray:
    """Düzgün tetrahedronun 4 köşesi (m), şekil (4, 3). Ağırlık merkezi orijinde.

    0. mikrofon tepede (+z), 1-3. mikrofonlar yatay tabanda, 120° aralıkla.
    Kendi 30 cm'lik dizimiz ve sentetik veri için kullanılır.
    """
    h = edge * np.sqrt(2 / 3)        # tetrahedronun yüksekliği
    r_base = edge / np.sqrt(3)       # taban üçgeninin merkezden köşeye uzaklığı
    angles = np.deg2rad([0.0, 120.0, 240.0])
    base = np.stack(
        [r_base * np.cos(angles), r_base * np.sin(angles), np.full(3, -0.25 * h)],
        axis=1,
    )
    top = np.array([[0.0, 0.0, 0.75 * h]])
    return np.vstack([top, base])


def ring_array_positions(a, a2, h, r) -> np.ndarray:
    """Western Sydney 24 mikrofonlu dizinin konumları (m), şekil (24, 3).

    Sıra veri setinin koduyla aynı:
      - her halka i için a[] açılarında 3 mikrofon (6 halka x 3 = 18),
      - sonra 3. halkanın (indeks 2) yarıçap ve yüksekliğinde a2[] açılarında 6 mikrofon.
    Değerler oturumun alignment_params.json dosyasındaki mic_array bloğundan gelir.
    """
    positions = []
    for i in range(len(r)):
        for ang in np.deg2rad(a):
            positions.append([r[i] * np.cos(ang), r[i] * np.sin(ang), h[i]])
    for ang in np.deg2rad(a2):
        positions.append([r[2] * np.cos(ang), r[2] * np.sin(ang), h[2]])
    return np.array(positions)


def mic_pairs(n_mics: int) -> list[tuple[int, int]]:
    """Tüm mikrofon çiftleri. 4 mikrofon için 6 çift: (0,1), (0,2), ..., (2,3)."""
    return list(combinations(range(n_mics), 2))


def max_delay(positions: np.ndarray, c: float = SPEED_OF_SOUND) -> float:
    """Dizideki en büyük varış zamanı farkı (s) = en uzak iki mikrofonun mesafesi / ses hızı."""
    distances = [np.linalg.norm(positions[i] - positions[j])
                 for i, j in mic_pairs(len(positions))]
    return max(distances) / c
