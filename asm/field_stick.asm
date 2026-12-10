; The free-movement branch has already handled action states. s1 is the player
; and s2 is this routine's private copy of the held buttons.
.org 0x8001F264
.area 8
.if ORIGINAL
    andi    v0, s2, 0x1040
    bnez    v0, 0x8001F298
.else
    j       field_stick
    nop
.endif
.endarea

; dbg_putc cannot draw after the renderer reclaims its font and initializer.
; Leave its entry callable (research/text-renderer.md § 6 and Q6).
.org 0x800224C0
.area 8
.if ORIGINAL
    addiu   v0, zero, 0x20
    bne     a0, v0, 0x800224E8
.else
    jr      ra
    nop
.endif
.endarea

.if ORIGINAL == 0
.org 0x800224C8
.area 0x800225BC - 0x800224C8
field_stick:
    lui     t0, 0x8007
    lhu     t1, 0x2760(t0)          ; sampled packet status and controller ID
    nop
    andi    t2, t1, 0xFF
    bnez    t2, field_stick_release
    srl     t1, t1, 8
    andi    t2, t1, 0xDF            ; 0x53 (Dual Analog) or 0x73 (DualShock)
    addiu   t3, zero, 0x53
    beq     t2, t3, @@axes
    addiu   t3, zero, 0x79          ; DualShock 2 with pressure bytes
    bne     t1, t3, field_stick_release
    nop
@@axes:
    lhu     t1, 0x26C2(t0)          ; left X and Y in the driver's packet copy
    nop
    andi    t2, t1, 0xFF
    srl     t1, t1, 8

    ; A lower release threshold keeps small axis fluctuations from interrupting a walk.
    addiu   t2, t2, -128           ; signed X, positive right
    addiu   t1, t1, -128           ; signed Y, positive down
    mult    t2, t2
    lui     t0, 0x8002
    lh      t4, lo(field_stick_basis)(t0)
    addiu   t6, zero, 40 * 40
    mflo    t3
    bltz    t4, @@radius_y
    nop
    addiu   t6, zero, 32 * 32
@@radius_y:
    mult    t1, t1
    mflo    t5
    addu    t3, t3, t5
    sltu    t3, t3, t6
    bnez    t3, field_stick_release
    nop

    move    t7, ra
    move    a0, t2
    jal     0x80052DAC              ; ratan2, leaf using only at, v0-v1, a0-a3, HI/LO
    subu    a1, zero, t1
    j       field_stick_align
    move    t2, v0

field_stick_new_basis:
    ; The view matrix's first row gives camera-right on the XZ plane. Its
    ; perpendicular points away from the camera, which is up on screen.
    lh      a0, 0x6B84(t0)
    lh      a1, 0x6B80(t0)
    nop
    jal     0x80052DAC
    subu    a1, zero, a1
    j       field_stick_remember
    move    t4, v0

field_stick_turn:
    move    ra, t7
    andi    v0, v0, 0x0FFF
    ; One host input can send both a stick axis and a D-pad direction.
    andi    s2, s2, 0x0FFF
    andi    s4, s4, 0x0FFF
    sh      v0, 0x12(s1)
    ori     s2, s2, 0x1000          ; walk, or run if Cross is held
    j       0x8001F298
    move    v0, zero

field_stick_release:
    lui     t0, 0x8002
    addiu   t1, zero, -1
    sh      t1, lo(field_stick_basis)(t0)
    andi    v0, s2, 0x1040
    bnez    v0, 0x8001F298
    andi    v0, s2, 0xA000
    j       0x8001F270
    nop

.endarea

.org WALKER_ISLAND_END
.area DEBUG_FONT_ISLAND_END - WALKER_ISLAND_END
field_stick_align:
    lw      t5, 0x6C00(t0)         ; current map name
    bltz    t4, field_stick_new_basis
    lw      t6, lo(field_stick_map)(t0)
    nop
    beq     t5, t6, field_stick_remember
    lh      t3, lo(field_stick_bearing)(t0)
    ; A doorway can rotate the player in the destination map. Carry the last
    ; stick bearing into that rotation until the player centres the stick.
    lh      t4, 0x12(s1)
    nop
    subu    t4, t4, t3
field_stick_remember:
    andi    t4, t4, 0x0FFF
    sh      t4, lo(field_stick_basis)(t0)
    sw      t5, lo(field_stick_map)(t0)
    sh      t2, lo(field_stick_bearing)(t0)
    j       field_stick_turn
    addu    v0, t4, t2

field_stick_map:
    .dw     0
field_stick_basis:
    .dh     -1
field_stick_bearing:
    .dh     0
.endarea
.endif
