"""
paths.py

Centralized filesystem paths for the Hermes project.

Instead of computing fragile paths like parent.parent.parent
throughout the codebase, we define important directories here.

This ensures the project remains stable even if folders move
during refactors.
"""

from pathlib import Path


# ---------------------------------------------------------
# PROJECT ROOT
# ---------------------------------------------------------

# This file lives in:
# hermes/core/paths.py
#
# Therefore the project root is two levels above.

PROJECT_ROOT = Path(__file__).resolve().parents[2]


# ---------------------------------------------------------
# ASSETS
# ---------------------------------------------------------

ASSETS_DIR = PROJECT_ROOT / "assets"

ICONS_DIR = ASSETS_DIR / "icons"

SOUNDS_DIR = ASSETS_DIR / "sounds"

SCREENSHOTS_DIR = ASSETS_DIR / "screenshots"