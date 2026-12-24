import inspect

from .Patcher import Patcher
from .. import Context
from ..patch.BinaryPatch import BinaryPatch
from ..patches import binary as binary_patches


class BinaryPatcher(Patcher):
    """
    Applies binary patches to client files and updates their checksum.txt entries.
    """

    def __init__(self, cwd, patches=None):
        """
        :param str cwd:
        :param list[BinaryPatch] patches: Optional patch list (default: all binary patches)
        """
        if patches is None:
            patches = [
                cls() for name, cls in inspect.getmembers(binary_patches, inspect.isclass)
                if issubclass(cls, BinaryPatch) and cls is not BinaryPatch
            ]
        super(BinaryPatcher, self).__init__(cwd, patches)

    def setup(self):
        pass

    def patch(self, dry_run=False):
        for patch in self.patches:
            print('PROCESSING PATCH: {}'.format(patch.__class__.__name__))
            context = Context(self.cwd, dry_run=dry_run)
            patch.setup(context)
            patch.apply(context)
            patch.cleanup(context)

    def cleanup(self):
        pass
