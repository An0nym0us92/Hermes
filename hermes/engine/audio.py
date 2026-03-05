"""
audio.py

Microphone recording and audio analysis system for Hermes.

This module captures raw microphone audio using the
`sounddevice` library and provides two outputs:

1) Raw audio buffer
   Used for Whisper speech transcription.

2) Real-time audio analysis
   Used for the animated visualizer in the floating pill UI.

The visualizer is driven by:

• overall audio loudness
• frequency band energy using FFT

Thread safety is required because the audio callback runs
in a separate thread from the main application.
"""

import sounddevice as sd
import numpy as np
import threading


class AudioRecorder:
    """
    Handles microphone recording and audio feature extraction.

    Responsibilities:

    • capture microphone input
    • buffer audio for transcription
    • compute loudness level
    • compute frequency bands for UI visualizer
    """

    # --------------------------------------------------
    # INITIALIZATION
    # --------------------------------------------------

    def __init__(self, sample_rate=16000):

        # Whisper works best with 16kHz audio
        self.sample_rate = sample_rate

        # Recording state flag
        self.recording = False

        # Collected audio chunks
        self.buffer = []

        # Real-time visualization metrics
        self._level = 0.0
        self._bands = np.zeros(7)

        # Thread lock for safe data sharing
        self._lock = threading.Lock()

    # --------------------------------------------------
    # START RECORDING
    # --------------------------------------------------

    def start(self):
        """
        Begin capturing microphone audio.
        """

        if self.recording:
            return

        self.recording = True

        self.buffer = []

        # Reset visualizer state
        self._level = 0.0
        self._bands = np.zeros(7)

        # --------------------------------------------------
        # AUDIO CALLBACK
        # --------------------------------------------------

        def callback(indata, frames, time_info, status):

            if not self.recording:
                return

            # Copy mono audio channel
            audio_chunk = indata[:, 0].copy()

            # Store chunk for transcription
            self.buffer.append(audio_chunk)

            # --------------------------------------------------
            # LOUDNESS ESTIMATION
            # --------------------------------------------------

            level = float(np.mean(np.abs(audio_chunk)))

            # --------------------------------------------------
            # FREQUENCY ANALYSIS (FFT)
            # --------------------------------------------------

            fft = np.fft.rfft(audio_chunk)

            magnitude = np.abs(fft)

            # Log compression improves visual balance
            magnitude = np.log1p(magnitude)

            freqs = np.fft.rfftfreq(len(audio_chunk), 1 / self.sample_rate)

            # Frequency bands used by visualizer
            band_edges = [50, 150, 300, 600, 1200, 2500, 5000, 8000]

            bands = []

            for i in range(len(band_edges) - 1):

                low = band_edges[i]
                high = band_edges[i + 1]

                indices = np.where(
                    (freqs >= low) & (freqs < high)
                )[0]

                if len(indices) > 0:
                    band_energy = np.mean(magnitude[indices])
                else:
                    band_energy = 0.0

                bands.append(band_energy)

            bands = np.array(bands)

            # --------------------------------------------------
            # PERCEPTUAL WEIGHTING
            # --------------------------------------------------

            weights = np.array([0.9, 1.0, 1.05, 1.1, 1.15, 1.2, 1.25])

            bands = bands * weights

            # Soft limiting
            bands = np.clip(bands, 0, 3.0)

            # Gentle compression
            bands = np.tanh(bands)

            # --------------------------------------------------
            # SMOOTHING
            # --------------------------------------------------

            with self._lock:

                # Smooth loudness changes
                self._level = 0.7 * self._level + 0.3 * level

                # Smooth band movement
                self._bands = 0.6 * self._bands + 0.4 * bands

        # --------------------------------------------------
        # CREATE AUDIO STREAM
        # --------------------------------------------------

        self.stream = sd.InputStream(
            samplerate=self.sample_rate,
            channels=1,
            dtype="float32",
            callback=callback
        )

        self.stream.start()

    # --------------------------------------------------
    # STOP RECORDING
    # --------------------------------------------------

    def stop(self):
        """
        Stop recording and return collected audio buffer.
        """

        self.recording = False

        if hasattr(self, "stream") and self.stream:

            try:
                self.stream.stop()
                self.stream.close()

            except Exception:
                pass

            finally:
                self.stream = None

        # Reset visualization state
        with self._lock:
            self._level = 0.0
            self._bands = np.zeros(7)

        if not self.buffer:
            return None

        return np.concatenate(self.buffer)

    # --------------------------------------------------
    # VISUALIZER ACCESSORS
    # --------------------------------------------------

    def get_level(self):
        """
        Return smoothed loudness level for UI animation.
        """

        with self._lock:
            return self._level

    def get_bands(self):
        """
        Return smoothed frequency band values for visualizer.
        """

        with self._lock:
            return self._bands.copy()