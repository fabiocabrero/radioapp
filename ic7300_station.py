"""Ponto de entrada do executável (PyInstaller)."""
import ctypes.util
import sys
from pathlib import Path

if getattr(sys, "frozen", False) and sys.platform.startswith("linux"):
    # o sounddevice procura a PortAudio no sistema; no executável ela vai junto
    _find, _portaudio = ctypes.util.find_library, Path(sys._MEIPASS) / "libportaudio.so.2"
    ctypes.util.find_library = lambda name: str(_portaudio) if name == "portaudio" and _portaudio.exists() else _find(name)

from ic7300.main import main

if __name__ == "__main__":
    sys.exit(main())
