"""ข้อ 4 — The petrol station lies between 35 and 40, so 40; the restaurant gives 70. The answer is the option number.

``check`` looks for the nearest ten; p is the place of the station."""
PARAMS = {'p': 37.5}
ANSWER = 2
VARIANTS = [{'p': 32.5}]


def solve(p=37.5):
    return 1 if 25 <= p < 35 else 2 if 35 <= p < 45 else None


def check(p=37.5):
    def near(v):
        return min(range(0, 101, 10), key=lambda k: abs(k - v))
    ok = (near(p) == 30, near(p) == 40, near(72.5) == 60, near(72.5) == 80)
    return next((k for k, w in enumerate(ok, 1) if w), None)

