import binascii
import os
import zlib

from . import Patch


class BinaryChange(object):
    """
    One byte replacement at a fixed file offset.
    """

    def __init__(self, name, filename, offset, expected, replacement, description=''):
        self.name = name
        self.filename = filename
        self.offset = offset
        self.expected = expected
        self.replacement = replacement
        self.description = description


class BinaryPatch(Patch):
    """
    Base class for binary patches.

    A binary patch replaces known bytes at known offsets in a client file.
    The original bytes are verified before the file is written. A mismatch
    aborts the patch and leaves the file unchanged. After the files are
    written, their CRC32 lines in checksum.txt are updated.
    """

    def __init__(self):
        super(BinaryPatch, self).__init__()
        self.replacements = []
        self.changes = []

    def register(self, name, filename, offset, expected, replacement, description=''):
        """
        Register a byte replacement.
        :param str name: Name of the change
        :param str filename: File name, relative to the IMVUClient folder
        :param int offset: File offset
        :param bytes expected: Original bytes at the offset
        :param bytes replacement: New bytes, same length as expected
        :param str description: Optional note
        """
        if len(expected) != len(replacement):
            raise ValueError('Binary change {} must keep the byte length'.format(name))
        self.changes.append(BinaryChange(name, filename, offset, expected, replacement, description))

    def setup(self, context):
        pass

    def apply(self, context):
        self.patch(context)

    def patch(self, context):
        for change in self.changes:
            self._apply_change(context, change)

    def cleanup(self, context):
        if context.dry_run:
            return
        updated = set()
        for change in self.changes:
            if change.filename in updated:
                continue
            updated.add(change.filename)
            update_checksum(context.cwd, change.filename)

    def _apply_change(self, context, change):
        path = os.path.join(context.cwd, 'IMVUClient', change.filename)
        if not os.path.isfile(path):
            raise IOError('File not found: {}'.format(path))

        with open(path, 'rb') as f:
            data = f.read()

        length = len(change.expected)
        current = data[change.offset:change.offset + length]

        if current == change.replacement:
            print('ALREADY PATCHED: {} ({})'.format(change.filename, change.name))
            return

        if current != change.expected:
            raise ValueError(
                'Unexpected bytes in {} at {} for {}: expected {}, found {}. Aborting.'.format(
                    change.filename, hex(change.offset), change.name,
                    binascii.hexlify(change.expected).decode('ascii'),
                    binascii.hexlify(current).decode('ascii')
                )
            )

        print('PATCHING: {} ({}) at {}: {} -> {}'.format(
            change.filename, change.name, hex(change.offset),
            binascii.hexlify(change.expected).decode('ascii'),
            binascii.hexlify(change.replacement).decode('ascii')
        ))

        if context.dry_run:
            return

        data = data[:change.offset] + change.replacement + data[change.offset + length:]
        with open(path, 'wb') as f:
            f.write(data)

        print('PATCHED: {} ({})'.format(change.filename, change.name))


def update_checksum(cwd, filename):
    """
    Update the CRC32 value of one file in IMVUClient/checksum.txt.
    :param str cwd: Directory that holds the IMVUClient folder
    :param str filename: File name, relative to the IMVUClient folder
    """
    checksum_path = os.path.join(cwd, 'IMVUClient', 'checksum.txt')
    client_dir = os.path.join(cwd, 'IMVUClient')
    wanted = filename.replace('/', '\\')
    if not os.path.isfile(checksum_path):
        print('NOT UPDATED: checksum.txt not found')
        return

    with open(checksum_path, 'rb') as f:
        lines = f.readlines()

    output = []
    updated = False
    for line in lines:
        body = line.rstrip(b'\r\n')
        ending = line[len(body):]
        parts = body.split(b' ', 1)
        if len(parts) == 2 and parts[1].decode('ascii', 'replace') == wanted:
            file_path = os.path.join(client_dir, filename.replace('\\', os.sep).replace('/', os.sep))
            with open(file_path, 'rb') as f:
                crc = zlib.crc32(f.read()) & 0xffffffff
            body = '{} {}'.format(crc, wanted).encode('ascii')
            updated = True
            print('CHECKSUM: {} -> {}'.format(wanted, crc))
        output.append(body + ending)

    if not updated:
        print('NOT UPDATED: {} not found in checksum.txt'.format(filename))
        return

    with open(checksum_path, 'wb') as f:
        f.writelines(output)
