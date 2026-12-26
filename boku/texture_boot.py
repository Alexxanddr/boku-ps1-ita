"""Lettering on the two boot cards and the title screen.

Recompose the disc's lettering in its original sprite rectangles. T_BUMPER's
two captions use opposite 4-bit colour ramps. T_TITLE is 8-bit, including the
outline. Nothing in the sprite records, animation code or palettes changes.
"""

from collections.abc import Sequence

from boku.reinsert import ByteEdit
from boku.texture_paint import Box, Canvas
from boku.texture_text import TITLE_ATLAS, Entry, TextureTextError, keyed, lines_of
from boku.textures import Inventory

BUMPER = "_DATA_T_BUMPER.BIN__00000c"
PROMPT = (0, 80, 160, 11)
PRESENTS = (0, 31, 440, 23)
PRODUCTION = ((368, 56, 144, 18), (368, 86, 144, 23), (368, 115, 144, 18))

Strip = list[bytes]


def _cut(canvas: Canvas, x: int, y: int, w: int, h: int) -> Strip:
    """Always use the stock image, even after moving a line to another row."""
    return [canvas.stock[i : i + w] for i in (r * canvas.width + x for r in range(y, y + h))]


def _draw(
    canvas: Canvas,
    box: Box,
    entry: Entry,
    text: str,
    pieces: dict[str, Strip],
    *,
    background: int = 0,
    gap: int = 0,
) -> None:
    """Centre a line of original letter groups. Keep joined outlines and kerning together."""
    x, y, width, height = box
    strips = []
    remaining = text
    while remaining:
        for key, strip in pieces.items():
            if remaining.startswith(key):
                strips.append(strip)
                remaining = remaining[len(key) :]
                break
        else:
            raise TextureTextError(f"{entry.where}: {entry.id} has no lettering for {remaining!r}")
    size = sum(len(strip[0]) for strip in strips) + gap * (len(strips) - 1)
    if not strips or size > width or any(len(strip) > height for strip in strips):
        raise TextureTextError(f"{entry.where}: {text!r} does not fit {width}x{height}")
    canvas.fill(box, background)
    x += (width - size) // 2
    for strip in strips:
        for dy, row in enumerate(strip):
            start = (y + dy) * canvas.width + x
            canvas.pixels[start : start + len(row)] = row
        x += len(strip[0]) + gap


def _cards(plate: Canvas, presents: Entry, production: Entry) -> None:
    # The p and a are from Computer Entertainment. Allow for the p's descender.
    sony = {
        "p": _cut(plate, 132, 0, 16, 23),
        "resent": _cut(plate, 181, 36, 84, 18),
        "a": _cut(plate, 287, 0, 14, 19),
    }
    _draw(plate, PRESENTS, presents, presents.text, sony, background=15, gap=1)

    # Build U from the bowl of o, rotate d for p and reverse the colour ramp for e.
    bowl = _cut(plate, 399, 126, 15, 7)
    stem = bowl[0][:7] + bytes(2) + bowl[0][7:]
    capital_u = [bytes(i // 4 for i in stem)] + [stem] * 10
    capital_u += [row[:7] + row[7:8] * 2 + row[7:] for row in bowl]
    lower_p = [bytes(15)] * 5 + [r[::-1] for r in reversed(_cut(plate, 415, 115, 15, 18))]
    lower_e = [bytes(15 - v for v in r) for r in _cut(plate, 191, 36, 16, 18)]
    # The only new lowercase letter, at the same x-height and stroke weight.
    lower_z = [bytes(13)] * 5 + [
        bytes(int(v, 16) for v in row)
        for row in (
            "1444444444441",
            "4fffffffffff4",
            "4ffffffffffc1",
            "0000005fffc10",
            "000005fffc100",
            "00005fffc1000",
            "0005fffc10000",
            "005fffc100000",
            "05fffc1000000",
            "5fffc10000000",
            "ffffffffffff4",
            "ffffffffffff4",
            "4444444444441",
        )
    ]
    studio = {
        "U": capital_u,
        "n": _cut(plate, 496, 115, 14, 18),
        "a": _cut(plate, 464, 86, 14, 18),
        "p": lower_p,
        "rodu": _cut(plate, 388, 115, 58, 18),
        "z": lower_z,
        "ion": _cut(plate, 473, 115, 37, 18),
        "e": lower_e,
        "Contrail": _cut(plate, 390, 86, 100, 18),
    }
    lines = lines_of(production)
    if len(lines) != len(PRODUCTION):
        raise TextureTextError(f"{production.where}: {production.id} needs three lines")
    for box, line in zip(PRODUCTION, lines, strict=True):
        _draw(plate, box, production, line, studio, gap=1)


def _prompt(title: Canvas, entry: Entry) -> None:
    # The original PRE and START include their outlines. Add M in the same
    # palette and extend the outlined stem of T for I.
    capital_m = [
        bytes(int(v, 16) for v in row)
        for row in (
            "eeee00000eeee",
            "e34ae000ea43e",
            "e137e000e731e",
            "e1e37e0e73e1e",
            "e1ea17e71ae1e",
            "e1eea141aee1e",
            "e1e0e717e0e1e",
            "e3e00e7e00e3e",
            "e3e00eee00e3e",
            "e3e0000000e3e",
            "eee0000000eee",
        )
    ]
    stem = _cut(title, 64, 83, 3, 8)
    pieces = {
        "PRE": _cut(title, 0, 80, 28, 11),
        "M": capital_m,
        "I": [stem[-1], stem[0], stem[0], *stem],
        " ": [bytes(5)] * 11,
        "START": _cut(title, 51, 80, 47, 11),
    }
    _draw(title, PROMPT, entry, entry.text, pieces)


def labels(inv: Inventory, entries: Sequence[Entry]) -> list[ByteEdit]:
    by_id = keyed("tex@BOOT", entries, ("presents", "production", "start"))
    plate = Canvas(inv.get(BUMPER), drawn_4bpp=True)
    title = Canvas(inv.get(TITLE_ATLAS))
    if (plate.width, plate.height, title.width, title.height) != (940, 187, 248, 198):
        raise TextureTextError("Unexpected boot or title atlas dimensions")
    _cards(plate, by_id["presents"], by_id["production"])
    _prompt(title, by_id["start"])
    return plate.patches() + title.patches()
