# Public Beta Testing Guide and Validation Plan

## Supported Windows versions

- Windows 10 and Windows 11 (64-bit recommended).

## Requirements

- An IMVU account.
- Internet access for installation and first emoji image download.
- About 300 MB free disk space.

## Test environments

- Environment A: Clean Windows 11 VM, no IMVU installed.
- Environment B: Windows 11 with official IMVU Classic 554.10 installed.

## A. Installation test plan (Environment A)

1. Fresh installation.
   - Procedure: Run `IMVY-0.5-stable-554.10.exe`, accept defaults.
   - Expected: Installs to `%LOCALAPPDATA%\IMVY`; Start Menu entries created.
   - Actual: Not performed.
   - Status: Pending.

2. First launch.
   - Procedure: Launch IMVY from Start Menu.
   - Expected: Client starts without crash.
   - Actual: Not performed.
   - Status: Pending.

3. Login.
   - Procedure: Log in with a test account.
   - Expected: Login succeeds.
   - Actual: Not performed.
   - Status: Pending.

4. Room entry.
   - Procedure: Enter a room.
   - Expected: Room loads and chat works.
   - Actual: Not performed.
   - Status: Pending.

5. Emoji rendering.
   - Procedure: Open emoji picker, send emoji.
   - Expected: Twemoji images render in chat.
   - Actual: Not performed.
   - Status: Pending.

6. Frame-rate behaviour.
   - Procedure: Observe frame pacing in a room.
   - Expected: Smoother than 33 FPS baseline; no stutter.
   - Actual: Not performed.
   - Status: Pending.

7. Application restart.
   - Procedure: Close and reopen IMVY.
   - Expected: Restart succeeds, settings persist.
   - Actual: Not performed.
   - Status: Pending.

8. Uninstallation.
   - Procedure: Run "IMVY Uninstall".
   - Expected: `%LOCALAPPDATA%\IMVY` removed; official IMVU untouched.
   - Actual: Not performed.
   - Status: Pending.

## B. Existing IMVU compatibility (Environment B)

1. Official IMVU still launches.
   - Actual: Not performed. Status: Pending.
2. IMVY launches.
   - Actual: Not performed. Status: Pending.
3. Authentication works in both.
   - Actual: Not performed. Status: Pending.
4. Shared session data behaves correctly.
   - Actual: Not performed. Status: Pending.
5. No unexpected data deletion or corruption.
   - Actual: Not performed. Status: Pending.

## C. Runtime performance

Record (not yet measured):
- Average FPS.
- Frame-time consistency.
- CPU usage.
- GPU usage.
- Memory usage.

Compare original IMVU and IMVY under equivalent conditions. Status: Pending.

## D. Installer integrity

1. SHA-256 checksum.
   - Expected: `429fca1706ad40b1e2acf22a9f28e14c6071b2df6982eb3f161786461c531613`.
   - Actual: Verified locally.
   - Status: Pass.
2. Installer architecture.
   - Expected: x86-unicode NSIS.
   - Actual: Verified from build log.
   - Status: Pass.
3. Installer signature status.
   - Expected: Unsigned.
   - Actual: Unsigned (no Authenticode).
   - Status: Informational.
4. Build provenance.
   - Expected: Attestation available from CI when released.
   - Actual: Not generated in this local build.
   - Status: Pending.
5. Required dependencies.
   - Expected: No Python needed to run.
   - Actual: Installer is self-contained.
   - Status: Pass.

## E. Release manifest

See `docs/release-manifest.json`.

## Known limitations

- IMVY is unofficial and may violate IMVU's Terms of Service.
- Account bans are possible.
- New emoji need internet access the first time.
- Some Twemoji files on jsDelivr return 404; the picker falls back.
- The chat input box shows an emoji code while typing.
- Builds are not claimed to be reproducible.
- Installer is unsigned; SmartScreen may warn.

## Installation

1. Download `IMVY-0.5-stable-554.10.exe` from the release page.
2. Run the installer. Windows SmartScreen may warn because the installer is
   unsigned; choose "More info" then "Run anyway" only if you trust the source.
3. IMVY installs to `%LOCALAPPDATA%\IMVY`.
4. Your official IMVU in `%APPDATA%\IMVUClient` is not changed.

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
