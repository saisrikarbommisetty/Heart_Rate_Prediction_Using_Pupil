from collections import deque

class SignalBuffer:

    def __init__(self, maxlen=600):

        self.buffer = deque(maxlen=maxlen)

    def add(self, value):

        self.buffer.append(value)

    def get(self):

        return list(self.buffer)

    def clear(self):

        self.buffer.clear()

    def length(self):

        return len(self.buffer)