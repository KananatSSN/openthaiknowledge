"""Independent checks for the sets adapted from the Salesian 2/2563 finals:
ป.3 word problems 4321 (items 7-8) and ป.6 word problems 4867 (items 11, 15,
16).

Each test reads the numbers back from the stem and answers by a separate
route: walking the repeating sequence, brute-forcing the part size, or
stepping through the sales and the days of interest with exact fractions.
"""
from collections import Counter
from fractions import Fraction
from random import Random
import re

import pytest

from otk.core import generate

SEEDS = range(300)
KEYS = ['repeating_nth_term_p3', 'ratio_from_difference_p6', 'resale_chain_price_p6', 'interest_for_days_p6']


def content(blocks):
    return ' '.join(getattr(b, 'text', getattr(b, 'tex', '')) for b in blocks)


def draw(key, seed):
    q = generate(f'math.{key}', Random(seed))
    choices = [content(c.content) for c in q.choices]
    assert len(choices) == 4 and len(set(choices)) == 4
    return content(q.stem), choices, q.answer


def keyed(choices, answer, expected):
    assert [i for i, c in enumerate(choices) if c == expected] == [answer]


def number(text):
    return int(text.replace(',', ''))


@pytest.mark.parametrize('seed', SEEDS)
def test_repeating_nth_term(seed):
    stem, choices, answer = draw('repeating_nth_term_p3', seed)
    shown = [int(v) for v in stem.split(' ...')[0].split()]
    position = int(re.search(r'จำนวนที่ (\d+)', stem).group(1))
    period = next(p for p in range(1, len(shown)) if all(shown[i] == shown[i % p] for i in range(len(shown))))
    sequence = []
    while len(sequence) < position:
        sequence.extend(shown[:period])
    keyed(choices, answer, str(sequence[position - 1]))


@pytest.mark.parametrize('seed', SEEDS)
def test_ratio_from_difference(seed):
    stem, choices, answer = draw('ratio_from_difference_p6', seed)
    m = re.search(r'ต่อจำนวน(\S+)เป็น (\d+) : (\d+) ถ้ามี(\S+)มากกว่า\S+ ([\d,]+) (\S+) จะมี(\S+)กี่', stem)
    second, big, small, first, gap, unit, asked = m.group(1), int(m.group(2)), int(m.group(3)), m.group(4), number(m.group(5)), m.group(6), m.group(7)
    part = next(k for k in range(1, 10000) if big * k - small * k == gap)
    value = (small if asked == second else big) * part
    assert asked in (first, second)
    keyed(choices, answer, f'{value:,} {unit}')


@pytest.mark.parametrize('seed', SEEDS)
def test_resale_chain_price(seed):
    stem, choices, answer = draw('resale_chain_price_p6', seed)
    cost = number(re.search(r'ราคา ([\d,]+) บาท', stem).group(1))
    price = Fraction(cost)
    for word, rate in re.findall(r'(ได้กำไร|ขาดทุน) (\d+)%', stem):
        price += price * int(rate) / 100 * (1 if word == 'ได้กำไร' else -1)
    assert price.denominator == 1
    keyed(choices, answer, f'{int(price):,} บาท')


@pytest.mark.parametrize('seed', SEEDS)
def test_interest_for_days(seed):
    stem, choices, answer = draw('interest_for_days_p6', seed)
    principal = number(re.search(r'ฝากธนาคาร ([\d,]+) บาท', stem).group(1))
    rate = int(re.search(r'ร้อยละ (\d+) ต่อปี', stem).group(1))
    days = int(re.search(r'ครบ (\d+) วัน', stem).group(1))
    daily = Fraction(principal * rate, 100) / 365
    total = principal + sum(daily for _ in range(days))
    assert total.denominator == 1
    keyed(choices, answer, f'{int(total):,} บาท')


@pytest.mark.parametrize('key', KEYS)
def test_answer_rank_is_spread(key):
    ranks = Counter()
    for seed in range(200):
        _, choices, answer = draw(key, seed)
        ranks[sorted(choices, key=lambda c: number(c.split()[0])).index(choices[answer])] += 1
    assert max(ranks.values()) < 0.6 * 200, ranks


def _numbers(choice):
    return [int(v.replace(',', '')) for v in choice.replace('...', '').split()]


@pytest.mark.parametrize('seed', SEEDS)
def test_pattern_kind_choice(seed):
    stem, choices, answer = draw('pattern_kind_choice_p3', seed)
    rows = [_numbers(c) for c in choices]
    assert len({len(r) for r in rows}) == 1
    steps = [{b - a for a, b in zip(r, r[1:])} for r in rows]
    if 'แบบรูปซ้ำ' in stem:
        repeating = [i for i, r in enumerate(rows)
                     if len(steps[i]) > 1 and any(all(r[j] == r[j % p] for j in range(len(r))) for p in range(2, 5))]
        assert repeating == [answer]
        assert all(min(r) >= 0 for r in rows)
    else:
        assert all(len(s) == 1 for s in steps)
        values = [next(iter(s)) for s in steps]
        odd = [i for i, v in enumerate(values) if values.count(v) == 1]
        assert odd == [answer]


def _duration(text, base):
    parts = re.findall(r'(\d+) (\S+)', text)
    return sum(int(v) * (base if unit in ('ชั่วโมง', 'เดือน') else 1) for v, unit in parts)


@pytest.mark.parametrize('seed', SEEDS)
def test_repeated_duration(seed):
    stem, choices, answer = draw('repeated_duration_p4', seed)
    base = 60 if 'ชั่วโมง' in stem else 30
    times = int(re.search(r'(?:เป็นเวลา|เดินทาง) (\d+) (?:วัน|เที่ยว)', stem).group(1))
    big, small = map(int, re.search(r'(?:วันละ|เที่ยวละ) (\d+) \S+ (\d+)', stem).groups())
    total = 0
    for _ in range(times):  # add one period at a time, regrouping as we go
        total += big * base + small
    values = [_duration(c, base) for c in choices]
    assert all(_duration(c, base) % base == int(re.findall(r'\d+', c)[1]) % base if len(re.findall(r'\d+', c)) > 1 else True
               for c in choices)
    assert [i for i, v in enumerate(values) if v == total] == [answer]


def test_repeated_duration_rank_is_spread():
    ranks = Counter()
    for seed in range(200):
        stem, choices, answer = draw('repeated_duration_p4', seed)
        base = 60 if 'ชั่วโมง' in stem else 30
        values = [_duration(c, base) for c in choices]
        ranks[sorted(values).index(values[answer])] += 1
    assert max(ranks.values()) < 0.6 * 200, ranks


@pytest.mark.parametrize('seed', SEEDS)
def test_partial_fill_litres(seed):
    stem, choices, answer = draw('partial_fill_litres_p5', seed)
    w, length, h = map(int, re.search(r'กว้าง (\d+) เซนติเมตร ยาว (\d+) เซนติเมตร สูง (\d+)', stem).groups())
    depth = Fraction(h, 2) if 'ครึ่งหนึ่ง' in stem else int(re.search(r'ใส่น้ำสูง (\d+)', stem).group(1))
    # Count litre cubes (10 × 10 × 10 cm) layer by layer of 1 cm.
    cm3 = sum(w * length for _ in range(int(depth))) + (w * length * (depth - int(depth)))
    litres = Fraction(cm3, 1000)
    assert litres.denominator == 1
    keyed(choices, answer, f'{int(litres):,} ลิตร')


def test_partial_fill_rank_is_spread():
    ranks = Counter()
    for seed in range(200):
        _, choices, answer = draw('partial_fill_litres_p5', seed)
        ranks[sorted(choices, key=lambda c: number(c.split()[0])).index(choices[answer])] += 1
    assert max(ranks.values()) < 0.6 * 200, ranks
