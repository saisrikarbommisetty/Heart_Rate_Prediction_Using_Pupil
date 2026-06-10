import numpy as np

from utils.signal_buffer import SignalBuffer

buffer = SignalBuffer(
    maxlen=600
)


def update_signal(value):

    buffer.add(value)

    return buffer.get()