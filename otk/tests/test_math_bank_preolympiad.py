"""Sets added for the pre-Olympiad camp papers: each answer re-derived by another route."""

from __future__ import annotations

import math
import re
from random import Random

from otk.api import REGISTRY

SEEDS = range(60)


def _draw(key, seed):
    q = REGISTRY[key].generate(Random(seed))
    texts = [getattr(c.content[0], "text", None) or c.content[0].tex for c in q.choices]
    assert len(set(texts)) == len(texts) == REGISTRY[key].max_choices
    return q.stem[0].text, texts[q.answer]


def test_factorial_prime_power_by_division():
    for seed in SEEDS:
        stem, right = _draw("math.factorial_prime_power_m1", seed)
        n = int(re.search(r"… × (\d+)", stem).group(1))
        p = int(re.search(r"(\d+) ยกกำลัง k", stem).group(1))
        product, k = math.factorial(n), 0
        while product % p == 0:
            product, k = product // p, k + 1
        assert k == int(right), (seed, stem)


def test_incircle_right_triangle_by_distance_to_the_sides():
    for seed in SEEDS:
        stem, right = _draw("math.incircle_right_triangle_m3", seed)
        a, second = (int(v) for v in re.findall(r"(\d+) เซนติเมตร", stem))
        b = math.isqrt(second ** 2 - a ** 2) if "ตรงข้ามมุมฉาก" in stem else second
        c = math.isqrt(a * a + b * b)
        assert c * c == a * a + b * b
        # Corner at (0, 0): the centre (r, r) is r away from the line b·x + a·y = ab as well.
        r = int(right)
        assert 0 < 2 * r < a and abs(b * r + a * r - a * b) == r * c, (seed, stem)


def test_tangent_secant_by_coordinates():
    for seed in SEEDS:
        stem, right = _draw("math.tangent_secant_length_m3", seed)
        near = int(re.search(r"PA = (\d+)", stem).group(1))
        if "AB = " in stem:
            chord, tangent = int(re.search(r"AB = (\d+)", stem).group(1)), int(right)
        else:
            chord, tangent = int(right), int(re.search(r"PT = (\d+)", stem).group(1))
        # P at the origin, secant along the x axis, centre h above the chord's midpoint: PT² = PO² − r².
        for h in (0, 1, 5):
            mid = near + chord / 2
            r2 = (chord / 2) ** 2 + h * h
            assert math.isclose(mid ** 2 + h * h - r2, tangent ** 2), (seed, stem)
