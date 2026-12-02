"""Experiment 1c: ความไม่แน่นอนของค่าคงตัวสปริง. Source readings or explicitly synthetic variants."""


def solve(mass=0.62414, slope=0.2329, low=0.2241, high=0.2408, gravity=9.78):
    return max(
        abs(mass * gravity / (2 * low) - mass * gravity / (2 * slope)),
        abs(mass * gravity / (2 * high) - mass * gravity / (2 * slope)),
    )


def check(mass=0.62414, slope=0.2329, low=0.2241, high=0.2408, gravity=9.78):
    values = [mass * gravity / (2 * (low + (high - low) * i / 1000)) for i in range(1001)]
    nominal = mass * gravity / (2 * slope)
    return max(abs(k - nominal) for k in values)


PARAMS = {"mass": 0.62414, "slope": 0.2329, "low": 0.2241, "high": 0.2408, "gravity": 9.78}
VARIANTS = [
    {"mass": 0.49931200000000003, "slope": 0.2329, "low": 0.2241, "high": 0.2408, "gravity": 9.78},
    {"mass": 0.6865540000000001, "slope": 0.2329, "low": 0.2241, "high": 0.2408, "gravity": 9.78},
    {"mass": 0.811382, "slope": 0.2329, "low": 0.2241, "high": 0.2408, "gravity": 9.78},
]
TOL = 1e-08
ANSWER = 0.5145910195814043
