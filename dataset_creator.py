import cv2
import random

from cv_module.camera_processor import CameraProcessor
from models.feature_extraction import extract_features
from utils.save_results import save_row

processor = CameraProcessor()

print("Collecting Dataset...")
print("Press ESC to stop")

while True:

    frame, roi = processor.get_frame()

    if roi is not None:

        features = extract_features(roi)

        frequency = random.uniform(
            1.0,
            1.8
        )

        bpm = frequency * 60

        row = {

            "MeanIntensity":
            features["mean_intensity"],

            "Variance":
            features["variance"],

            "Brightness":
            features["brightness"],

            "PeakAmplitude":
            features["peak_amplitude"],

            "Frequency":
            frequency,

            "HeartRate":
            bpm
        }

        save_row(row)

    cv2.imshow(
        "Dataset Collection",
        frame
    )

    key = cv2.waitKey(1)

    if key == 27:
        break

cv2.destroyAllWindows()