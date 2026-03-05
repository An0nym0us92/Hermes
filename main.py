"""
main.py

Application entry point for Hermes.

This file intentionally contains minimal logic.
It simply launches the HermesBootstrap orchestrator.
"""

from hermes.bootstrap import HermesBootstrap


def main():
    """Launch the Hermes application."""
    HermesBootstrap().run()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass