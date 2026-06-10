import cv2
import numpy as np


def extract_features(roi):

    gray = cv2.cvtColor(
        roi,
        cv2.COLOR_BGR2GRAY
    )

    mean_intensity = np.mean(gray)

    variance = np.var(gray)

    brightness = np.max(gray)

    peak_amplitude = (
        np.max(gray)
        - np.min(gray)
    )

    return {

        "mean_intensity":
        float(mean_intensity),

        "variance":
        float(variance),

        "brightness":
        float(brightness),

        "peak_amplitude":
        float(peak_amplitude)
    }