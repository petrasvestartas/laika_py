from __future__ import annotations
import math
import sys


def _exact(ax: float, ay: float, bx: float, by: float, cx: float, cy: float) -> float:
    """Determinant of a, b, c in integers over a common power-of-two denominator, rounded once."""

    ratios = []

    for value in (ax, ay, bx, by, cx, cy):
        if not math.isfinite(value):
            raise ValueError("Exact orientation requires finite coordinates")

        ratios.append(value.as_integer_ratio())

    scale = max(ratio[1] for ratio in ratios)
    ix, iy, jx, jy, kx, ky = [ratio[0] * (scale // ratio[1]) for ratio in ratios]
    determinant = (jx - ix) * (ky - iy) - (jy - iy) * (kx - ix)

    if determinant == 0:
        return 0.0

    sign = 1.0

    if determinant < 0:
        sign = -1.0

    try:
        result = determinant / (scale * scale)
    except OverflowError:
        return sign * math.inf

    if result == 0.0:
        return sign * 5e-324

    return result


def orient2d(ax: float, ay: float, bx: float, by: float, cx: float, cy: float) -> float:
    """Twice the signed area of a, b, c with an exact sign: a float filter, else the exact determinant."""

    left = (bx - ax) * (cy - ay)
    right = (by - ay) * (cx - ax)
    determinant = left - right
    total = abs(left) + abs(right)
    epsilon = sys.float_info.epsilon

    if (
        math.isfinite(determinant)
        and math.isfinite(total)
        and total >= sys.float_info.min / epsilon
        and abs(determinant) > (8 * epsilon) * total
    ):
        return determinant

    return _exact(ax, ay, bx, by, cx, cy)
