# Contributing

## Development setup

1. Clone the repository.
2. Install Python 2.7 and Python 3.7+.
3. Install dependencies:
   - `pip install -r requirements.txt` (Python 2.7)
   - `pip install -r requirements-py3.txt` (Python 3)
4. Follow docs/BUILD.md to build and patch.

## Coding conventions

- Keep changes minimal and focused.
- Match the existing patch style in `t5de/patches`.
- Do not remove working features.
- Do not introduce new dependencies without justification.

## Submitting pull requests

- Test your changes before submitting a pull request.
- Describe what the change does and why.
- Keep one logical change per pull request.
- Update documentation when behaviour changes.
- Update CHANGELOG.md for user-visible changes.

## Reporting bugs

Open a GitHub issue with:
- IMVY version.
- IMVU version.
- Steps to reproduce.
- Expected and actual behaviour.
- Relevant sanitized log excerpts (remove personal data).

Never include passwords, session tokens, authentication files, cookies, or
private chat logs in an issue or pull request.

## Testing

- Run `python -m py_compile` on changed Python files.
- Validate YAML workflows.
- Build the client and installer when the change touches patching or build.
- Do not claim a fix works without testing it.
