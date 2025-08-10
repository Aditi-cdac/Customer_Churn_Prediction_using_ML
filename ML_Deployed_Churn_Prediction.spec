# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['ML_Deployed_Churn_Prediction.py'],
    pathex=[],
    binaries=[],
    datas=[('customer_churn_model.pkl', '.')],
    hiddenimports=['sklearn.ensemble._forest'],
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
    a.binaries,
    a.datas,
    [],
    name='ML_Deployed_Churn_Prediction',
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
