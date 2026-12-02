"""Independent checks for the Primary 1 twins' total and one-dozen sets adapted
from the Salesian ป.1 word-problem midterm 3996 (2/2564).

Each test reads the numbers back out of the visible stem, recomputes the answer
by counting (one twin's years, then the other's; twelve single steps for the
dozen) and checks that exactly one visible choice equals it.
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


def single(choices, expected, answer):
    assert [i for i, c in enumerate(choices) if ints(c) == [expected]] == [answer], (choices, expected)


@pytest.mark.parametrize('seed', SEEDS)
def test_twin_ages_total(seed):
    q, stem, choices = visible('math.twin_ages_total_p1', seed)
    assert 'ฝาแฝด' in stem
    (age,) = ints(stem)
    total = 0
    for _ in range(2):                  # twins are the same age
        for _ in range(age):
            total += 1
    single(choices, total, q.answer)


@pytest.mark.parametrize('seed', SEEDS)
def test_one_dozen_and_more(seed):
    q, stem, choices = visible('math.one_dozen_and_more_p1', seed)
    assert '1 โหล' in stem
    (n,) = [x for x in ints(stem) if x != 1]
    step = 1 if 'เพิ่ม' in stem else -1
    for _ in range(12):                 # a dozen, one at a time
        n += step
    single(choices, n, q.answer)


def test_both_dozen_branches_are_drawn():
    stems = {content(generate('math.one_dozen_and_more_p1', Random(s)).stem) for s in range(60)}
    assert any('เพิ่ม' in s for s in stems) and any('ขายไป' in s for s in stems)
