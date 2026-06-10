import pandas as pd
import os

FILE_PATH = "dataset/pupil_dataset.csv"


def save_row(data):

    columns = [
        "MeanIntensity",
        "Variance",
        "Brightness",
        "PeakAmplitude",
        "Frequency",
        "HeartRate"
    ]

    df = pd.DataFrame(
        [data],
        columns=columns
    )

    if not os.path.exists(FILE_PATH):

        df.to_csv(
            FILE_PATH,
            index=False
        )

    else:

        df.to_csv(
            FILE_PATH,
            mode="a",
            header=False,
            index=False
        )