"""Regression checks for the Italian boot labels. No disc pixels are stored here."""

from dataclasses import replace

import pytest

from boku import REPO_ROOT
from boku import texture_boot as boot
from boku import texture_text as tt
from boku.texture_paint import Canvas, points
from boku.tim import parse_exact


@pytest.fixture
def entries():
    return tt.family_entries("tex@BOOT", REPO_ROOT / "italiano/diario")


def test_only_the_italian_build_requests_the_three_boot_labels(entries):
    assert not tt.family_entries("tex@BOOT")
    assert {name: entry.text for name, entry in entries.items()} == {
        "presents": "presenta",
        "production": "Una // produzione // Contrail",
        "start": "PREMI START",
    }


def test_an_incomplete_set_is_refused_before_reading_the_disc(entries):
    with pytest.raises(tt.TextureTextError, match="tex@BOOT takes exactly"):
        boot.labels(None, [entries["start"]])


@pytest.mark.parametrize(
    ("key", "text", "message"),
    [
        ("start", "PREMI START START START", "does not fit"),
        ("start", "PREMI X", "no lettering"),
        ("production", "Una produzione Contrail", "needs three lines"),
    ],
)
def test_refuse_unrenderable_text(texture_inventory, entries, key, text, message):
    entries[key] = replace(entries[key], text=text)
    with pytest.raises(tt.TextureTextError, match=message):
        boot.labels(texture_inventory, list(entries.values()))


def test_boot_writes_only_the_caption_pixels(archive, texture_inventory, entries, tmp_path):
    """Also build the menu: it shares T_TITLE with the prompt and must not overwrite it."""
    menu = tt.family_entries("tex@T_TITLE", REPO_ROOT / "italiano/diario")
    inputs = [*entries.values(), *menu.values()]
    (tmp_path / "ui.txt").write_text("".join(f"{e.id}\t{e.text}\n" for e in inputs))
    built = tt.build_edits(archive, tmp_path, inv=texture_inventory)
    patched = tt.patched_archive(archive, built.edits)
    assert set(built.families) == {"tex@BOOT", "tex@T_TITLE"}

    def compare(name, boxes, *, packed=False):
        texture = texture_inventory.get(name)
        tim = parse_exact(patched, texture.occurrences[0].file_offset)
        assert tim == texture.tim.with_indices(tim.indices())  # headers and palettes unchanged
        before = Canvas(texture, drawn_4bpp=packed)
        after = Canvas(replace(texture, tim=tim), drawn_4bpp=packed)
        changed = {
            (i % before.width, i // before.width)
            for i, (a, b) in enumerate(zip(before.stock, after.stock, strict=True))
            if a != b
        }
        for box in boxes:
            area = set(points(box))
            assert changed & area, box
            changed -= area
        assert not changed, "unexpected edits outside the lettering"
        return before, after

    src, dst = compare(
        boot.BUMPER,
        [(160, 31, 120, 23), (368, 56, 144, 18), (368, 86, 144, 23), (368, 115, 144, 18)],
        packed=True,
    )
    # Contrail moves intact from the middle row to the last.
    for x, y in points((390, 86, 100, 18)):
        assert dst.at((x, y + 29)) == src.at((x, y))

    src, dst = compare(tt.TITLE_ATLAS, [(0, 0, 128, 64), (0, 80, 160, 11)])
    # The 96-pixel prompt is centred. No remnants of BUTTON at either end.
    for y in range(80, 91):
        assert all(dst.at((x, y)) == 0 for x in (*range(32), *range(128, 160)))
        for x in range(51, 98):
            assert dst.at((x + 30, y)) == src.at((x, y))
