# -*- mode: python ; coding: utf-8 -*-
"""PyInstaller spec for de3 cut (Windows, onedir).

Build from the project root:
    .build-venv\\Scripts\\python.exe -m PyInstaller packaging\\de3_cut.spec --noconfirm --clean
"""
from pathlib import Path

from PyInstaller.utils.hooks import collect_all, collect_submodules

ROOT = Path(SPECPATH).resolve().parent
SITE = ROOT / "site-packages"

datas = [
    (str(ROOT / "web"), "web"),
    (str(ROOT / "assets"), "assets"),
    (str(ROOT / "models" / "whisper-small"), "models/whisper-small"),
    (str(ROOT / "packaging" / "vendor.tar.gz"), "bundle"),
    (str(ROOT / "README-de3-cut.txt"), "."),
    (str(ROOT / "LICENSE"), "."),
]
binaries = []
hiddenimports = [
    "clr_loader",
    "pythonnet",
    "proxy_tools",
    "webview.platforms.edgechromium",
    "webview.platforms.winforms",
    "uvicorn.logging",
    "uvicorn.loops",
    "uvicorn.loops.auto",
    "uvicorn.protocols",
    "uvicorn.protocols.http",
    "uvicorn.protocols.http.auto",
    "uvicorn.protocols.websockets",
    "uvicorn.protocols.websockets.auto",
    "uvicorn.lifespan",
    "uvicorn.lifespan.on",
    "multipart",
    "python_multipart",
    "websockets",
    "httptools",
    "anyio",
    "sniffio",
    "pydantic",
    "pydantic_core",
    "fastapi",
    "starlette",
    "faster_whisper",
    "ctranslate2",
    "av",
    "onnxruntime",
    "yt_dlp",
    "imageio_ffmpeg",
    "tokenizers",
    "huggingface_hub",
    "tqdm",
    "requests",
    "certifi",
    "urllib3",
    "PIL",
    "PIL.Image",
    "numpy",
]

hiddenimports += collect_submodules("de3cut")
hiddenimports += collect_submodules("uvicorn")

for package in (
    "faster_whisper",
    "ctranslate2",
    "tokenizers",
    "huggingface_hub",
    "yt_dlp",
    "imageio_ffmpeg",
    "onnxruntime",
    "av",
    "webview",
    "pythonnet",
    "clr_loader",
    "proxy_tools",
    "multipart",
    "python_multipart",
    "httptools",
):
    pkg_datas, pkg_binaries, pkg_hidden = collect_all(package)
    datas += pkg_datas
    binaries += pkg_binaries
    hiddenimports += pkg_hidden

a = Analysis(
    [str(ROOT / "desktop" / "main.py")],
    pathex=[str(SITE), str(ROOT)],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[
        "tkinter",
        "matplotlib",
        "pandas",
        "scipy",
        "notebook",
        "IPython",
        "pytest",
        "torch",
        "tensorflow",
        "customtkinter",
    ],
    noarchive=False,
    optimize=0,
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name="de3 cut",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=False,
    disable_windowed_traceback=False,
    icon=str(ROOT / "assets" / "de3cut.ico"),
    version=str(ROOT / "packaging" / "version_info.txt"),
)

coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=False,
    upx_exclude=[],
    name="de3 cut",
)
