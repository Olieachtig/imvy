# Dependencies and Licences

## Runtime (patcher, Python 2.7)

| Package | Version | Purpose | Licence | Required |
|---|---|---|---|---|
| autogui | 0.1.8 | Automates the IMVU installer UI during build | (see package) | Build time |
| requests | 2.27.1 | Downloads IMVU installer and version page | Apache-2.0 | Build time |
| typing | 3.10.0.0 | Type hints backport for Python 2.7 | PSF | Build time |
| python-dotenv | 0.18.0 | Loads environment variables | BSD-3 | Build time |
| beautifulsoup4 | 4.9.3 | Parses IMVU version page | MIT | Build time |

## Runtime (emoji tool, Python 3)

| Package | Version | Purpose | Licence | Required |
|---|---|---|---|---|
| uncompyle6 | >=3.9.3 | Decompiles IMVU Python files for diff/patch | GPL-3.0 | Build time |

## Third-party code

- IMVU client: proprietary, owned by IMVU. IMVY patches it but does not
  redistribute the unmodified client. The build downloads it from IMVU.
- Twemoji: emoji images loaded at runtime from jsDelivr. MIT licence.
- IMVU-TOOLKIT by JSukar: emoji patch code. MIT licence. See
  `scripts/emoji/LICENSE`.
- T5DE by dhkatz: base project. MPL-2.0.

## Project licence

IMVY keeps the MPL-2.0 `LICENSE` from T5DE, including existing copyright
notices. Third-party components keep their own licences. The emoji code is
MIT. The project is not covered by a single licence.
