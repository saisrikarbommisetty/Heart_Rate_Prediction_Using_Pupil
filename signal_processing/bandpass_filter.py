from scipy.signal import butter
from scipy.signal import filtfilt


def bandpass_filter(
        signal,
        lowcut=0.8,
        highcut=3.0,
        fs=30
):

    if len(signal) < 100:
        return signal

    nyquist = 0.5 * fs

    low = lowcut / nyquist
    high = highcut / nyquist

    b, a = butter(
        3,
        [low, high],
        btype="band"
    )

    return filtfilt(
        b,
        a,
        signal
    )