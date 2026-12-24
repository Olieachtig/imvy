import os
import subprocess
import sys

from py_compile import compile as compile_file

from .Patch import Patch

DECOMPILE_HELPER = os.path.join(
    os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
    'scripts', 'decompile_file.py'
)


def _python3_command():
    """Return the command prefix for a Python 3 interpreter."""
    python3 = os.environ.get('T5DE_PYTHON3')
    if python3:
        return [python3]
    if sys.platform == 'win32':
        return ['py', '-3']
    return ['python3']


class PythonPatch(Patch):
    def register(self, name, filename, pattern):
        if filename.startswith("library/"):
            filename = filename[8:]

        super(PythonPatch, self).register(name, "library/{}".format(filename), pattern)

    def setup(self, context):
        for p in self.replacements:
            if not p.path.endswith('.py'):
                continue

            if os.path.isfile(os.path.join(context.cwd, p.path)):
                continue  # Already decompiled

            print('DECOMPILING: {}'.format(p.path))

            if not context.dry_run:
                source = os.path.join(context.cwd, os.path.splitext(p.path)[0] + '.pyo')
                output = os.path.join(context.cwd, p.path)
                command = _python3_command() + [DECOMPILE_HELPER, source, output]
                try:
                    status = subprocess.call(command)
                except OSError as e:
                    raise RuntimeError(
                        'Could not start Python 3 ({}) to decompile {}. '
                        'Install Python 3 with uncompyle6>=3.9 and set T5DE_PYTHON3 '
                        'to its interpreter if needed. Error: {}'.format(
                            ' '.join(command), p.path, e
                        )
                    )
                if status != 0 or not os.path.isfile(output):
                    raise RuntimeError('Could not decompile {} (exit code {})'.format(p.path, status))

    def cleanup(self, context):
        for p in self.replacements:
            if not p.path.endswith('.py'):
                continue

            if not os.path.isfile(os.path.join(context.cwd, p.path)):
                continue  # Already compiled

            print('COMPILING: {}'.format(p.path))

            if not context.dry_run:
                compile_file(
                    os.path.join(context.cwd, p.path),
                    os.path.join(context.cwd, os.path.splitext(p.path)[0] + '.pyo'),
                    os.path.basename(p.path),
                    doraise=True
                )

            print('CLEANING: {}'.format(p.path))

            if not context.dry_run:
                filepath = os.path.join(context.cwd, p.path)
                if os.path.isfile(filepath):
                    os.remove(filepath)
