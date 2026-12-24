# Public Beta Testing Guide

## Supported Windows versions

- Windows 10 and Windows 11 (64-bit recommended).

## Requirements

- An IMVU account.
- Internet access for installation and first emoji image download.
- About 300 MB free disk space.

## Installation

1. Download `IMVY-0.5-stable-554.10.exe` from the release page.
2. Run the installer. Windows SmartScreen may warn because the installer is
   unsigned; choose "More info" then "Run anyway" only if you trust the source.
3. IMVY installs to `%LOCALAPPDATA%\IMVY`.
4. Your official IMVU in `%APPDATA%\IMVUClient` is not changed.

## Known limitations

- IMVY is unofficial and may violate IMVU's Terms of Service.
- Account bans are possible.
- New emoji need internet access the first time.
- Some Twemoji files on jsDelivr return 404; the picker falls back.
- The chat input box shows an emoji code while typing.
- Builds are not claimed to be reproducible.

## Compatibility warnings

- IMVY targets IMVU Classic 554.10 only.
- Do not run IMVY and the official IMVU client at the same time if they
  conflict over shared data in `%APPDATA%\IMVU`.

## Reporting bugs

Open a GitHub issue with:
- IMVY version and Windows version.
- Steps to reproduce.
- Expected and actual behaviour.
- Relevant log excerpts from `%APPDATA%\IMVU`.

Do not include passwords, tokens, cookies, or other sensitive data.

## Uninstalling safely

1. Use "IMVY Uninstall" from the Start Menu.
2. Optionally delete `%LOCALAPPDATA%\IMVY`.
3. Shared data in `%APPDATA%\IMVU` is also used by official IMVU; delete it
   only if you also want to remove official IMVU data.
