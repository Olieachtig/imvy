# Privacy

This document describes what IMVY does and does not do with data. It separates
IMVY's own behaviour from the behaviour of the original IMVU client.

## Summary

- IMVY is an unofficial modification of the IMVU Classic client.
- IMVY does not add its own telemetry, analytics, or crash reporting.
- IMVY removes several IMVU telemetry and crash-reporting code paths.
- IMVY still uses the original IMVU client and IMVU's services. IMVU's own
  network activity, account handling, and service behaviour are not removed
  except where a patch explicitly changes them.
- IMVY shares some data and log directories with the original IMVU
  installation. See the section below.

## What IMVY changes

IMVY applies patches to the IMVU client. The telemetry-related patches:

- Disable pre-auth connection close recording.
- Disable product edit mode save exception recording.
- Disable "send logs" handling.
- Disable account mode-open recording.
- Clear the room ID sent in one account report.
- Disable bugzilla submission.
- Disable send-logs-on-login.
- Disable SendIMVULogs send and send_internal.
- Clear log records.
- Disable home mode FP edge URL loading.
- Gate fact reporting so creator-mode facts are not recorded unless the user
  is a creator.
- Gate two fact-reporter calls behind `shouldRecordFact`.

IMVY also removes device fingerprinting by deleting `devicefingerprint.pyd`
from the patched client copy and removing `devicefingerprint.exe` via the
checksum patch. The original `devicefingerprint.get()` then fails and the
failure is caught in `getSystemInfo`. As a result, no `bluecava_fingerprint`
value is sent. This was verified in a test run: the log shows
`WindowsError: [Error 2] The system cannot find the file specified` at
`imvu\devicefingerprint.pyo` line 7, caught in `getSystemInfo`.

IMVY removes "Shop Together" upsell ads and IMVU tracking-related client ads
(`showClientAds`, `showRoomLoadingAds` return False).

IMVY does not add any new network endpoints beyond those already used by IMVU
and the emoji feature described below.

## External services contacted

- IMVU: IMVY downloads the official IMVU installer from
  `https://static-akm.imvu.com/imvufiles/installers/InstallIMVU_<version>.exe`
  and checks the latest version at `https://www.imvu.com/download.php` during
  the build/patch process. At runtime, the patched client connects to IMVU's
  normal services as the original client does.
- jsDelivr: emoji images (Twemoji) are loaded from jsDelivr on first use and
  then cached locally. Chat with new emoji needs internet access the first
  time.
- GitHub: the installer and source are hosted on GitHub. IMVY itself does not
  contact GitHub at runtime.

## Local data and folders

- IMVY installs a separate client to `%LOCALAPPDATA%\IMVY`. It does not
  overwrite the official install in `%APPDATA%\IMVUClient`.
- Both the IMVY client and the official IMVU client share the same user data
  and log folder: `%APPDATA%\IMVU`.
- The build process copies `%APPDATA%\IMVUClient` to a local `IMVUClient`
  folder, patches it, and packages it. This happens on the build machine only.
- Emoji images are cached locally after the first download.

## Logs

- IMVU client logs are written to `%APPDATA%\IMVU` as in the original client.
- IMVY's telemetry patches reduce what is recorded and sent, but IMVU's own
  logging is not fully removed.
- The build/patch process prints progress to the console. It does not write
  a separate telemetry log.

## What IMVY does not do

- IMVY does not collect analytics.
- IMVY does not send crash reports (the send-logs paths are patched out).
- IMVY does not fingerprint the device (see above).
- IMVY does not run a background service or persist itself beyond the normal
  IMVU client and the installer shortcuts.

## Shared directories note

IMVY intentionally shares `%APPDATA%\IMVU` with the official IMVU client so
that accounts, settings, and cache work in both. This means data created by
one client is visible to the other. If you want to remove IMVY-specific state,
uninstall IMVY and delete `%LOCALAPPDATA%\IMVY`. Shared IMVU data in
`%APPDATA%\IMVU` is also used by the official client; delete it only if you
also want to remove official IMVU data.

## Limits of this statement

These statements are based on source code inspection and one test run. They are
not a formal security audit. IMVY modifies a third-party client; the original
IMVU client and its services may still collect data according to IMVU's own
policies.
