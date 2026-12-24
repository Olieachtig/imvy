from ...patch import BinaryPatch


class FrameRatePatch(BinaryPatch):
    """
    Raises the IMVU 554.10 frame rate cap from 30 FPS (33 ms) to 62.5 FPS (16 ms).

    Only the frame period (millisecondsPerFrame, uint 33) in zero.dll changes.
    The frame clock (float 33.0) and the HUD indicator per-frame delta
    (SceneWindow.dll) stay at 33.0 so animation speed and the seat indicator
    keep their original timing.
    """

    def __init__(self):
        super(FrameRatePatch, self).__init__()
        self.register(
            'FRAME_PERIOD',
            'zero.dll',
            0x29c0c,
            b'\x21\x00\x00\x00',
            b'\x10\x00\x00\x00',
            'millisecondsPerFrame 33 -> 16 (VA 0x1002b20c)'
        )
