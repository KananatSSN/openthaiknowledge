"""Independent checks for the Primary 2 pool-then-pack and discount sets adapted
from the Salesian ป.2 word-problem papers 4151 (2/2564) and 4172 (1/2565).

Each test reads the numbers back out of the visible stem, recomputes the answer
by its own route (filling bags one at a time from the pooled pile; stepping the
price one baht at a time) and checks that exactly one visible choice equals it.
"""
from collections import Counter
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
def test_pool_then_pack(seed):
    q, stem, choices = visible('math.pool_then_pack_p2', seed)
    a, b, size = ints(stem)
    pile, bags = a + b, 0
    while pile >= size:                 # fill one bag at a time
        pile -= size
        bags += 1
    single(choices, bags, q.answer)


@pytest.mark.parametrize('seed', SEEDS)
def test_price_after_discount(seed):
    q, stem, choices = visible('math.price_after_discount_p2', seed)
    if 'ต้องจ่าย' in stem:
        price, off = ints(stem)
        step = -1                       # the price comes down by the discount
    else:
        off, price = ints(stem)
        step = 1                        # the tag was the paid amount plus the discount
    for _ in range(off):
        price += step
    single(choices, price, q.answer)


@pytest.mark.parametrize('key', ['math.pool_then_pack_p2', 'math.price_after_discount_p2'])
def test_answer_rank_varies(key):
    ranks = Counter()
    for seed in range(200):
        q, _, choices = visible(key, seed)
        values = [ints(c)[0] for c in choices]
        ranks[sorted(values).index(values[q.answer])] += 1
    assert max(ranks.values()) < 0.6 * 200, ranks


def test_both_discount_branches_are_drawn():
    stems = {visible('math.price_after_discount_p2', s)[1] for s in range(40)}
    assert any('ต้องจ่าย' in s for s in stems) and any('เดิม' in s for s in stems)
