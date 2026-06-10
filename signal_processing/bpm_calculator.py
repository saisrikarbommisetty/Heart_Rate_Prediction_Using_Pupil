import numpy as np

def calculate_bpm(
        freq,
        magnitude
):

    if len(freq) == 0:
        return 0

    peak_index = np.argmax(
        magnitude
    )

    peak_frequency = freq[
        peak_index
    ]

    bpm = peak_frequency * 60

    return round(bpm, 2)