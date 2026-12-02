"""Independent checks for the Primary 5 percent, perimeter, area and dozen sets
adapted from the Salesian word-problem finals 4709 (2/2565) and 4715 (1/2565).

Each test reads the numbers back out of the visible stem, recomputes the answer
by its own route (exact Fractions, counting edges, repeated addition) and checks
that exactly one visible choice equals it.
"""
from fractions import Fraction
from random import Random
import re

import pytest

from otk.core import REGISTRY, generate

SEEDS = range(300)


def content(blocks):
    return ' '.join(getattr(b, 'text', getattr(b, 'tex', '')) for b in blocks)


def nums(s):
    return [Fraction(x.replace(',', '')) for x in re.findall(r'\d[\d,]*(?:\.\d+)?', s)]


def visible(key, seed):
    q = generate(key, Random(seed))
    choices = [content(c.content) for c in q.choices]
    assert len(choices) == len(set(choices)) == REGISTRY[key].max_choices
    return q, content(q.stem), choices


def single(choices, expected, answer):
    hits = [i for i, c in enumerate(choices) if nums(c) == [expected]]
    assert hits == [answer], (choices, expected)


@pytest.mark.parametrize('seed', SEEDS)
def test_profit_loss_price(seed):
    q, stem, choices = visible('math.profit_loss_price_p5', seed)
    cost, rate = nums(stem)[:2]
    change = cost * rate / 100
    if 'ได้กำไรกี่บาท' in stem:
        expected = change
    elif 'ขาดทุน' in stem:
        expected = cost - change
    else:
        expected = cost + change
    single(choices, expected, q.answer)


@pytest.mark.parametrize('seed', SEEDS)
def test_rate_from_two_amounts(seed):
    q, stem, choices = visible('math.rate_from_two_amounts_p5', seed)
    a, b = nums(stem)[:2]
    if 'ขายจริง' in stem:
        expected = (a - b) / a * 100          # discount over the tag price
    else:
        expected = b / a * 100                # interest or profit over the base
    single(choices, expected, q.answer)


@pytest.mark.parametrize('seed', SEEDS)
def test_trapezoid_perimeter(seed):
    q, stem, choices = visible('math.trapezoid_perimeter_p5', seed)
    single(choices, sum(nums(stem)), q.answer)


@pytest.mark.parametrize('seed', SEEDS)
def test_rhombus_strip_perimeter(seed):
    q, stem, choices = visible('math.rhombus_strip_perimeter_p5', seed)
    n, perimeter = nums(stem)
    side = perimeter / 4
    # Count the boundary edges of n rhombi in a row: every edge of every rhombus,
    # less the n − 1 shared edges counted twice.
    edges = 4 * n - 2 * (n - 1)
    single(choices, edges * side, q.answer)


@pytest.mark.parametrize('seed', SEEDS)
def test_repeated_quad_area(seed):
    q, stem, choices = visible('math.repeated_quad_area_p5', seed)
    a, b, count = nums(stem)
    one = a * b / 2 if 'ขนมเปียกปูน' in stem else a * b
    single(choices, sum(one for _ in range(int(count))), q.answer)


@pytest.mark.parametrize('seed', SEEDS)
def test_dozen_price_count(seed):
    q, stem, choices = visible('math.dozen_price_count_p5', seed)
    dozen, money = nums(stem)
    each = dozen / 12
    expected = money / each
    assert expected.denominator == 1
    single(choices, expected, q.answer)


def test_every_branch_is_drawn():
    seen = {}
    for seed in range(300):
        for key, marks in (('math.profit_loss_price_p5', ('ได้กำไรกี่บาท', 'ขาดทุน')),
                           ('math.rate_from_two_amounts_p5', ('ขายจริง', 'ดอกเบี้ย', 'กำไร')),
                           ('math.repeated_quad_area_p5', ('ขนมเปียกปูน', 'ด้านขนาน'))):
            stem = content(generate(key, Random(seed)).stem)
            seen.setdefault(key, set()).add(tuple(m in stem for m in marks))
    assert len(seen['math.profit_loss_price_p5']) == 3
    assert len(seen['math.rate_from_two_amounts_p5']) == 3
    assert len(seen['math.repeated_quad_area_p5']) == 2
