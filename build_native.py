"""Compila a biblioteca do FT8 (ft8_lib + wrapper) para este sistema com `python -m ziglang cc`. Só o desenvolvedor precisa disto.

Windows: ft8.dll; macOS: libft8.dylib; Linux: libft8.so (glibc 2.31 ou mais nova).
"""
import platform
import subprocess
import sys
from pathlib import Path

root = Path(__file__).parent / "native"
srcs = [str(p) for d in ("ft8_lib/ft8", "ft8_lib/common", "ft8_lib/fft") for p in sorted((root / d).glob("*.c"))]
srcs.append(str(root / "ft8wrap.c"))
arch = "aarch64" if platform.machine().lower() in ("arm64", "aarch64") else "x86_64"
name, args = {"win32": ("ft8.dll", ["-target", "x86_64-windows-gnu", "-include", str(root / "compat.h")]),
              "darwin": ("libft8.dylib", ["-target", f"{arch}-macos.12.0", "-Wl,-install_name,@rpath/libft8.dylib"]),
              }.get(sys.platform, ("libft8.so", ["-target", f"{arch}-linux-gnu.2.31", "-D_GNU_SOURCE", "-fPIC", "-lm"]))
out = Path(__file__).parent / "ic7300" / "native" / name
out.parent.mkdir(parents=True, exist_ok=True)
cmd = [sys.executable, "-m", "ziglang", "cc", "-shared", "-O2", *args, "-I", str(root), "-I", str(root / "ft8_lib"), "-o", str(out), *srcs]
subprocess.run(cmd, check=True)
print("gerado:", out, out.stat().st_size, "bytes")
