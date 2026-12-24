# IMVY

[![](https://dcbadge.vercel.app/api/server/5zkJuKZVTK?style=flat)](https://discord.gg/5zkJuKZVTK)

A modified IMVU Classic client that unlocks useful features.

This copy of IMVY is updated to build **IMVY 0.5 stable for IMVU 554.10**. It also
includes the emoji fix from [IMVU-TOOLKIT](https://github.com/JSukar/IMVU-TOOLKIT)
(MIT license). The installer is `IMVY-0.5-stable-554.10.exe`.

## Account ban warning

IMVY modifies the IMVU client. Using a modified client may break the IMVU
Terms of Service. IMVU may detect the change and ban your account. Use IMVY
at your own risk. Do not use it on an account you cannot afford to lose.
IMVY is not affiliated with or endorsed by IMVU.

## What this app does

IMVY is a ready-to-run copy of the IMVU Classic 554.10 chat client. It starts
like normal IMVU: log in, open your rooms, chat with friends, and use the
shop. You do not need to install or patch IMVU yourself. The app does these
things for you:

1. **Unlocks hidden features.** It turns on photo mode in the shop and adds
   two room list filters (Non-Empty and 1 Person).
2. **Protects your privacy.** It removes IMVU tracking, device fingerprinting,
   and crash reports.
3. **Removes ads.** It removes the Shop Together upsell ads.
4. **Adds modern emoji to chat.** It shows emoji as pictures, adds an emoji
   picker beside the Send button, and gives you text shortcuts such as `lol`.
5. **Keeps the official IMVU safe.** It installs to its own folder and does
   not change your official IMVU install. Your account and settings stay in
   the same place.

Limits: new emoji need internet access the first time.

## Features

* Unlocked photo mode (including `*hiressnap` and `*hiresnobg`) in shop
* New room filters: 'Non-Empty' and '1 Person'
* Removed IMVU tracking features
  - Stop IMVU from fingerprinting your device
  - Stop crashes from sending reports to IMVU
* Removed annoying 'Shop Together' upsell ads
* Emoji fix for chat (from IMVU-TOOLKIT):
  - Modern emoji show as Twemoji images in chat history. The old Gecko
    engine cannot draw them, so it shows hex boxes without this fix.
  - Smiley button beside **Send** opens an emoji picker. It has search,
    categories, favorites, info and shortcut settings.
  - More than 300 text shortcuts (for example `lol`, `:)`, `pog`). A
    suggestion appears while you type; **Tab** replaces the word with the
    emoji, or appends it (see the gear button in the picker).
  - Emoji images load from jsDelivr the first time. Chat with new emoji
    needs internet access. After that the images are cached.
  - While you type, the chat input shows a box with the emoji code (for
    example `01F60A`). This is normal: the input box cannot draw emoji.
    After you send the message, chat shows the emoji image.

## Install

Run `dist/IMVY-0.5-stable-554.10.exe` (or the release asset).

* IMVY installs a separate, pre-patched client to `%LOCALAPPDATA%\IMVY`.
  It does not change the official install in `%APPDATA%\IMVUClient`.
* Both installs use the same user data and log folder: `%APPDATA%\IMVU`.
* The installer adds Start Menu shortcuts (`IMVY`) and an uninstaller,
  `IMVY Uninstall.exe`.
* You do not need Python to run IMVY.

## Build

You can build the client and installer yourself.

**Requirements**

* Windows
* Python 2.7 (runs the IMVY patcher and compiles the patched `.pyo` files)
  with `pip install -r requirements.txt`
* Python 3.7+ with `pip install -r requirements-py3.txt`
  (`uncompyle6>=3.9.3`)
* NSIS 3

**Steps**

Run from the repository root:

```bat
python2.7 -m pip install -r requirements.txt
python3 -m pip install -r requirements-py3.txt

set IMVU_VERSION=554.10
set IMVY_VERSION=0.5-stable
set APP_VERSION=0.5-stable-554.10

python2.7 -m t5de --patch
python3 ./scripts/apply_emoji.py --imvu-dir ./IMVUClient

makensis ./scripts/install.nsi
```

The `python -m t5de --patch` step downloads and installs official IMVU
`InstallIMVU_554.10.exe`, copies it to `./IMVUClient`, and applies the IMVY
patchers (interface, Python, checksum, binary). The emoji step then patches
that folder. `makensis` writes `IMVY-0.5-stable-554.10.exe`. The copy in
`dist/` was built this way and installed with `/S` for testing.

PowerShell uses `$env:IMVU_VERSION="554.10"` instead of `set`.

If `py -3` (Windows) or `python3` does not start the Python 3 interpreter that
has `uncompyle6` installed, set the `T5DE_PYTHON3` environment variable to its
path.

**Installing the build**

Run the generated `IMVY-*.exe`.

**Notes**

* Some Twemoji filenames on jsDelivr return 404 (for example a few
  zero-width-joiner sequences). The picker logs these as `URLerror`, then
  uses its fallback. This is not a crash.
* To build without emoji, skip the `apply_emoji.py` step.

## Development

**Patches**

The client is modified using a patch system. Patches are stored in the `patches` directory.

There are currently three types of patches:

* `interface` - Patches the interface, any HTML, CSS, or JS files which affect the UI
* `python` - Patches the actual client Python code, any Python files which affect the client
* `checksum` - Patches the checksums of the client files, used to bypass the client update system
* `binary` - Patches fixed bytes in client binaries

**Patching**

Writing a patch is as simple as creating a new file in the `patches` directory.

Your patch must inherit from either `InterfacePatch`, `PythonPatch`,
`ChecksumPatch`, or `BinaryPatch` depending on the type of patch you are
writing. You may also inherit from `Patch` if you want to create a custom
patch type. Theoretically you could even inherit from multiple patch types,
but make sure to call `super()` in the correct order.

## Credits

* IMVY is based on T5DE by dhkatz and contributors:
  https://github.com/dhkatz/t5de
* Emoji fix by JSukar (IMVU-TOOLKIT, MIT license):
  https://github.com/JSukar/IMVU-TOOLKIT

## Licenses

This project keeps the MPL-2.0 `LICENSE` from T5DE, including existing
copyright notices. The emoji code from IMVU-TOOLKIT is used under its MIT
license (see `scripts/emoji/LICENSE`).
