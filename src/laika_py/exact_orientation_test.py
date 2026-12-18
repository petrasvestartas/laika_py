from __future__ import annotations
import math
import sys

from .mini_test import MINI_TEST
from .mini_test import MINI_CHECK
from .mini_test import run_all


@MINI_TEST("ExactOrientation", "Orient2d Across Coordinate Ranges")
def test_exact_orientation_orient2d_across_coordinate_ranges():
    from laika_py.exact_orientation import orient2d

    below = 2.999999999999995
    points = [[82.0, -79.25], [below, 0.5], [3.0, 0.5]]
    expected = (below - 3.0) * 79.75

    MINI_CHECK(expected < 0.0)

    for first in range(len(points)):
        a = points[first]
        b = points[(first + 1) % len(points)]
        c = points[(first + 2) % len(points)]

        MINI_CHECK(orient2d(a[0], a[1], b[0], b[1], c[0], c[1]) == expected)
        MINI_CHECK(orient2d(b[0], b[1], a[0], a[1], c[0], c[1]) == -expected)

        for exponent in [-1000, -450, 0, 450]:
            x = [math.ldexp(a[0] + 1.0, exponent), math.ldexp(a[1] + 2.0, exponent)]
            y = [math.ldexp(b[0] + 1.0, exponent), math.ldexp(b[1] + 2.0, exponent)]
            z = [math.ldexp(c[0] + 1.0, exponent), math.ldexp(c[1] + 2.0, exponent)]

            MINI_CHECK(orient2d(x[0], x[1], y[0], y[1], z[0], z[1]) < 0.0)

    largest = sys.float_info.max
    smallest = 5e-324

    MINI_CHECK(orient2d(-largest, -largest, 0.0, 0.0, largest, largest) == 0.0)
    MINI_CHECK(orient2d(-largest, 0.0, largest, 0.0, 0.0, largest) > 0.0)
    MINI_CHECK(math.isinf(orient2d(-largest, 0.0, largest, 0.0, 0.0, largest)))
    MINI_CHECK(orient2d(0.0, 0.0, smallest, 0.0, 0.0, smallest) == smallest)
    MINI_CHECK(orient2d(0.0, 0.0, 2.0, 0.0, 0.0, 3.0) == 6.0)


@MINI_TEST("ExactOrientation", "Orient2d Near Degenerate")
def test_exact_orientation_orient2d_near_degenerate():
    from laika_py.exact_orientation import orient2d

    step = math.ldexp(1.0, -53)
    exact = 0
    wrong = 0

    for i in range(16):
        for j in range(16):
            px = 0.5 + i * step
            py = 0.5 + j * step
            naive = (12.0 - px) * (24.0 - py) - (12.0 - py) * (24.0 - px)

            if orient2d(px, py, 12.0, 12.0, 24.0, 24.0) == 12.0 * (j - i) * step:
                exact += 1

            if (naive > 0.0) != (j > i) or (naive < 0.0) != (j < i):
                wrong += 1

    flipped = (-0.4 - 0.4) * (-0.3 - 0.6) - (-0.6 - 0.6) * (-0.2 - 0.4)

    MINI_CHECK(exact == 256)
    MINI_CHECK(wrong == 114)
    MINI_CHECK(flipped < 0.0)
    MINI_CHECK(orient2d(-0.4, -0.6, 0.4, 0.6, -0.2, -0.3) == 0.0)
    MINI_CHECK(orient2d(0.4, 0.6, -0.4, -0.6, -0.2, -0.3) == 0.0)


if __name__ == "__main__":
    run_all("python")
