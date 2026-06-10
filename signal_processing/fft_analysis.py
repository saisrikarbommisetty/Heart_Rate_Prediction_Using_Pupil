import numpy as np


def compute_fft(signal,
                fps=30):

    if len(signal) < 100:

        return [], []

    signal = np.array(signal)

    signal = signal - np.mean(signal)

    fft_values = np.fft.rfft(signal)

    magnitude = np.abs(
        fft_values
    )

    freq = np.fft.rfftfreq(
        len(signal),
        d=1/fps
    )

    return (
        freq.tolist(),
        magnitude.tolist()
    )