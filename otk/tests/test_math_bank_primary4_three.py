"""Independent checks for the Primary 4 pack-then-sell, end-time and
tasks-in-hours sets adapted from the Salesian ป.4 word-problem finals 4527
(2/2565) and 4533 (1/2565).

Each test reads the numbers back out of the visible stem, recomputes the answer
by its own route (repeated subtraction, stepping a clock a minute at a time)
and checks that exactly one visible choice equals it.
"""
from random import Random
import re

import pytest

from otk.core import REGISTRY, generate

SEEDS = range(300)


def content(blocks):
    return ' '.join(getattr(b, 'text', getattr(b, 'tex', '')) for b in blocks)


def ints(s):
    return [int(x.replace(',', '')) for x in re.findall(r'\d[\d,]*', s)]


def visible(key, seed):
    q = generate(key, Random(seed))
    choices = [content(c.content) for c in q.choices]
    assert len(choices) == len(set(choices)) == REGISTRY[key].max_choices
    return q, content(q.stem), choices


def single(choices, ok, answer):
    assert [i for i, c in enumerate(choices) if ok(c)] == [answer], choices


@pytest.mark.parametrize('seed', SEEDS)
def test_pack_then_sell(seed):
    q, stem, choices = visible('math.pack_then_sell_p4', seed)
    total, size, price = ints(stem)
    packs, left = 0, total
    while left >= size:                 # fill packs one at a time
        left -= size
        packs += 1
    assert left == 0
    money = sum(price for _ in range(packs))
    single(choices, lambda c: ints(c) == [money], q.answer)


@pytest.mark.parametrize('seed', SEEDS)
def test_end_time_after_duration(seed):
    q, stem, choices = visible('math.end_time_after_duration_p4', seed)
    dh, dm, h, m = [int(x) for x in re.findall(r'\d+', stem)]
    for _ in range(dh * 60 + dm):       # step the clock a minute at a time
        m += 1
        if m == 60:
            h, m = h + 1, 0
    single(choices, lambda c: c == f'{h:02d}.{m:02d} น.', q.answer)


@pytest.mark.parametrize('seed', SEEDS)
def test_tasks_in_hours(seed):
    q, stem, choices = visible('math.tasks_in_hours_p4', seed)
    _, each, hours = ints(stem)
    done, clock = 0, 0
    while clock + each <= hours * 60:   # lay the pieces end to end
        clock += each
        done += 1
    assert clock == hours * 60
    single(choices, lambda c: ints(c) == [done], q.answer)
