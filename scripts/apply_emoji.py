# -*- coding: utf-8 -*-
"""Apply the IMVU-TOOLKIT emoji fix to a patched IMVU 554 client folder.

Run with Python 3 (the same interpreter used to decompile .pyo files). It
patches two files that IMVY's own patchers do not touch:

* library.zip: im/common.pyo -> im/common.py with UTF-8 chat decode
  (fallback to windows-1252).
* ui/chrome/imvuContent.jar: injects the Twemoji renderer, emoji picker,
  shortcuts and list, and patches the chat HTML/JS/CSS and font CSS.

The emoji code comes from https://github.com/JSukar/IMVU-TOOLKIT (MIT license,
see scripts/emoji/LICENSE). Usage:

    python3 scripts/apply_emoji.py --imvu-dir ./IMVUClient
"""
import argparse
import os
import stat
import sys
import tempfile
import zipfile

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SCRIPT_DIR)

from decompile_file import main as decompile_file  # noqa: E402
from emoji import constants as C  # noqa: E402
from emoji.transforms import (  # noqa: E402
    build_common_source,
    patch_font_css,
    patch_text_file,
    read_asset,
)

JAR_UI_ENTRIES = C.CHAT_JS_FILES + C.CHAT_HTML_FILES + C.CHAT_STYLE_FILES


def _write_zip(source_path, skip_names, write_entries):
    """Rewrite a zip, dropping skip_names and appending write_entries."""
    fd, temp_path = tempfile.mkstemp(
        prefix=os.path.basename(source_path) + '.',
        suffix='.tmp',
        dir=os.path.dirname(os.path.abspath(source_path)),
    )
    os.close(fd)
    try:
        with zipfile.ZipFile(source_path, 'r') as zin:
            items = [
                (info, zin.read(info.filename))
                for info in zin.infolist()
                if info.filename not in skip_names and info.filename not in write_entries
            ]

        with zipfile.ZipFile(temp_path, 'w', compression=zipfile.ZIP_DEFLATED) as zout:
            for info, data in items:
                zout.writestr(info, data)
            for name, data in write_entries.items():
                info = zipfile.ZipInfo(name)
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o644 << 16
                zout.writestr(info, data)

        try:
            os.chmod(source_path, stat.S_IWRITE | stat.S_IREAD)
        except OSError:
            pass
        os.replace(temp_path, source_path)
    except Exception:
        if os.path.exists(temp_path):
            os.remove(temp_path)
        raise


def patch_library(library):
    with zipfile.ZipFile(library, 'r') as zf:
        names = set(zf.namelist())
        if C.ZIP_COMMON_SOURCE in names and C.ZIP_COMMON_BYTECODE not in names:
            with zf.open(C.ZIP_COMMON_SOURCE) as f:
                if C.PATCH_MARKER.encode('utf-8') in f.read():
                    print('ALREADY PATCHED: {} ({})'.format(library, C.ZIP_COMMON_SOURCE))
                    return
        if C.ZIP_COMMON_BYTECODE not in names:
            raise RuntimeError('{}: missing {}'.format(library, C.ZIP_COMMON_BYTECODE))
        bytecode = zf.read(C.ZIP_COMMON_BYTECODE)

    tmp_dir = tempfile.mkdtemp(prefix='t5de-emoji-')
    try:
        pyo_path = os.path.join(tmp_dir, 'common.pyo')
        py_path = os.path.join(tmp_dir, 'common.py')
        with open(pyo_path, 'wb') as f:
            f.write(bytecode)
        decompile_file(pyo_path, py_path)
        with open(py_path, 'r', encoding='utf-8') as f:
            common_text = f.read()
    finally:
        for path in (pyo_path, py_path):
            if os.path.exists(path):
                os.remove(path)
        os.rmdir(tmp_dir)

    patched_source = build_common_source(common_text=common_text)
    _write_zip(
        library,
        skip_names={C.ZIP_COMMON_BYTECODE, C.ZIP_COMMON_SOURCE},
        write_entries={C.ZIP_COMMON_SOURCE: patched_source},
    )
    print('PATCHED: {} ({})'.format(library, C.ZIP_COMMON_SOURCE))


def patch_jar(jar_path):
    overrides = {}
    for jar_entry, source_path in C.JAR_JS_ENTRIES.items():
        overrides[jar_entry] = read_asset(source_path)

    with zipfile.ZipFile(jar_path, 'r') as zf:
        entries = set(zf.namelist())

    for required in JAR_UI_ENTRIES + (C.FONT_ENTRY,):
        if required not in entries:
            raise RuntimeError('{}: missing {}'.format(jar_path, required))

    def transform(name, data):
        if name == C.FONT_ENTRY:
            return patch_font_css(data.decode('utf-8')).encode('utf-8')
        if name in JAR_UI_ENTRIES:
            return patch_text_file(data.decode('utf-8'), name).encode('utf-8')
        return None

    fd, temp_path = tempfile.mkstemp(
        prefix=os.path.basename(jar_path) + '.',
        suffix='.tmp',
        dir=os.path.dirname(os.path.abspath(jar_path)),
    )
    os.close(fd)
    try:
        payloads = []
        with zipfile.ZipFile(jar_path, 'r') as zin:
            for info in zin.infolist():
                data = zin.read(info.filename)
                if info.filename in overrides:
                    data = overrides[info.filename]
                else:
                    changed = transform(info.filename, data)
                    if changed is not None:
                        data = changed
                payloads.append((info, data))

        with zipfile.ZipFile(temp_path, 'w', compression=zipfile.ZIP_DEFLATED) as zout:
            for info, data in payloads:
                zout.writestr(info, data)
            for name, data in overrides.items():
                if name in entries:
                    continue
                info = zipfile.ZipInfo(name)
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o644 << 16
                zout.writestr(info, data)

        try:
            os.chmod(jar_path, stat.S_IWRITE | stat.S_IREAD)
        except OSError:
            pass
        os.replace(temp_path, jar_path)
    except Exception:
        if os.path.exists(temp_path):
            os.remove(temp_path)
        raise

    print('PATCHED: {} (emoji picker, Twemoji renderer, {} UI files)'.format(
        jar_path, len(JAR_UI_ENTRIES) + 1))


def main():
    parser = argparse.ArgumentParser(description='Apply the IMVU-TOOLKIT emoji fix to an IMVU 554 client folder.')
    parser.add_argument('--imvu-dir', default=os.path.join(os.environ.get('LOCALAPPDATA', ''), 'IMVY'),
                        help='IMVY folder (default: %%LOCALAPPDATA%%\\IMVY)')
    parser.add_argument('--library', help='Path to library.zip (overrides --imvu-dir).')
    parser.add_argument('--content-jar', help='Path to imvuContent.jar (overrides --imvu-dir).')
    args = parser.parse_args()

    imvu_dir = os.path.abspath(args.imvu_dir)
    library = os.path.abspath(args.library) if args.library else os.path.join(imvu_dir, 'library.zip')
    jar_path = (os.path.abspath(args.content_jar) if args.content_jar
                else os.path.join(imvu_dir, 'ui', 'chrome', 'imvuContent.jar'))

    for path in (library, jar_path):
        if not os.path.isfile(path):
            print('Missing {}'.format(path), file=sys.stderr)
            return 1

    patch_library(library)
    patch_jar(jar_path)
    print('DONE')
    return 0


if __name__ == '__main__':
    sys.exit(main())
