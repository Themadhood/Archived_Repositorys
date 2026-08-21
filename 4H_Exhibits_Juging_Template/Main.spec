# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['D:\\Python3_12_0\\Lib\\THEMADHOOD\\Library\\AplicationsRepos\\_4H_Exibits_Juging_Template/Main.py'],
    pathex=[],
    binaries=[],
    datas=[('D:\\Python3_12_0\\Lib\\THEMADHOOD\\Library\\AplicationsRepos\\_4H_Exibits_Juging_Template/GUIs/AppIcon.ico', 'GUIs')],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='Main',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=['D:\\Python3_12_0\\Lib\\THEMADHOOD\\Library\\AplicationsRepos\\_4H_Exibits_Juging_Template\\GUIs\\AppIcon.ico'],
)
