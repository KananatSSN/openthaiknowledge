"""ข้อ 16 — The free cross-section grows with the height because the cone gets thinner, so the level rises more and more slowly, without a kink. The answer is the option number.

``check`` pours water in small steps; tip tells whether the tip is on top."""
PARAMS = {'tip': True}
ANSWER = 4
VARIANTS = [{'tip': False}]


def solve(tip=True):
    return 4 if tip else 3


def check(tip=True):
    level, speeds = 0.0, []
    while level < 0.95:
        r = 1 - level if tip else level
        dh = 0.001 / (1.02 - r * r)
        level += dh
        speeds.append(dh)
    falling = all(a > b for a, b in zip(speeds, speeds[1:]))
    rising = all(a < b for a, b in zip(speeds, speeds[1:]))
    return 4 if falling else 3 if rising else None

