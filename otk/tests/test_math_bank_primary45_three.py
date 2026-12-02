"""Independent checks for the Primary 4 and 5 sets adapted from the Salesian
word-problem midterms 4530 (ป.4, 2/2565) and 4712 (ป.5, 2/2565): three
same-denominator fraction steps, a related decimal amount and its total, and
boxes needed for a liquid.

Each test reads the numbers back out of the visible stem and recomputes the
answer by its own route (parts counted one at a time, satang added up, liquid
poured box by box), then checks that exactly one choice has that value and
that the answer's sorted position is not a giveaway.
"""
from collections import Counter
from fractions import Fraction
from random import Random
import re

import pytest

from otk.core import REGISTRY, generate

SEEDS = range(300)


def content(blocks):
    return ' '.join(getattr(b, 'text', getattr(b, 'tex', '')) for b in blocks)


def visible(key, seed):
    q = generate(key, Random(seed))
    choices = [content(c.content) for c in q.choices]
    assert len(choices) == len(set(choices)) == REGISTRY[key].max_choices
    return q, content(q.stem), choices


def fractions(s):
    return [Fraction(int(n), int(d)) for n, d in re.findall(r'(\d+)/(\d+)', s)]


def satang(s):
    return [int(b.replace(',', '')) * 100 + int(c) for b, c in re.findall(r'([\d,]+)\.(\d\d) บาท', s)]


def ints(s):
    return [int(x) for x in re.findall(r'\d+', s)]


def value(key, choice):
    if 'fraction' in key:
        return fractions(choice)[0]
    if 'decimal' in key:
        return satang(choice)[0]
    return ints(choice)[0]


def single(key, choices, expected, answer):
    assert [i for i, c in enumerate(choices) if value(key, c) == expected] == [answer], (choices, expected)


@pytest.mark.parametrize('seed', SEEDS)
def test_fraction_three_step(seed):
    key = 'math.fraction_three_step_p4'
    q, stem, choices = visible(key, seed)
    (a, b, c), d = fractions(stem), int(re.search(r'/(\d+)', stem).group(1))
    parts = a.numerator * (d // a.denominator)
    first, second = (-1, 1) if stem.index('แบ่งให้') < stem.index('ได้มาเพิ่ม') else (1, -1)
    for _ in range(b.numerator * (d // b.denominator)):
        parts += first
    for _ in range(c.numerator * (d // c.denominator)):
        parts += second
    single(key, choices, Fraction(parts, d), q.answer)


@pytest.mark.parametrize('seed', SEEDS)
def test_decimal_related_total(seed):
    key = 'math.decimal_related_total_p4'
    q, stem, choices = visible(key, seed)
    x, y = satang(stem)
    other = x - y if 'น้อยกว่า' in stem else x + y
    single(key, choices, sum([x, other]), q.answer)


@pytest.mark.parametrize('seed', SEEDS)
def test_boxes_for_liquid(seed):
    key = 'math.boxes_for_liquid_p5'
    q, stem, choices = visible(key, seed)
    litres, w, length, h = ints(stem)
    left, boxes = litres * 1000, 0
    while left > 0:                     # fill one box after another
        left -= w * length * h
        boxes += 1
    single(key, choices, boxes, q.answer)


@pytest.mark.parametrize('key', ['math.fraction_three_step_p4', 'math.decimal_related_total_p4',
                                 'math.boxes_for_liquid_p5'])
def test_answer_rank_varies(key):
    ranks = Counter()
    for seed in range(200):
        q, _, choices = visible(key, seed)
        values = [value(key, c) for c in choices]
        assert len(set(values)) == 4
        ranks[sorted(values).index(values[q.answer])] += 1
    assert max(ranks.values()) < 0.6 * 200, ranks


def test_both_branches_are_drawn():
    for key, marks in (('math.fraction_three_step_p4', ('เหลือ', 'ตอนนี้')),
                       ('math.decimal_related_total_p4', ('น้อยกว่า', 'มากกว่า'))):
        stems = [visible(key, s)[1] for s in range(40)]
        assert all(any(m in s for s in stems) for m in marks), key
