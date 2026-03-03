import time
from pynput import keyboard


class HotkeyManager:
    def __init__(self, callback, key=keyboard.Key.f8, double_tap_interval=0.5):
        self.callback = callback
        self.key = key
        self.double_tap_interval = double_tap_interval
        self.last_press_time = 0
        self.listener = None

    def start(self):
        def on_press(k):
            if k == self.key:
                now = time.time()
                if now - self.last_press_time <= self.double_tap_interval:
                    self.callback()
                    self.last_press_time = 0
                else:
                    self.last_press_time = now

        self.listener = keyboard.Listener(on_press=on_press)
        self.listener.start()

    def stop(self):
        if self.listener:
            self.listener.stop()