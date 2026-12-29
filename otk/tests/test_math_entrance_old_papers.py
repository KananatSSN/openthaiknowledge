"""The two sets added for the Entrance papers of 2547–2548: the grouped median and the coefficient of range."""
from __future__ import annotations

import random
import re
from fractions import Fraction

import pytest

from otk.core import generate

SEEDS = range(80)


def _q(key, seed):
    q = generate(f"math.{key}", rng=random.Random(seed))
    texts = [getattr(c.content[0], "text", None) or c.content[0].tex for c in q.choices]
    assert len(set(texts)) == len(texts)
    return " ".join(getattr(b, "text", None) or getattr(b, "tex", "") for b in q.stem), texts[q.answer]


def _value(shown):
    m = re.fullmatch(r"(-?)\\[dt]?frac\{(\d+)\}\{(\d+)\}", shown)
    return Fraction(int(m[2]), int(m[3])) if m else Fraction(shown)


@pytest.mark.parametrize("seed", SEEDS)
def test_half_of_the_scores_lie_below_the_grouped_median(seed):
    stem, right = _q("median_grouped_table_m6", seed)
    rows = [tuple(map(int, r)) for r in re.findall(r"(\d+) – (\d+) \| (\d+)", stem)]
    n = sum(f for _, _, f in rows)
    assert len(rows) == 5 and f"{n} คน" in stem
    x, half = _value(right), Fraction(1, 2)
    # Each class spread evenly between its boundaries.
    below = sum(f * min(1, max(0, (x - a + half) / (b - a + 1))) for a, b, f in rows)
    assert 2 * below == n


@pytest.mark.parametrize("seed", SEEDS)
def test_coefficient_of_range(seed):
    stem, right = _q("coefficient_of_range_m6", seed)
    if "ข้อมูลชุดหนึ่ง" in stem:
        total = int(re.search(r"รวมกันเท่ากับ (\d+)", stem)[1])
        coef = _value(re.search(r"พิสัยเท่ากับ (\S+) พิสัย", stem)[1])
        hi, lo = (total + _value(right)) / 2, (total - _value(right)) / 2
        assert (hi - lo) / (hi + lo) == coef and hi.denominator == 1
    else:
        data = sorted(int(v) for v in re.findall(r"\d+", stem))
        assert _value(right) * (data[0] + data[-1]) == data[-1] - data[0]
