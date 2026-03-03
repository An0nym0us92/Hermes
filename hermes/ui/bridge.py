from PySide6.QtCore import QObject, Signal


class EngineBridge(QObject):
    state_changed = Signal(str)

    def __init__(self, engine):
        super().__init__()
        self.engine = engine
        self.engine.add_state_listener(self._engine_state_changed)

    def _engine_state_changed(self, state):
        self.state_changed.emit(state)