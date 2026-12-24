# IMVY

[![Download IMVY 0.5 Public Beta](https://img.shields.io/badge/Download-IMVY%200.5%20Public%20Beta-orange?style=for-the-badge)](https://github.com/Syahid-Oz/imvy/releases/tag/v0.5-stable)

IMVY is an independent open-source modification of IMVU Classic focused on
usability, performance, and chat functionality.

IMVY is unofficial. It is not affiliated with or endorsed by IMVU. Modified
clients may violate IMVU's Terms of Service. Account restrictions or
termination are possible. Users should understand the risks before
installation. IMVY does not promise immunity from account bans.

<p align="center">
  <img src="t5de/assets/Banner.png" alt="IMVY banner" />
</p>

## Features

- Unlocked photo mode in the shop (including `*hiressnap` and `*hiresnobg`)
- New room list filters: "Non-Empty" and "1 Person"
- Removed device fingerprinting and crash-report code paths (some IMVU telemetry remains)
- Removed "Shop Together" upsell ads
- Modern emoji in chat (Twemoji pictures, emoji picker, text shortcuts)
- Frame-rate patch for smoother gameplay (actual FPS not yet measured)
- Installs to its own folder and leaves your official IMVU untouched

## Screenshots

<p align="center">
  <img src="t5de/assets/ChatEmoji.gif" alt="Chat with emoji" />
</p>

<p align="center">
  <img src="t5de/assets/EmojiPicker.gif" alt="Emoji picker" />
</p>

<p align="center">
  <img src="t5de/assets/FPS.gif" alt="60 FPS" />
</p>


## System requirements

- Windows 10 or Windows 11 (64-bit recommended).
- An existing or installable IMVU Classic 554.10 client (the build downloads
  it automatically).
- Internet access for the first emoji image download.

## Installation

1. Download `IMVY-0.5-stable-554.10.exe` from
   https://github.com/Syahid-Oz/imvy/releases/tag/v0.5-stable
2. Run it. IMVY installs to `%LOCALAPPDATA%\IMVY`.
3. Your official IMVU in `%APPDATA%\IMVUClient` stays untouched.
4. Both installs share the same data and log folder: `%APPDATA%\IMVU`.
5. Start Menu gets an `IMVY` shortcut and an uninstaller.

You do not need Python to run IMVY.

## Build from source

See docs/BUILD.md. Short version:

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
```

## Privacy overview

IMVY does not add its own telemetry or analytics. It removes several IMVU
telemetry and crash-reporting code paths and blocks device fingerprinting by
removing the fingerprinting files. IMVY still uses IMVU's services, and IMVU's
own behaviour is not fully removed. IMVY shares `%APPDATA%\IMVU` with the
official IMVU client. Full details: docs/PRIVACY.md.

## Security overview

IMVY is unsigned. Windows SmartScreen may warn on run. No formal third-party
security audit has been performed. Vulnerabilities can be reported per
SECURITY.md. Automated checks run via GitHub Actions (security.yml).

## Release verification

Release installers are published on GitHub. Verify by checking the SHA-256
checksum published with the release and, where available, build provenance
attestations. Builds are not claimed to be reproducible until independently
tested.

## Known limitations

- New emoji need internet access the first time.
- Some Twemoji filenames on jsDelivr return 404; the picker falls back.
- The chat input box shows an emoji code (for example `01F60A`) while typing;
  the emoji image appears after sending.
- IMVY is not signed; SmartScreen may warn.
- Only the latest release is supported.

## IMVU compatibility

IMVY targets IMVU Classic 554.10. It downloads and patches the official
installer for that version. Other versions are not supported.

## Disclaimer

IMVY is unofficial and not affiliated with or endorsed by IMVU. Modified
clients may violate IMVU's Terms of Service. Account restrictions or
termination are possible. Use at your own risk.

## Credits

- IMVY is based on T5DE by dhkatz and contributors:
  https://github.com/dhkatz/t5de
- Emoji fix by JSukar (IMVU-TOOLKIT, MIT license):
  https://github.com/JSukar/IMVU-TOOLKIT

## Licence

This project keeps the MPL-2.0 `LICENSE` from T5DE, including existing
copyright notices. The emoji code from IMVU-TOOLKIT is used under its MIT
license (see `scripts/emoji/LICENSE`). Third-party components keep their own
licences. See docs/DEPENDENCIES.md.
