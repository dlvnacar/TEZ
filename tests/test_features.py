import numpy as np
import pytest

from tez.features import gcc_phat

FS = 48000
MAX_TAU = 0.000903          # alt dizimizin en büyük gecikmesi (geometry testinden)
rng = np.random.default_rng(0)
x = rng.standard_normal(FS)  # 1 s beyaz gürültü


def geciktir(sig, k):
    """Sinyali k örnek geciktir (k < 0 ise öne al)."""
    return np.concatenate([np.zeros(k), sig[:-k]]) if k > 0 else np.concatenate([sig[-k:], np.zeros(-k)])


@pytest.mark.parametrize("k", [10, -10, 0, 43])
def test_bilinen_gecikmeyi_bulur(k):
    tau, _, _ = gcc_phat(x, geciktir(x, k), FS, max_tau=MAX_TAU)
    assert round(tau * FS) == k


def test_gurultulu_sinyalde_bulur():
    # 0 dB SNR: sinyal kadar güçlü bağımsız gürültü eklenmiş
    y = geciktir(x, 10) + rng.standard_normal(FS)
    tau, _, _ = gcc_phat(x, y, FS, max_tau=MAX_TAU)
    assert round(tau * FS) == 10


def test_pencere_boyu():
    # ±43 örnek -> 87 değer (CNN'e girecek GCC-PHAT vektörünün boyu)
    _, cc, lags = gcc_phat(x, geciktir(x, 5), FS, max_tau=MAX_TAU)
    assert len(cc) == len(lags) == 2 * 43 + 1
