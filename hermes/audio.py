import sounddevice as sd
import numpy as np


class AudioRecorder:
    def __init__(self, sample_rate=16000):
        self.sample_rate = sample_rate
        self.recording = False
        self.buffer = []

    def start(self):
        if self.recording:
            return

        self.recording = True
        self.buffer = []

        def callback(indata, frames, time, status):
            if self.recording:
                self.buffer.append(indata[:, 0].copy())

        self.stream = sd.InputStream(
            samplerate=self.sample_rate,
            channels=1,
            dtype="float32",
            callback=callback
        )

        self.stream.start()

    def stop(self):
        self.recording = False

        if hasattr(self, "stream") and self.stream:
            try:
                self.stream.stop()
                self.stream.close()
            except Exception:
                pass
            finally:
                self.stream = None

        if not self.buffer:
            return None

        return np.concatenate(self.buffer)