# -*- coding: utf-8 -*-
"""Decompile one IMVU .pyo file to .py source."""
import re
import sys

from uncompyle6.semantics import n_actions
from uncompyle6 import decompile_file

_original_n_const_list = n_actions.NonterminalActions.n_const_list


def _fixed_n_const_list(self, node):
    try:
        for elem in node[1]:
            token = elem[0] if getattr(elem, 'kind', None) == 'add_value' else elem
            if getattr(token, 'kind', None) != 'ADD_VALUE':
                continue
            if getattr(token, 'optype', None) in ('local', 'name'):
                continue
            pattr = getattr(token, 'pattr', None)
            if pattr is not None and getattr(token, 'attr', None) is not pattr:
                token.attr = pattr
    except Exception:
        pass
    return _original_n_const_list(self, node)


n_actions.NonterminalActions.n_const_list = _fixed_n_const_list


def main(src, dst):
    with open(dst, 'w', encoding='utf-8', newline='\n') as f:
        decompile_file(src, f, showasm=False)

    with open(dst, 'r', encoding='utf-8', newline='\n') as f:
        text = f.read()
    lines = text.rstrip('\n').split('\n')
    if lines and lines[-1] == 'return':
        lines.pop()

    text = '\n'.join(lines)

    # NOTE: uncompyle6 3.9.3 already emits correctly-indented bodies for
    # sessionwindow.py __hiResSnapshot/__hiResSnapshotNoBg. An earlier attempt
    # to dedent 12-space lines to 8 broke compilation, so do not transform.

    # Fix dangling elif after a def line (imqconnection.py __recordPreAuthClose).
    text = re.sub("(    def [A-Za-z_]+\\(self[^)]*\\):\n)        elif ", "\\1        if ", text)

    with open(dst, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text + '\n')


if __name__ == '__main__':
    if len(sys.argv) != 3:
        print('usage: decompile_file.py <source.pyo> <output.py>')
        sys.exit(2)
    main(sys.argv[1], sys.argv[2])