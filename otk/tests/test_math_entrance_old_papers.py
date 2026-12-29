"""The sets added for the Entrance papers of 2546–2548: grouped median, coefficient of range, quartile deviation,
simple price index and real income."""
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


@pytest.mark.parametrize("seed", SEEDS)
def test_quartile_deviation(seed):
    stem, right = _q("quartile_deviation_m6", seed)
    data = sorted(int(v) for v in re.findall(r"\d+", stem))
    n = len(data)
    # The quartile leaves a quarter of the n + 1 gaps on its own side.
    q1, = [x for x in data if 4 * sum(y <= x for y in data) == n + 1]
    q3, = [x for x in data if 4 * sum(y >= x for y in data) == n + 1]
    bottom = q3 + q1 if "สัมประสิทธิ์" in stem else 2
    assert _value(right) * bottom == q3 - q1


@pytest.mark.parametrize("seed", SEEDS)
def test_simple_price_index(seed):
    stem, right = _q("simple_price_index_m6", seed)
    rows = [tuple(map(int, r)) for r in re.findall(r"\| (\d+) \| (\d+)(?!\d)", stem)]
    assert len(rows) == 3
    if "ราคารวม" in stem:
        assert int(right) * sum(b for b, _ in rows) == 100 * sum(p for _, p in rows)
    else:
        a, b, c = (b for b, _ in rows)
        p, q, r = (p for _, p in rows)
        assert 3 * int(right) * a * b * c == 100 * (p * b * c + q * a * c + r * a * b)


@pytest.mark.parametrize("seed", SEEDS)
def test_real_income(seed):
    stem, right = _q("real_income_m6", seed)
    right = int(re.sub(r"\D", "", right))
    cpi = int(re.search(r"เท่ากับ (\d+) เมื่อ", stem)[1])
    given = int(re.search(r"เดือนละ ([\d,]+) บาท", stem)[1].replace(",", ""))
    money, real = (given, right) if "แท้จริงต่อเดือน" in stem else (right, given)
    assert real * cpi == 100 * money
