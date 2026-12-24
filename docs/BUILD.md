# Build

This document describes how to build IMVY from source.

## Requirements

- Windows.
- Python 2.7 (runs the IMVY patcher and compiles patched `.pyo` files)
  with `pip install -r requirements.txt`.
- Python 3.7+ with `pip install -r requirements-py3.txt`
  (`uncompyle6>=3.9.3`).
- NSIS 3.

## Build commands

Run from the repository root:

```bat
python2.7 -m pip install -r requirements.txt
python3 -m pip install -r requirements-py3.txt

set IMVU_VERSION=554.10
set IMVY_VERSION=0.5-stable
set APP_VERSION=0.5-stable-554.10

python2.7 -m t5de --patch
python3 ./scripts/apply_emoji.py --imvu-dir ./IMVUClient

cd scripts
makensis install.nsi
cd ..
```

PowerShell uses `$env:IMVU_VERSION="554.10"` instead of `set`.

If `python3` does not start the Python 3 interpreter that has `uncompyle6`
installed, set the `T5DE_PYTHON3` environment variable to its path.

## What the build does

`python -m t5de --patch` downloads and installs official IMVU
`InstallIMVU_554.10.exe`, copies it to `./IMVUClient`, and applies the IMVY
patchers (interface, Python, checksum, binary). The emoji step then patches
that folder. `makensis` writes `IMVY-0.5-stable-554.10.exe`.

## Output

The installer is written by makensis according to `scripts/install.nsi`. The
build also leaves an `IMVUClient` folder in the working directory. This
folder is ignored by git.

## Verification

- Check the build log for `PATCHING: zero.dll (FRAME_PERIOD)` to confirm the
  frame-rate patch applied.
- The emoji step prints `DONE` on success.
- The installer is unsigned. Windows SmartScreen may warn on run.
- Generate a SHA-256 checksum of the installer for release verification:
  `sha256sum IMVY-0.5-stable-554.10.exe`

## Notes

- Some Twemoji filenames on jsDelivr return 404 (for example a few
  zero-width-joiner sequences). The picker logs these as `URLerror`, then
  uses its fallback. This is not a crash.
- To build without emoji, skip the `apply_emoji.py` step.
- Builds are not claimed to be reproducible. They have not been independently
  tested for reproducibility.
