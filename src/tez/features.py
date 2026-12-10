"""Öznitelik çıkarımı: GCC-PHAT (sonra log-Mel ve MFCC eklenecek)."""
import numpy as np


def gcc_phat(x1: np.ndarray, x2: np.ndarray, fs: int, max_tau: float | None = None):
    """İki mikrofon sinyali arasındaki gecikmeyi GCC-PHAT ile bulur.

    x2, x1'den tau saniye SONRA geliyorsa tau > 0 olur.
    max_tau verilirse eğri sadece fiziksel olarak mümkün aralıkta (±max_tau) tutulur.

    Döndürür: (tau [s], cc [eğri], lags [s])
    """
    n = len(x1) + len(x2)                       # dairesel korelasyonu önlemek için sıfır doldurma
    X1 = np.fft.rfft(x1, n=n)
    X2 = np.fft.rfft(x2, n=n)
    R = X2 * np.conj(X1)                        # çapraz güç spektrumu
    R /= np.abs(R) + 1e-12                      # PHAT: genliği at, sadece fazı tut
    cc = np.fft.irfft(R, n=n)                   # zamana dön: tepe noktası = gecikme

    max_shift = n // 2
    if max_tau is not None:
        max_shift = min(int(fs * max_tau), max_shift)
    cc = np.concatenate((cc[-max_shift:], cc[: max_shift + 1]))   # -max_shift ... +max_shift
    lags = np.arange(-max_shift, max_shift + 1) / fs
    tau = lags[np.argmax(np.abs(cc))]
    return tau, cc, lags
