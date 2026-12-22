from math import sqrt

from build123d import Align, Box, Cone, Cylinder, Plane, Pos, Rot


def cylinder(radius, height, z=0, centered=False):
    z_align = Align.CENTER if centered else Align.MIN
    return Pos(0, 0, z) * Cylinder(
        radius, height, align=(Align.CENTER, Align.CENTER, z_align)
    )


def cone(bottom_radius, top_radius, height, z=0):
    return Pos(0, 0, z) * Cone(
        bottom_radius,
        top_radius,
        height,
        align=(Align.CENTER, Align.CENTER, Align.MIN),
    )


def nub(radius, nub_height):
    return (
        cone(radius - nub_height, radius, nub_height, z=-nub_height - 0.5)
        + cylinder(radius, 1.02, centered=True)
        + cone(radius, radius - nub_height, 5, z=0.5)
    )


def pin(
    r=3.5,
    l=13,
    d=2.4,
    slot=10,
    nub_height=0.4,
    t=1.8,
    space=0.3,
    flat=1,
):
    body = (
        cylinder(r - space, l - r - 0.98, z=-0.01)
        + cone(r - space, 0, r - space / 2 + 1, z=l - r - 1)
        + Pos(nub_height + space, 0, d) * nub(r - space, nub_height + space)
        + Pos(-nub_height - space, 0, d) * nub(r - space, nub_height + space)
    )
    body = Rot(X=-90) * (
        body & Box(3 * r, r * sqrt(2) - 2 * space, 2 * l + 3 * r)
    )
    result = (
        body
        - Pos(0, d, 0) * Box(2 * (r - t - space), slot, 2 * r)
        - Pos(0, d - slot / 2, 0)
        * cylinder(r - t - space, 2 * r, centered=True)
        - Pos(0, d + slot / 2, 0)
        * cylinder(r - t - space, 2 * r, centered=True)
    )
    return (
        Pos(0, 0, flat * (r / sqrt(2) - space))
        * Rot(X=(1 - flat) * 90)
        * result
    )


def pinhole(r=3.5, l=13, d=2.5, nub_height=0.4, fixed=False, fins=True):
    body = (
        cylinder(r, l - r + 0.1, z=-0.1)
        + cone(r, 0, r, z=l - r - 0.01)
        + Pos(0, 0, d) * nub(r + nub_height, nub_height)
    )
    if fins:
        body = (
            body
            + Pos(0, 0, l - r) * Box(2 * r, 0.01, 2 * r)
            + Pos(0, 0, l - r) * Box(0.01, 2 * r, 2 * r)
        )
    if fixed:
        body = body & Box(3 * r, r * sqrt(2), 2 * l + 3 * r)
    return body


def pinpeg(r=3.5, l=13, d=2.4, nub_height=0.4, t=1.8, space=0.3):
    single = pin(
        r=r,
        l=l,
        d=d,
        nub_height=nub_height,
        t=t,
        space=space,
        flat=1,
    )
    return single + single.mirror(Plane.XZ)


pinhole_round = pinhole(fixed=False)
pinhole_flat = pinhole(fixed=True)
pin_single = pin(flat=0)
pin_single_flat = pin(flat=1)
pin_double = pinpeg()
