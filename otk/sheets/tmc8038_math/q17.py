"""ข้อ 17 — The angles of the triangle hold the six small angles and 28° + 15° + 21° = 64°, so the small angles are 116° together and the three
angles are 540° − 116° = 424°.

``check`` builds the three triangles over the sides of an equilateral triangle; given holds the three angles."""
from math import atan2, cos, degrees, radians, sin

PARAMS = {'given': (28, 15, 21)}
ANSWER = 424
TOL = 1e-6
VARIANTS = [{'given': (30, 10, 20)}]


def solve(given=(28, 15, 21)):
    return 540 - (180 - sum(given))


def check(given=(28, 15, 21)):
    # split what is left at each corner in any way
    pab, abp, cbr = 12.0, 20.0, 60 - given[1] - 20.0
    qac, acq = 60 - given[0] - 12.0, 17.0
    bcr = 60 - given[2] - 17.0
    total = 0.0
    for at_u, at_v in ((pab, abp), (qac, acq), (cbr, bcr)):
        # third corner over a side of length 1 from the law of sines, then measure its angle
        length = sin(radians(at_v)) / sin(radians(at_u + at_v))
        x, y = length * cos(radians(at_u)), length * sin(radians(at_u))
        total += degrees(atan2(-y, 1 - x) - atan2(-y, -x)) % 360
    return total

