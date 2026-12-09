"""ข้อ 31 — the light is 2.25 m up and the disc (radius 25 cm) 1.25 m below it, so the shadow's radius is 25·225/125 = 45 cm. To shrink
by 7.5 cm to 37.5 the disc must be 25·225/37.5 = 150 cm below the light: 25 cm lower, 5 minutes at 5 cm a minute.

The answer is the time in minutes. ``solve`` uses similar triangles; ``check`` traces the ray past the disc's rim minute by minute."""

PARAMS = {'r': 25, 'floor': 100, 'below': 125, 'speed': 5, 'shrink': 7.5}
ANSWER = 5.0
VARIANTS = [{'shrink': 15.0}, {'speed': 2.5}, {'r': 20, 'shrink': 6.0}]
TOL = 1e-2


def solve(r=25, floor=100, below=125, speed=5, shrink=7.5):
    H = floor + below
    s0 = r * H / below
    return (r * H / (s0 - shrink) - below) / speed


def check(r=25, floor=100, below=125, speed=5, shrink=7.5):
    H = floor + below
    s0 = r * H / below
    t = 0.0
    while t < 1e4:
        d = below + speed * t
        slope = r / d                                      # the ray through the rim
        if s0 - slope * H >= shrink - 1e-9:
            return t
        t += 0.001
    return None
