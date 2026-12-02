"""Independent checks for the Primary 3 litre difference, per-month, packs-and-
price and sentence-to-story sets adapted from the Salesian ป.3 word-problem
finals 4339 (1/2564) and 4345 (2/2565).

Each test reads the numbers back out of the visible stem and recomputes the
answer by its own route: millilitres counted down in 10 ml steps, the total
shared out a month or day at a time, items counted pack by pack, and the
story's operation read from its wording.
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
    return [int(x.replace(',', '')) for x in re.findall(r'\d[\d,]*', s)]


def ml(s):
    """Every volume in ``s`` as millilitres, in order."""
    out = []
    for litres, rest in re.findall(r'(?:([\d,]+) ลิตร)?\s*(?:([\d,]+) มิลลิลิตร)?', s):
        if litres or rest:
            out.append(int((litres or '0').replace(',', '')) * 1000 + int((rest or '0').replace(',', '')))
    return out


def visible(key, seed):
    q = generate(key, Random(seed))
    choices = [content(c.content) for c in q.choices]
    assert len(choices) == len(set(choices)) == REGISTRY[key].max_choices
    return q, content(q.stem), choices


@pytest.mark.parametrize('seed', SEEDS)
def test_litre_ml_difference(seed):
    q, stem, choices = visible('math.litre_ml_difference_p3', seed)
    a, b = ml(stem)
    left = a
    while left - 10 >= a - b:           # take the smaller volume off 10 ml at a time
        left -= 10
    assert [i for i, c in enumerate(choices) if ml(c) == [left]] == [q.answer], (choices, left)


@pytest.mark.parametrize('seed', SEEDS)
def test_per_month_from_period(seed):
    q, stem, choices = visible('math.per_month_from_period_p3', seed)
    parts = {'ครึ่งปี': 6, 'สัปดาห์': 7}
    n = next(v for k, v in parts.items() if k in stem)
    (total,) = [x for x in ints(stem) if x > 1]
    shares = [0] * n
    for i in range(total):              # deal the total out one at a time
        shares[i % n] += 1
    assert len(set(shares)) == 1
    assert [i for i, c in enumerate(choices) if ints(c) == [shares[0]]] == [q.answer]


@pytest.mark.parametrize('seed', SEEDS)
def test_packs_items_price(seed):
    q, stem, choices = visible('math.packs_items_price_p3', seed)
    packs, per, price = ints(stem)
    money = 0
    for _ in range(packs):
        for _ in range(per):
            money += price
    assert [i for i, c in enumerate(choices) if ints(c) == [money]] == [q.answer]


def operation(story):
    if 'แบ่ง' in story and 'เท่า ๆ กัน' in story:
        return '÷'
    if 'เดือนละ' in story or 'ถ้าซื้อ' in story:
        return '×'
    if 'เหลือ' in story:
        return '−'
    return '+'


@pytest.mark.parametrize('seed', SEEDS)
def test_story_for_sentence(seed):
    q, stem, choices = visible('math.story_for_sentence_p3', seed)
    op = re.search(r'[×÷]', stem).group(0)
    a, b = ints(stem)[:2]
    assert sorted(operation(c) for c in choices) == sorted('×÷−+')
    assert [i for i, c in enumerate(choices) if operation(c) == op] == [q.answer]
    assert all(ints(c)[:2] == [a, b] for c in choices)


@pytest.mark.parametrize('key', ['math.litre_ml_difference_p3', 'math.per_month_from_period_p3',
                                 'math.packs_items_price_p3'])
def test_answer_rank_varies(key):
    ranks = Counter()
    for seed in range(200):
        q, _, choices = visible(key, seed)
        values = [ml(c)[0] if 'ลิตร' in c else ints(c)[0] for c in choices]
        ranks[sorted(values).index(values[q.answer])] += 1
    assert max(ranks.values()) < 0.6 * 200, ranks


def satang(s):
    """Every amount in ``s`` as satang: "1,906 บาท 25 สตางค์" or "134.25 บาท"."""
    out = []
    for baht, dec, sat in re.findall(r'([\d,]+)(?:\.(\d\d))? บาท(?: (\d+) สตางค์)?', s):
        out.append(int(baht.replace(',', '')) * 100 + int(dec or sat or 0))
    return out


@pytest.mark.parametrize('seed', SEEDS)
def test_subtract_baht_satang(seed):
    q, stem, choices = visible('math.subtract_baht_satang_p3', seed)
    a, b = satang(stem)
    left = a
    for _ in range(b // 25):            # take the smaller sum off a quarter-baht at a time
        left -= 25
    assert [i for i, c in enumerate(choices) if satang(c) == [left]] == [q.answer], (choices, left)


@pytest.mark.parametrize('seed', SEEDS)
def test_share_bill_satang(seed):
    q, stem, choices = visible('math.share_bill_satang_p3', seed)
    (people,) = [x for x in ints(stem.split('รับประทาน')[0])]
    (bill,) = satang(stem)
    share = 0
    while (share + 25) * people <= bill:   # raise each share a quarter-baht at a time
        share += 25
    assert share * people == bill
    assert [i for i, c in enumerate(choices) if satang(c) == [share]] == [q.answer]


@pytest.mark.parametrize('key', ['math.subtract_baht_satang_p3', 'math.share_bill_satang_p3'])
def test_money_answer_rank_varies(key):
    ranks = Counter()
    for seed in range(200):
        q, _, choices = visible(key, seed)
        values = [satang(c)[0] for c in choices]
        ranks[sorted(values).index(values[q.answer])] += 1
    assert max(ranks.values()) < 0.6 * 200, ranks
