"""
transcriber.py

Whisper transcription worker for Hermes.

This module runs the Faster-Whisper model inside a
background thread. Audio buffers are submitted to a queue
and processed asynchronously.

Why a worker thread?

Speech transcription can take hundreds of milliseconds,
so performing it on the UI thread would freeze the
application.

The worker architecture allows Hermes to remain responsive
while transcription happens in the background.
"""

import threading
import queue

from faster_whisper import WhisperModel

from hermes.engine.sound import play_sound


class Transcriber:
    """
    Handles speech-to-text transcription using Faster-Whisper.
    """

    def __init__(self, config):
        self.config = config

        # Whisper model instance
        self.model = None

        # Queue of audio buffers waiting to be processed
        self.queue = queue.Queue()

        # Background worker thread
        self.worker = threading.Thread(
            target=self._worker_loop,
            daemon=True
        )

        # Control flag for worker loop
        self.running = True

    # -----------------------------------------------------
    # MODEL LOADING
    # -----------------------------------------------------

    def load_model(self):
        """
        Load Whisper model into memory.
        """

        print("Loading Whisper model...")

        try:
            self.model = WhisperModel(
                self.config.model_size,
                device="cpu",
                compute_type=self.config.compute_type
            )

            print("Model loaded.")

            # Play boot sound on successful load
            play_sound("boot", self.config)

        except Exception as e:
            print(f"Model load failed: {e}")
            raise

    # -----------------------------------------------------
    # WORKER CONTROL
    # -----------------------------------------------------

    def start(self):
        """
        Start transcription worker thread.
        """
        self.worker.start()

    def stop(self):
        """
        Stop worker thread.
        """
        self.running = False

    # -----------------------------------------------------
    # JOB SUBMISSION
    # -----------------------------------------------------

    def submit(self, audio_buffer, callback):
        """
        Submit audio for transcription.

        Parameters
        ----------
        audio_buffer : numpy array
        callback : function(text, error)
        """

        self.queue.put((audio_buffer, callback))

    # -----------------------------------------------------
    # WORKER LOOP
    # -----------------------------------------------------

    def _worker_loop(self):
        """
        Background worker that continuously processes
        transcription requests.
        """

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