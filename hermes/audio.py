import sounddevice as sd
import numpy as np
import threading


class AudioRecorder:
    def __init__(self, sample_rate=16000):
        self.sample_rate = sample_rate
        self.recording = False
        self.buffer = []

        self._level = 0.0
        self._bands = np.zeros(7)

        self._lock = threading.Lock()

    def start(self):
        if self.recording:
            return

        self.recording = True
        self.buffer = []
        self._level = 0.0
        self._bands = np.zeros(7)

        def callback(indata, frames, time, status):
            if not self.recording:
                return

            audio_chunk = indata[:, 0].copy()
            self.buffer.append(audio_chunk)

            # ---- Overall loudness ----
            level = float(np.mean(np.abs(audio_chunk)))

            # ---- FFT ----
            fft = np.fft.rfft(audio_chunk)
            magnitude = np.abs(fft)

            # Log compression for better balance
            magnitude = np.log1p(magnitude)

            freqs = np.fft.rfftfreq(len(audio_chunk), 1 / self.sample_rate)

            band_edges = [50, 150, 300, 600, 1200, 2500, 5000, 8000]

            bands = []

            for i in range(len(band_edges) - 1):
                low = band_edges[i]
                high = band_edges[i + 1]

                indices = np.where((freqs >= low) & (freqs < high))[0]

                if len(indices) > 0:
                    band_energy = np.mean(magnitude[indices])
                else:
                    band_energy = 0.0

                bands.append(band_energy)

            bands = np.array(bands)

            # Static perceptual weighting (balanced)
            weights = np.array([0.9, 1.0, 1.05, 1.1, 1.15, 1.2, 1.25])
            bands = bands * weights

            # Soft limiting instead of normalization
            bands = np.clip(bands, 0, 3.0)

            # Gentle compression
            bands = np.tanh(bands)

            with self._lock:
                self._level = 0.7 * self._level + 0.3 * level
                self._bands = 0.6 * self._bands + 0.4 * bands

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

        with self._lock:
            self._level = 0.0
            self._bands = np.zeros(7)

        if not self.buffer:
            return None

        return np.concatenate(self.buffer)

    def get_level(self):
        with self._lock:
            return self._level

    def get_bands(self):
        with self._lock:
            return self._bands.copy()