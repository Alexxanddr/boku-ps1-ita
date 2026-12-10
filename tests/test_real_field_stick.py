"""Run the assembled field input hook with PS1 controller packets."""

import math

import pytest

from tests.test_real_walkers import built as built
from tests.test_real_walkers import machine
from tests.test_vwf_prototype import NEEDS_ARMIPS, NEEDS_IMPORT

pytestmark = [NEEDS_IMPORT, NEEDS_ARMIPS]

PLAYER = 0x80026C58
FACING = PLAYER + 0x12
CAMERA = 0x80026B80
MAP_NAME = 0x80026C00


def stick_machine(built, right_x=4096, right_z=0):
    images, _, _, _, _ = built
    cpu = machine(images)
    cpu.halfwords(CAMERA, [right_x, 0, right_z])
    cpu.write(FACING, 2, 0x1234)
    for continuation in (0x8001F270, 0x8001F298):
        cpu.load(continuation, bytes.fromhex("0800e00300000000"))  # jr ra; nop
    return cpu


def steer(cpu, x, y, buttons=0, status=0, pad=0x73, pressed=0):
    cpu.load(0x80072760, bytes([status, pad, 0, 0]))
    cpu.load(0x800726C2, bytes([x, y]))
    cpu.call(0x8001F264, registers={17: PLAYER, 18: buttons, 20: pressed})
    return cpu.read(FACING, 2) & 0xFFF


@pytest.mark.parametrize(
    ("status", "pad", "x", "y", "buttons", "angle"),
    [
        (0, 0x73, 0, 0, 0, 0x600),
        (0, 0x73, 128, 0, 0, 0x800),
        (0, 0x73, 255, 0, 0, 0xA00),
        (0, 0x73, 0, 128, 0, 0x400),
        (0, 0x79, 255, 128, 0, 0xC00),
        (0, 0x73, 0, 255, 0, 0x200),
        (0, 0x73, 128, 255, 0, 0x000),
        (0, 0x53, 255, 255, 0, 0xE00),
        (0, 0x73, 104, 151, 0, None),
        (0, 0x41, 0, 0, 0, None),
        (0xFF, 0x73, 0, 0, 0, None),
        (0, 0x73, 128, 128, 0x8000, None),
        (0, 0x73, 128, 128, 0x40, None),
    ],
)
def test_stick_feeds_only_field_movement(built, status, pad, x, y, buttons, angle):
    cpu = stick_machine(built)
    facing = steer(cpu, x, y, buttons, status, pad)
    assert cpu.regs[18] == (buttons if angle is None else 0x1000)
    assert abs(facing - (0x234 if angle is None else angle)) <= 4
    assert cpu.read(0x80072762, 2) == 0


def test_up_and_right_follow_a_rotated_camera(built):
    cpu = stick_machine(built, right_x=0, right_z=4096)
    assert steer(cpu, 128, 24) == 0x400
    assert steer(cpu, 232, 128) == 0x800


@pytest.mark.parametrize("digital_direction", [0x1000, 0x2000, 0x4000, 0x8000])
def test_stick_wins_when_the_controller_also_sends_dpad(built, digital_direction):
    cpu = stick_machine(built)
    assert steer(cpu, 128, 255, buttons=digital_direction, pressed=digital_direction | 0x20) == 0
    assert cpu.regs[18] == 0x1000
    assert cpu.regs[20] == 0x20


def test_a_small_stick_change_does_not_snap_the_heading(built):
    cpu = stick_machine(built)
    first = steer(cpu, 216, 159)
    second = steer(cpu, 216, 161)
    assert abs(second - first) < 24
    assert abs(first - round(math.atan2(-88, 31) * 4096 / math.tau) % 4096) < 4


def test_stick_can_turn_while_cross_stays_held(built):
    cpu = stick_machine(built)
    assert steer(cpu, 240, 128, buttons=0x40) == 0xC00
    assert cpu.regs[18] & 0x40
    assert steer(cpu, 128, 16, buttons=0x40) == 0x800
    assert cpu.regs[18] & 0x40


def test_holding_the_stick_does_not_reverse_at_a_camera_cut(built):
    cpu = stick_machine(built)
    assert steer(cpu, 128, 16) == 0x800
    cpu.write(CAMERA, 2, -4096)
    assert steer(cpu, 128, 16) == 0x800

    steer(cpu, 128, 128)
    assert steer(cpu, 128, 16) == 0


def test_stick_keeps_the_games_exit_heading_across_a_map(built):
    cpu = stick_machine(built)
    cpu.load(MAP_NAME, b"G12\0")
    assert steer(cpu, 128, 255) == 0

    cpu.load(MAP_NAME, b"G18\0")
    cpu.write(FACING, 2, 2000)
    assert steer(cpu, 128, 255) == 2000
    assert steer(cpu, 255, 128) == (2000 - 0x400) & 0xFFF

    steer(cpu, 128, 128)
    assert steer(cpu, 128, 255) == 0


def test_dead_zone_is_radial_with_a_lower_threshold_after_engagement(built):
    cpu = stick_machine(built)
    steer(cpu, 152, 152)
    assert cpu.regs[18] == 0

    steer(cpu, 240, 128)
    steer(cpu, 152, 152)
    assert cpu.regs[18] == 0x1000

    steer(cpu, 149, 149)
    assert cpu.regs[18] == 0
