#!/usr/bin/env python
import os
from distutils.core import setup

# The directory containing this file
HERE = os.path.abspath(os.path.dirname(__file__))

with open(os.path.join(HERE, 'README.md')) as f:
    README = f.read()

exec(open('t5de/version.py').read())

# noinspection PyUnresolvedReferences
version = __version__

print('Running IMVY patcher setup v%s' % version)

setup(
    name='IMVY',
    version=version,
    description='A modified IMVU client that unlocks useful features.',
    long_description=README,
    long_description_content_type='text/markdown',
    url='https://github.com/Syahid-Oz/imvy',
    packages=['t5de'],
    install_requires=[
      'autogui', 'requests', 'typing', 'python-dotenv', 'beautifulsoup4'
    ],
    entry_points={
        'console_scripts': [
            't5de = t5de.__main__:main'
        ]
    }
)
