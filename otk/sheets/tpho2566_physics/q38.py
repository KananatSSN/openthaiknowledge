"""Experiment 1c: ค่าคงตัวสปริงหนึ่งขดจากความชัน. Source readings or explicitly synthetic variants."""


def solve(mass=0.62414, slope=0.2329, gravity=9.78):
    return mass * gravity / (2 * slope)


def check(mass=0.62414, slope=0.2329, gravity=9.78):
    # Infer k by bisecting the self-weight extension at n=10.
    n = 10.0
    target = slope * 1e-3 * n * n
    lo, hi = 1e-6, 1000.0
    for _ in range(100):
        k = (lo + hi) / 2
        if mass * 1e-3 * gravity * n * n / (2 * k) > target:
            lo = k
        else:
            hi = k
    return (lo + hi) / 2


PARAMS = {"mass": 0.62414, "slope": 0.2329, "gravity": 9.78}
VARIANTS = [
    {"mass": 0.49931200000000003, "slope": 0.2329, "gravity": 9.78},
    {"mass": 0.6865540000000001, "slope": 0.2329, "gravity": 9.78},
    {"mass": 0.811382, "slope": 0.2329, "gravity": 9.78},
]
TOL = 1e-08
ANSWER = 13.104528123658222
