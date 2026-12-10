from itertools import combinations

import numpy as np
import pytest

from tez.geometry import max_delay, mic_pairs, ring_array_positions, tetrahedron_vertices

EDGES = [0.30, 0.45, 0.60, 1.00]

# Western Sydney, 11 Ekim 2024 oturumu (alignment_params.json -> mic_array)
A = [0, -120, -240]
A2 = [-40, -80, -160, -200, -280, -320]
H = [1.12, 0.92, 0.77, 0.6, 0.42, 0.02]
R = [0.1, 0.17, 0.25, 0.32, 0.42, 0.63]
SUBSET = [0, 3, 4, 5]  # 1, 4, 5, 6 numaralı mikrofonlar (hepsi 1. cihazda)


@pytest.mark.parametrize("edge", EDGES)
def test_tetrahedron_tum_kenarlar_esit(edge):
    v = tetrahedron_vertices(edge)
    for i, j in combinations(range(4), 2):
        assert np.isclose(np.linalg.norm(v[i] - v[j]), edge)


@pytest.mark.parametrize("edge", EDGES)
def test_tetrahedron_agirlik_merkezi_orijinde(edge):
    assert np.allclose(tetrahedron_vertices(edge).mean(axis=0), 0.0)


def test_ring_array_24_mikrofon():
    assert ring_array_positions(A, A2, H, R).shape == (24, 3)


def test_ring_array_ilk_mikrofon():
    # 1. mikrofon: yarıçap 0.10 m, açı 0°, yükseklik 1.12 m
    assert np.allclose(ring_array_positions(A, A2, H, R)[0], [0.10, 0.0, 1.12])


def test_alt_dizi_taban_ucgeni():
    # 4, 5, 6 numaralı mikrofonlar: 0.17 m yarıçapta eşkenar üçgen, kenar = 0.17 * sqrt(3)
    p = ring_array_positions(A, A2, H, R)[SUBSET]
    for i, j in [(1, 2), (1, 3), (2, 3)]:
        assert np.isclose(np.linalg.norm(p[i] - p[j]), 0.17 * np.sqrt(3))


def test_alt_dizi_en_buyuk_gecikme():
    # En uzak çift ~0.310 m -> 0.310 / 343 ≈ 0.903 ms
    p = ring_array_positions(A, A2, H, R)[SUBSET]
    assert np.isclose(max_delay(p) * 1000, 0.903, atol=0.005)


def test_dort_mikrofon_alti_cift():
    assert len(mic_pairs(4)) == 6
