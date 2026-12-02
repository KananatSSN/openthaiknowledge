"""Independent checks for the Primary 1 amount-before-using and years-ago sets
adapted from the Salesian ป.1 word-problem midterm 4008 (2/2565).

Each test reads the numbers back out of the visible stem, recomputes the answer
by counting (on from the leftover, back from the present age) and checks that
exactly one visible choice equals it.
"""
from random import Random
import re

import pytest

from otk.core import REGISTRY, generate

SEEDS = range(300)


def content(blocks):
    return ' '.join(getattr(b, 'text', getattr(b, 'tex', '')) for b in blocks)


def ints(s):
    return [int(x) for x in re.findall(r'\d+', s)]


def visible(key, seed):
    q = generate(key, Random(seed))
    choices = [content(c.content) for c in q.choices]
    assert len(choices) == len(set(choices)) == REGISTRY[key].max_choices
    return q, content(q.stem), choices


@pytest.mark.parametrize('seed', SEEDS)
def test_amount_before_using(seed):
    q, stem, choices = visible('math.amount_before_using_p1', seed)
    used, left = ints(stem)
    total = left
    for _ in range(used):               # count on from what is left
        total += 1
    assert [i for i, c in enumerate(choices) if ints(c) == [total]] == [q.answer]


@pytest.mark.parametrize('seed', SEEDS)
def test_age_years_ago(seed):
    q, stem, choices = visible('math.age_years_ago_p1', seed)
    now, years = ints(stem)
    age = now
    for _ in range(years):              # count back one birthday at a time
        age -= 1
    assert [i for i, c in enumerate(choices) if ints(c) == [age]] == [q.answer]
