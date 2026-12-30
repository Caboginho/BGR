# -*- mode: python ; coding: utf-8 -*-
"""
Autor: George Silva Alves
Data: 15/03/2026
Descricao: Build PyInstaller em modo onedir para distribuir o BGR com
dados, manual, assets e caches dos blocos automaticos.
"""

from pathlib import Path

from PyInstaller.building.build_main import Analysis, COLLECT, EXE, PYZ
from PyInstaller.utils.hooks import collect_submodules, collect_dynamic_libs


project_root = Path(SPECPATH)


def collect_folder(folder: Path, prefix: str) -> list[tuple[str, str]]:
    """Coleta arquivos de uma pasta preservando a estrutura relativa no bundle."""
    if not folder.exists():
        return []
    pairs: list[tuple[str, str]] = []
    for file_path in folder.rglob("*"):
        if not file_path.is_file():
            continue
        relative_parent = file_path.relative_to(folder).parent.as_posix()
        dest_dir = prefix if relative_parent == "." else f"{prefix}/{relative_parent}"
        pairs.append((str(file_path), dest_dir))
    return pairs


datas = []
datas += collect_folder(project_root / "data", "data")
datas += collect_folder(project_root / "docs", "docs")
datas += collect_folder(project_root / "statblocks" / "assets", "statblocks/assets")
datas += collect_folder(
    project_root / "statblocks" / "blocks" / "auto_generator" / "cache",
    "statblocks/blocks/auto_generator/cache",
)
datas += collect_folder(
    project_root / "statblocks" / "blocks" / "auto_generator" / "generated",
    "statblocks/blocks/auto_generator/generated",
)

hiddenimports = sorted(
    set(
        collect_submodules("statblocks")
        + collect_submodules("NodeGraphQt")
        + collect_submodules("PySide6")
        + collect_submodules("Qt")
    )
)

binaries = []
binaries += collect_dynamic_libs("PySide6")
binaries += collect_dynamic_libs("shiboken6")


a = Analysis(
    ["main.py"],
    pathex=[str(project_root)],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name="BGR",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)

coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name="BGR",
)
