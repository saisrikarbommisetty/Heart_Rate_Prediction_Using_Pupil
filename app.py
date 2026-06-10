from flask import Flask
from flask import render_template
from flask import Response
from flask import jsonify

import cv2
import numpy as np

from cv_module.camera_processor import CameraProcessor

from models.feature_extraction import extract_features

from signal_processing.bandpass_filter import bandpass_filter

from signal_processing.fft_analysis import compute_fft

from signal_processing.bpm_calculator import calculate_bpm

from utils.signal_buffer import SignalBuffer

app = Flask(__name__)

processor = CameraProcessor()

signal_buffer = SignalBuffer(
    maxlen=300
)

latest_roi = None


@app.route("/")
def home():

    return render_template(
        "index.html"
    )


def generate_frames():

    global latest_roi

    while True:

        frame, roi = processor.get_frame()

        if frame is None:
            continue

        if roi is not None:

            latest_roi = roi

            gray = cv2.cvtColor(
                roi,
                cv2.COLOR_BGR2GRAY
            )

            # Ignore completely black ROI
            if np.mean(gray) > 5:

                try:

                    features = extract_features(
                        roi
                    )

                    signal_buffer.add(
                        features[
                            "mean_intensity"
                        ]
                    )

                except Exception as e:

                    print(
                        "Feature Extraction Error:",
                        e
                    )

        ret, buffer = cv2.imencode(
            ".jpg",
            frame
        )

        frame = buffer.tobytes()

        yield (
            b'--frame\r\n'
            b'Content-Type: image/jpeg\r\n\r\n'
            + frame +
            b'\r\n'
        )


@app.route("/video_feed")
def video_feed():

    return Response(
        generate_frames(),
        mimetype=
        'multipart/x-mixed-replace; boundary=frame'
    )


def generate_roi():

    global latest_roi

    while True:

        if latest_roi is None:

            blank = np.zeros(
                (240, 320, 3),
                dtype=np.uint8
            )

            cv2.putText(
                blank,
                "NO EYE DETECTED",
                (20, 120),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 0, 255),
                2
            )

            ret, buffer = cv2.imencode(
                ".jpg",
                blank
            )

            roi = buffer.tobytes()

        else:

            ret, buffer = cv2.imencode(
                ".jpg",
                latest_roi
            )

            roi = buffer.tobytes()

        yield (
            b'--frame\r\n'
            b'Content-Type: image/jpeg\r\n\r\n'
            + roi +
            b'\r\n'
        )


@app.route("/roi_feed")
def roi_feed():

    return Response(
        generate_roi(),
        mimetype=
        'multipart/x-mixed-replace; boundary=frame'
    )


@app.route("/live_data")
def live_data():

    signal = signal_buffer.get()

    if len(signal) < 30:

        return jsonify({

                "heart_rate": 0,

                "frequency": 0,

                "quality": 0,

                "frames": 0,

                "signal": [],

                "fft": []

        })

    filtered_signal = bandpass_filter(
        signal
    )

    freq, magnitude = compute_fft(
        filtered_signal
    )

    bpm = calculate_bpm(
        freq,
        magnitude
    )
    print("Freq Length:", len(freq))
    print("Magnitude Length:", len(magnitude))
    print("BPM:", bpm)

    return jsonify({

        "heart_rate": round(
            bpm,
            2
        ),

        "frequency": round(
            bpm / 60,
            2
        ),

        "quality": min(
            100,
            int(len(signal) / 6)
        ),

        "frames": len(signal),

        "signal":
        filtered_signal[-100:].tolist()
        if hasattr(
            filtered_signal,
            "tolist"
        )
        else filtered_signal[-100:],

        "fft":
        magnitude[-100:]
        if len(magnitude)
        else []

    })


if __name__ == "__main__":

    app.run(
        debug=True
    )