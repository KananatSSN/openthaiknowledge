"""Independent check for the Primary 5 related-weights chain set adapted from
the Salesian ป.5 word-problem final 4706 (1/2564), item 20.

The test reads the first weight, the ขีด difference and the multiple back out
of the stem, rebuilds each animal's weight in grams by repeated addition, and
checks that exactly one choice equals the asked total and that the answer's
sorted position varies.
"""
from collections import Counter
from decimal import Decimal
from random import Random
import re

import pytest

from otk.core import REGISTRY, generate

SEEDS = range(300)


def content(blocks):
    return ' '.join(getattr(b, 'text', getattr(b, 'tex', '')) for b in blocks)


def grams(s):
    return [int(Decimal(x) * 1000) for x in re.findall(r'([\d.]+) กิโลกรัม', s)]


def visible(seed):
    key = 'math.related_weights_chain_p5'
    q = generate(key, Random(seed))
    choices = [content(c.content) for c in q.choices]
    assert len(choices) == len(set(choices)) == REGISTRY[key].max_choices
    return q, content(q.stem), choices


@pytest.mark.parametrize('seed', SEEDS)
def test_related_weights_chain(seed):
    q, stem, choices = visible(seed)
    khit = int(re.search(r'(\d+) ขีด', stem).group(1))
    times = {'สองเท่า': 2, 'สามเท่า': 3}[re.search(r'(สองเท่า|สามเท่า)', stem).group(1)]
    (first,) = grams(stem)
    second = first
    for _ in range(khit):
        second += 100                   # one ขีด is 100 grams
    third = sum(second for _ in range(times))
    expected = third + second
    assert [i for i, c in enumerate(choices) if grams(c) == [expected]] == [q.answer], (choices, expected)


def test_answer_rank_varies():
    ranks = Counter()
    for seed in range(200):
        q, _, choices = visible(seed)
        values = [grams(c)[0] for c in choices]
        ranks[sorted(values).index(values[q.answer])] += 1
    assert max(ranks.values()) < 0.6 * 200, ranks
