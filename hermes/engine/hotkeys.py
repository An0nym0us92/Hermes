"""
hotkeys.py

Global keyboard listener for Hermes.

This module listens for a specific key press at the operating
system level and triggers the Hermes recording toggle when
a double-tap of that key is detected.

Why double-tap?
---------------

A single key press is easy to trigger accidentally. Using a
double-tap gesture makes activation intentional while still
remaining fast and ergonomic.

Example behavior:

User presses F8 twice quickly
        ↓
HotkeyManager detects double tap
        ↓
callback() executed
        ↓
Hermes toggles recording
"""

import time
from pynput import keyboard


class HotkeyManager:
    """
    Handles global keyboard shortcuts.

    The manager runs a background listener thread using the
    `pynput` library. When the configured key is pressed twice
    within a short time window, the provided callback function
    is executed.
    """

    # --------------------------------------------------
    # INITIALIZATION
    # --------------------------------------------------

    def __init__(self, callback, key=keyboard.Key.f8, double_tap_interval=0.5):
        """
        Parameters
        ----------
        callback : function
            Function executed when the hotkey activates.

        key : pynput keyboard key
            Key used as the trigger (default: F8).

        double_tap_interval : float
            Maximum time allowed between key presses
            for a double tap to register.
        """

        self.callback = callback
        self.key = key
        self.double_tap_interval = double_tap_interval

        # Timestamp of last key press
        self.last_press_time = 0

        # Keyboard listener instance
        self.listener = None

    # --------------------------------------------------
    # START LISTENER
    # --------------------------------------------------

    def start(self):
        """
        Start global keyboard listener.
        """

        def on_press(k):

            # Only react to the configured key
            if k == self.key:

                now = time.time()

                # Detect double tap
                if now - self.last_press_time <= self.double_tap_interval:

                    self.callback()

                    # Reset timer
                    self.last_press_time = 0

                else:
                    self.last_press_time = now

        # Create listener running in background thread
        self.listener = keyboard.Listener(on_press=on_press)

        self.listener.start()

    # --------------------------------------------------
    # STOP LISTENER
    # --------------------------------------------------

    def stop(self):
        """
        Stop keyboard listener.
        """

        if self.listener:
            self.listener.stop()