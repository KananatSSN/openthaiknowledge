"""ข้อ 19 — line EF meets the parallels at 37°, so it runs down-right at 37°; line GH makes 135° with ray IC, so it rises at 45°: the
angle HIF between the downward rays is 180 − 37 − 45 = 98°.

The answer is ∠HIF. The figure is read as the transcript describes it. ``check`` intersects the two lines in coordinates."""

PARAMS = {'top': 37.0, 'bottom': 135.0}
ANSWER = 98.0
VARIANTS = [{'top': 40.0}, {'bottom': 120.0}, {'top': 30.0, 'bottom': 140.0}]
TOL = 1e-9
NOTE = 'The figure is read as the transcript describes it.'


def solve(top=37.0, bottom=135.0):
    return 180 - top - (180 - bottom)


def check(top=37.0, bottom=135.0):
    import math
    d1 = (math.cos(math.radians(-top)), math.sin(math.radians(-top)))
    d2 = (math.cos(math.radians(180 - bottom)), math.sin(math.radians(180 - bottom)))
    # IF goes along d1; IH goes against d2
    u, w = d1, (-d2[0], -d2[1])
    return math.degrees(math.acos(u[0] * w[0] + u[1] * w[1]))
