"""Gera o pacote deste sistema em installer/Output. Uso: python installer/build.py

Windows: Setup.exe (Inno Setup 6). macOS: .dmg. Linux: .AppImage (appimagetool no PATH ou em APPIMAGETOOL) ou .tar.gz sem ele.
Pré-requisitos: pip install pyinstaller ziglang; python build_native.py. Os temporários ficam na pasta temporária do sistema.
"""
import os
import platform
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(root))
from ic7300 import __version__  # noqa: E402

work = Path(tempfile.gettempdir()) / "ic7300_build"
dist = work / "dist"
out = root / "installer" / "Output"
out.mkdir(parents=True, exist_ok=True)
arch = "arm64" if platform.machine().lower() in ("arm64", "aarch64") else "x64"

subprocess.run([sys.executable, "-m", "PyInstaller", "--noconfirm", "--clean", "--distpath", str(dist), "--workpath", str(work / "build"),
                str(root / "installer" / "ic7300.spec")], check=True, cwd=root)


def windows() -> Path:
    folders = [Path(os.environ.get("LOCALAPPDATA", "")) / "Programs", Path(os.environ.get("ProgramFiles(x86)", "")), Path(os.environ.get("ProgramFiles", ""))]
    iscc = next((p for p in (f / "Inno Setup 6" / "ISCC.exe" for f in folders) if p.exists()), None)
    if not iscc:
        sys.exit("Inno Setup 6 não encontrado (winget install JRSoftware.InnoSetup).")
    subprocess.run([str(iscc), f"/DSourceDir={dist / 'IC7300Station'}", f"/DAppVersion={__version__}", f"/DOutDir={out}",
                    str(root / "installer" / "ic7300.iss")], check=True, cwd=root / "installer")
    return out / f"IC7300Station-Setup-{__version__}.exe"


def macos() -> Path:
    folder = work / "dmg"
    shutil.rmtree(folder, ignore_errors=True)
    folder.mkdir(parents=True)
    subprocess.run(["ditto", str(dist / "IC-7300 Station.app"), str(folder / "IC-7300 Station.app")], check=True)
    (folder / "Applications").symlink_to("/Applications")
    dmg = out / f"IC7300Station-{__version__}-macos-{arch}.dmg"
    subprocess.run(["hdiutil", "create", "-volname", "IC-7300 Station", "-srcfolder", str(folder), "-ov", "-format", "UDZO", str(dmg)], check=True)
    return dmg


def linux() -> Path:
    base = f"IC7300Station-{__version__}-linux-{arch}"
    tool = os.environ.get("APPIMAGETOOL") or shutil.which("appimagetool")
    if not tool:
        return Path(shutil.make_archive(str(out / base), "gztar", dist, "IC7300Station"))
    appdir = work / "AppDir"
    shutil.rmtree(appdir, ignore_errors=True)
    shutil.copytree(dist / "IC7300Station", appdir / "app", symlinks=True)
    shutil.copy(root / "installer" / "ic7300.png", appdir / "ic7300station.png")
    (appdir / "ic7300station.desktop").write_text("[Desktop Entry]\nType=Application\nName=IC-7300 Station\nExec=IC7300Station\nIcon=ic7300station\n"
                                                  "Categories=AudioVideo;HamRadio;\nComment=Controle de rádio, modos digitais e log\n", encoding="utf-8")
    run = appdir / "AppRun"
    run.write_text('#!/bin/sh\nexec "$(dirname "$(readlink -f "$0")")/app/IC7300Station" "$@"\n', encoding="utf-8")
    run.chmod(0o755)
    target = out / f"{base}.AppImage"
    subprocess.run([tool, str(appdir), str(target)], check=True, env={**os.environ, "ARCH": "aarch64" if arch == "arm64" else "x86_64", "APPIMAGE_EXTRACT_AND_RUN": "1"})
    return target


pkg = {"win32": windows, "darwin": macos}.get(sys.platform, linux)()
print("Pacote:", pkg, pkg.stat().st_size, "bytes")
