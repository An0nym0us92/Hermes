"""
bridge.py

EngineBridge connects the Hermes engine to the Qt UI system.

Why this exists
---------------

The Hermes engine is intentionally written without any direct
dependency on Qt. It communicates using simple Python callbacks.

Qt widgets, however, expect communication through Qt signals.

EngineBridge acts as an adapter that converts engine callbacks
into Qt signals so UI components can react to state changes
in a thread-safe and Qt-friendly way.

Architecture Flow
-----------------

Hermes Engine
    ↓ (callback)
EngineBridge
    ↓ (Qt signal)
UI Components (pill, settings, etc.)
"""

from PySide6.QtCore import QObject, Signal


class EngineBridge(QObject):
    """
    Adapter between Hermes engine events and Qt signals.
    """

    # Qt signal emitted whenever engine state changes
    state_changed = Signal(str)

    def __init__(self, engine):
        super().__init__()

        # Reference to the Hermes engine
        self.engine = engine

        # Register bridge as a listener for engine state changes
        self.engine.add_state_listener(self._engine_state_changed)

    def _engine_state_changed(self, state):
        """
        Called by HermesApp when the engine state changes.

        This method simply forwards the state through a Qt signal.
        """

        self.state_changed.emit(state)