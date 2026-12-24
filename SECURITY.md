# Security Policy

## Supported versions

Only the latest release is supported with security fixes. Older releases are
not maintained.

| Version | Supported |
|---|---|
| 0.5-stable | Yes |
| older | No |

## Reporting a vulnerability

Please report security issues privately. Do not open a public issue for a
suspected vulnerability.

Report privately using GitHub Security Advisories:
https://github.com/Syahid-Oz/imvy/security/advisories/new

If private reporting is unavailable, open a minimal public issue that asks
for a private contact channel. Do not include vulnerability details in a
public issue.

## Responsible disclosure

- Give the maintainers reasonable time to investigate and fix the issue.
- Do not exploit the issue beyond what is needed to demonstrate it.
- Do not access or modify other users' data.
- Coordinate public disclosure with the maintainers.

## Investigation process

1. Acknowledge receipt of the report.
2. Reproduce the issue.
3. Assess severity and impact.
4. Develop and test a fix.
5. Release a patched version and announce it.

## Security updates

Security fixes are released as new versions and noted in CHANGELOG.md. Users
should update to the latest release.

## Known security limitations

- IMVY is an unofficial modification of a third-party client. It is not
  signed with a code-signing certificate. Windows SmartScreen may warn
  about the installer and executable.
- IMVY modifies the IMVU client. Using it may violate IMVU's Terms of
  Service.
- The build downloads the official IMVU installer at build time. Verify the
  source and the resulting files before use.
- IMVY shares `%APPDATA%\IMVU` with the official IMVU client.
- No formal third-party security audit has been performed.
- Device fingerprinting is blocked by removing the fingerprinting files, but
  this is a behavioural side effect, not a supported IMVU feature. Future
  IMVU versions may change this.
