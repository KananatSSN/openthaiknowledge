"""Independent checks for the sets adapted from the ASMOPSS Thailand 2022
national selection papers: ป.1 (3538) items 18, 26, 29 and ป.5 (3434) item 28.

Each test reads the numbers back from the stem and answers by a separate
route: brute force over unknowns, or simulating the bouncing ball.
"""
from collections import Counter
from fractions import Fraction
from random import Random
import re

import pytest

from otk.core import generate

SEEDS = range(300)


def content(blocks):
    return ' '.join(getattr(b, 'text', getattr(b, 'tex', '')) for b in blocks)


def draw(key, seed):
    q = generate(f'math.{key}', Random(seed))
    choices = [content(c.content) for c in q.choices]
    assert len(choices) == 4 and len(set(choices)) == 4
    return content(q.stem), choices, q.answer


def keyed(choices, answer, expected):
    assert [i for i, c in enumerate(choices) if c == expected] == [answer]


@pytest.mark.parametrize('seed', SEEDS)
def test_related_amounts_total(seed):
    stem, choices, answer = draw('related_amounts_total_p1', seed)
    a, b, c = map(int, re.search(r'ได้ (\d+) บาท .*?มากกว่า\S* (\d+) บาท .*?น้อยกว่า\S* (\d+) บาท', stem).groups())
    # Brute force each child's amount from the two comparisons.
    second = next(x for x in range(100) if x - a == b)
    third = next(x for x in range(100) if a == x - c)
    keyed(choices, answer, f'{a + second + third} บาท')


@pytest.mark.parametrize('seed', SEEDS)
def test_digit_sum_count(seed):
    stem, choices, answer = draw('digit_sum_count_p1', seed)
    bound, total = map(int, re.search(r'มากกว่า (\d+) .*?เท่ากับ (\d+)', stem).groups())
    count = sum(1 for tens in range(1, 10) for ones in range(10)
                if tens * 10 + ones > bound and tens + ones == total)
    keyed(choices, answer, str(count))


@pytest.mark.parametrize('seed', SEEDS)
def test_double_plus_equation(seed):
    stem, choices, answer = draw('double_plus_equation_p1', seed)
    extra, result = map(int, re.search(r'\+ \w \+ (\d+) = (\d+)', stem).groups())
    solutions = [x for x in range(100) if x + x + extra == result]
    assert len(solutions) == 1
    keyed(choices, answer, str(solutions[0]))


@pytest.mark.parametrize('seed', SEEDS)
def test_bounce_distance(seed):
    stem, choices, answer = draw('bounce_distance_p5', seed)
    height, hits = map(int, re.search(r'ที่สูง (\d+) เมตร .*?ครั้งที่ (\d+)', stem).groups())
    travelled, drop, hit = Fraction(0), Fraction(height), 0
    while True:
        travelled += drop
        hit += 1
        if hit == hits:
            break
        drop /= 2
        travelled += drop  # the rise before the next fall
    text = f'{float(travelled):,.2f}'.rstrip('0').rstrip('.')
    keyed(choices, answer, f'{text} เมตร')


def _value(choice):
    return float(re.sub(r'[^\d.]', '', choice))


@pytest.mark.parametrize('key', ['related_amounts_total_p1', 'digit_sum_count_p1',
                                 'double_plus_equation_p1', 'bounce_distance_p5'])
def test_answer_rank_is_spread(key):
    ranks = Counter()
    for seed in range(200):
        _, choices, answer = draw(key, seed)
        ranks[sorted(choices, key=_value).index(choices[answer])] += 1
    assert max(ranks.values()) < 0.6 * 200, ranks
