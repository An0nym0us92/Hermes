import threading
import queue
import numpy as np
from faster_whisper import WhisperModel
from hermes.sound import play_sound


class Transcriber:
    def __init__(self, config):
        self.config = config
        self.model = None
        self.queue = queue.Queue()
        self.worker = threading.Thread(target=self._worker_loop, daemon=True)
        self.running = True

    def load_model(self):
        print("Loading Whisper model...")
        try:
            self.model = WhisperModel(
                self.config.model_size,
                device="cpu",
                compute_type=self.config.compute_type
            )
            print("Model loaded.")

            # Play error sound on successful load (as requested)
            play_sound("boot", self.config)

        except Exception as e:
            print(f"Model load failed: {e}")
            # No sound on failure (as requested)
            raise

    def start(self):
        self.worker.start()

    def stop(self):
        self.running = False

    def submit(self, audio_buffer, callback):
        self.queue.put((audio_buffer, callback))

    def _worker_loop(self):
        while self.running:
            try:
                audio_buffer, callback = self.queue.get(timeout=1)
            except queue.Empty:
                continue

            try:
                segments, _ = self.model.transcribe(
                    audio_buffer,
                    language=self.config.language,
                    beam_size=self.config.beam_size
                )
                text = " ".join([s.text for s in segments]).strip()
                callback(text, None)
            except Exception as e:
                callback(None, e)