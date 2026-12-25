"""ข้อ 12 — the figure shows a⃗ pointing straight down, b⃗ up to the right and c⃗ up to the left, 125° between a⃗ and b⃗ and 110° between
a⃗ and c⃗. So b⃗ is 35° and c⃗ 20° above the x-axis: |b⃗| cos 35° = |c⃗| cos 20° and |a⃗| = |b⃗| sin 35° + |c⃗| sin 20°. That gives
|a⃗| cosec 20° = |c⃗|(1 + tan 35°/tan 20°), choice 4.

``ab`` and ``ac`` are the two marked angles; the choices keep 35° and 20°. The answer lists the true ones. ``check`` uses the
rule of sines for three forces."""
import math

PARAMS = {'ab': 125, 'ac': 110}
ANSWER = (4,)
VARIANTS = [{'ab': 110, 'ac': 125}, {'ab': 120, 'ac': 120}, {'ab': 100, 'ac': 110}]


def judge(a, c):
    r = math.radians
    t20, t35 = math.tan(r(20)), math.tan(r(35))
    s20, s35 = math.sin(r(20)), math.sin(r(35))
    pairs = ((a / s35, c * (1 + t35 / t20)), (a / s20, c * (1 + t20 / t35)), (a / s35, c * (1 + t20 / t35)),
             (a / s20, c * (1 + t35 / t20)))
    return tuple(i for i, (u, v) in enumerate(pairs, 1) if abs(u - v) < 1e-9)


def solve(ab, ac):
    up_b, up_c = math.radians(ab - 90), math.radians(ac - 90)
    b = math.cos(up_c) / math.cos(up_b)                  # with |c⃗| = 1
    return judge(b * math.sin(up_b) + math.sin(up_c), 1.0)


def check(ab, ac):
    # each length is proportional to the sine of the angle between the other two
    r = math.radians
    return judge(math.sin(r(360 - ab - ac)), math.sin(r(ab)))
