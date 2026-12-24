# Changelog

All notable changes to this project are documented in this file.

## [0.5-stable] - 2026-12-24

### Changed
- Rebranded T5DE to IMVY 0.5 stable.
- Installer renamed to `IMVY-0.5-stable-554.10.exe`.
- Install folder changed to `%LOCALAPPDATA%\IMVY`.
- Removed AP visibility and `*use` unlocks from AccountPatch.
- TelemetryPatch uses `isCreator()` instead of `chkCreator()`.
- TELEMETRY_13 writes an actual newline in `return True`.
- Removed `scripts/devicefingerprint.pyd` and its loader patch.
- Removed `.github/workflows/t5de.yml`.
- Removed stale workflow badge and note from README.
- Frame-rate patch keeps frame period 33 -> 16 only; frame clock and HUD
  indicator stay at 33.0.

### Added
- Multi-size `scripts/imvy.ico`.
- Emoji images and centered README screenshots.
- Privacy, security, build, and dependency documentation.

### Fixed
- Purged leaked GitHub PAT from git history.

## [1.3.0] and earlier

Earlier releases were published as T5DE. See the T5DE project history for
details. IMVY continues from T5DE 1.3.0.
