"""Independent checks for the Primary 2 grouping, before-selling, fill-up,
times-then-total and elapsed-time sets adapted from the Salesian ป.2
word-problem papers 4166 (2/2565) and 4169 (1/2565).

Each test reads the numbers back out of the visible stem, recomputes the answer
by its own route (repeated subtraction, counting minutes on a clock) and checks
that exactly one visible choice equals it.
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


def single(choices, ok, answer):
    hits = [i for i, c in enumerate(choices) if ok(c)]
    assert hits == [answer], choices


@pytest.mark.parametrize('seed', SEEDS)
def test_groups_and_leftover(seed):
    q, stem, choices = visible('math.groups_and_leftover_p2', seed)
    total, size = ints(stem)
    groups, left = 0, total
    while left >= size:                 # repeated subtraction, not divmod
        left -= size
        groups += 1
    single(choices, lambda c: ints(c) == [groups, left], q.answer)


@pytest.mark.parametrize('seed', SEEDS)
def test_amount_before_selling(seed):
    q, stem, choices = visible('math.amount_before_selling_p2', seed)
    sold, left = ints(stem)
    single(choices, lambda c: ints(c) == [sold + left], q.answer)


@pytest.mark.parametrize('seed', SEEDS)
def test_litres_to_fill(seed):
    q, stem, choices = visible('math.litres_to_fill_p2', seed)
    capacity, have = ints(stem)
    # Count up from what is there to the brim.
    need = next(k for k in range(capacity + 1) if have + k == capacity)
    single(choices, lambda c: ints(c) == [need], q.answer)


@pytest.mark.parametrize('seed', SEEDS)
def test_times_then_total(seed):
    q, stem, choices = visible('math.times_then_total_p2', seed)
    a, n = ints(stem)
    second = sum(a for _ in range(n))
    single(choices, lambda c: ints(c) == [a + second], q.answer)


@pytest.mark.parametrize('seed', SEEDS)
def test_elapsed_hours_minutes(seed):
    q, stem, choices = visible('math.elapsed_hours_minutes_p2', seed)
    sh, sm, eh, em = ints(stem)
    # Walk the clock a minute at a time.
    minutes, h, m = 0, sh, sm
    while (h, m) != (eh, em):
        m += 1
        if m == 60:
            h, m = h + 1, 0
        minutes += 1

    def ok(c):
        hm = re.fullmatch(r'(?:(\d+) ชั่วโมง )?(\d+) นาที', c)
        return int(hm.group(1) or 0) * 60 + int(hm.group(2)) == minutes
    single(choices, ok, q.answer)
