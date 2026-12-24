# PyInstaller: pasta autocontida com o app (Python, PySide6, numpy, dados e a biblioteca do FT8). Uso: python installer/build.py
import subprocess
import sys
from pathlib import Path

from PyInstaller.utils.hooks import collect_all

# vosk (reconhecimento offline do indicativo falado) é opcional: entra no instalador se estiver instalado
try:
    vosk_datas, vosk_bins, vosk_hidden = collect_all("vosk")
except Exception:  # noqa: BLE001
    vosk_datas, vosk_bins, vosk_hidden = [], [], []

root = Path(SPECPATH).parent  # noqa: F821  (SPECPATH é definido pelo PyInstaller)

sys.path.insert(0, str(root))
from ic7300 import __version__  # noqa: E402
from ic7300.ft8 import _DLL  # noqa: E402

if not _DLL.exists():
    raise SystemExit(f"{_DLL.name} não existe: rode python build_native.py")
extra_bins = []
if sys.platform.startswith("linux"):  # no Windows e no macOS o sounddevice já traz a PortAudio
    out = subprocess.run(["/sbin/ldconfig", "-p"], capture_output=True, text=True, check=True).stdout
    portaudio = next((ln.split("=>")[1].strip() for ln in out.splitlines() if "libportaudio.so.2" in ln), None)
    if not portaudio:
        raise SystemExit("PortAudio não encontrada (apt install libportaudio2)")
    extra_bins = [(portaudio, ".")]

a = Analysis(
    [str(root / "ic7300_station.py")],
    pathex=[str(root)],
    datas=[(str(root / "ic7300" / "data"), "ic7300/data"), (str(_DLL), "ic7300/native")] + vosk_datas,
    binaries=vosk_bins + extra_bins,
    hiddenimports=vosk_hidden,
    excludes=["tkinter", "matplotlib", "scipy", "pandas", "IPython", "pytest", "ruff", "vulture", "PyInstaller",
              "PySide6.QtWebEngineCore", "PySide6.QtWebEngineWidgets", "PySide6.QtQml", "PySide6.QtQuick", "PySide6.Qt3DCore",
              "PySide6.QtMultimedia", "PySide6.QtPdf", "PySide6.QtCharts", "PySide6.QtDataVisualization"],
    noarchive=False,
)
pyz = PYZ(a.pure)  # noqa: F821
exe = EXE(  # noqa: F821
    pyz, a.scripts, [], exclude_binaries=True, name="IC7300Station", console=False,
    icon=str(root / "installer" / "ic7300.ico") if sys.platform == "win32" else None,
)
coll = COLLECT(exe, a.binaries, a.datas, name="IC7300Station")  # noqa: F821
if sys.platform == "darwin":
    app = BUNDLE(coll, name="IC-7300 Station.app", icon=str(root / "installer" / "ic7300.png"),  # noqa: F821
                 bundle_identifier="br.com.pr2fab.ic7300station", version=__version__,
                 info_plist={"NSHighResolutionCapable": True, "LSMinimumSystemVersion": "12.0",
                             "NSMicrophoneUsageDescription": "Receber o áudio do rádio (USB Audio CODEC) e do microfone."})
