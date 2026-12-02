"""Independent checks for the Primary 3 weight, capacity and add-subtract stories
adapted from papers 4351 (1/2565) and 4360 (2/2567).

Each test reads the numbers back out of the visible stem, recomputes the answer
by its own route (everything in the smallest unit, Fractions for halves), and
checks that exactly one visible choice equals it.
"""
from fractions import Fraction
from random import Random
import re

import pytest

from otk.core import REGISTRY, generate

KEYS = ('math.mixed_weight_result_p3', 'math.khit_gram_total_p3', 'math.mixed_capacity_sum_p3',
        'math.capacity_top_up_p3', 'math.which_larger_by_how_much_p3', 'math.cheaper_then_total_p3',
        'math.income_then_expense_p3', 'math.times_as_much_p3')
SEEDS = range(300)


def content(blocks):
    return ' '.join(getattr(b, 'text', getattr(b, 'tex', '')) for b in blocks)


def num(s):
    return int(s.replace(',', ''))


def amount(text_, big, small, factor):
    """Total in the small unit of every '<n> big <m> small', '<n> big', '<m> small'
    phrase, in order of appearance."""
    out = []
    for m in re.finditer(rf'([\d,.]+) ({big}|{small})(ครึ่ง)?(?: ([\d,]+) {small})?', text_):
        value, unit, half, rest = m.groups()
        if unit == big:
            total = Fraction(value.replace(',', '')) * factor
            if half:
                total += factor // 2
            if rest:
                total += num(rest)
        else:
            total = Fraction(num(value))
        out.append(total)
    return out


def visible(key, seed):
    q = generate(key, Random(seed))
    choices = [content(c.content) for c in q.choices]
    assert len(choices) == len(set(choices)) == REGISTRY[key].max_choices
    return q, content(q.stem), choices


def single(choices, ok, answer):
    hits = [i for i, c in enumerate(choices) if ok(c)]
    assert hits == [answer], (choices, hits)


@pytest.mark.parametrize('seed', SEEDS)
def test_mixed_weight(seed):
    q, stem, choices = visible('math.mixed_weight_result_p3', seed)
    a, b = amount(stem, 'กิโลกรัม', 'กรัม', 1000)
    expected = a + b if 'รวมกัน' in stem else a - b
    single(choices, lambda c: amount(c, 'กิโลกรัม', 'กรัม', 1000) == [expected], q.answer)


@pytest.mark.parametrize('seed', SEEDS)
def test_khit_gram(seed):
    q, stem, choices = visible('math.khit_gram_total_p3', seed)
    if 'ขีด ชั่งรวม' in stem:
        khit = [num(x) for x in re.findall(r'([\d,]+) ขีด', stem)]
        grams = [num(x) for x in re.findall(r'([\d,]+) กรัม', stem)]
        expected = 100 * sum(khit) + sum(grams)       # 1 ขีด = 100 กรัม
        single(choices, lambda c: num(c.split()[0]) == expected, q.answer)
    else:
        a, b = (Fraction(x) for x in re.findall(r'([\d.]+) กิโลกรัม', stem))
        expected = (a - b) * 10                       # 1 กิโลกรัม = 10 ขีด
        single(choices, lambda c: Fraction(c.split()[0]) == expected, q.answer)


@pytest.mark.parametrize('seed', SEEDS)
def test_capacity_sum(seed):
    q, stem, choices = visible('math.mixed_capacity_sum_p3', seed)
    a, b = amount(stem, 'ลิตร', 'มิลลิลิตร', 1000)
    single(choices, lambda c: amount(c, 'ลิตร', 'มิลลิลิตร', 1000) == [a + b], q.answer)


@pytest.mark.parametrize('seed', SEEDS)
def test_capacity_top_up(seed):
    q, stem, choices = visible('math.capacity_top_up_p3', seed)
    values = amount(stem, 'ลิตร', 'มิลลิลิตร', 1000)
    expected = max(values) - min(values)
    single(choices, lambda c: amount(c, 'ลิตร', 'มิลลิลิตร', 1000) == [expected], q.answer)


@pytest.mark.parametrize('seed', SEEDS)
def test_which_larger(seed):
    q, stem, choices = visible('math.which_larger_by_how_much_p3', seed)
    m = re.match(r'(\S+?)มี\S+ ([\d,]+) \S+ (\S+?)มี\S+ ([\d,]+)', stem)
    first, x, second, y = m.group(1), num(m.group(2)), m.group(3), num(m.group(4))
    winner = first if x > y else second
    diff = abs(x - y)

    def ok(c):
        named = c.split()[0]
        return named.startswith(winner) and num(re.search(r'อยู่ ([\d,]+)', c).group(1)) == diff
    single(choices, ok, q.answer)


@pytest.mark.parametrize('seed', SEEDS)
def test_cheaper_then_total(seed):
    q, stem, choices = visible('math.cheaper_then_total_p3', seed)
    a, d = (num(x) for x in re.findall(r'([\d,]+) บาท', stem))
    b = a - d if 'ถูกกว่า' in stem else a + d
    single(choices, lambda c: num(c.split()[0]) == a + b, q.answer)


@pytest.mark.parametrize('seed', SEEDS)
def test_income_then_expense(seed):
    q, stem, choices = visible('math.income_then_expense_p3', seed)
    values = [num(x) for x in re.findall(r'([\d,]+) (?:บาท|กิโลกรัม)', stem)]
    if 'ค่าผ่อน' in stem:
        income, overtime, payment = values
        expected = income + overtime - payment
    else:
        stock, sold, made = values
        expected = stock - sold + made
    single(choices, lambda c: num(c.split()[0]) == expected, q.answer)


@pytest.mark.parametrize('seed', SEEDS)
def test_times_as_much(seed):
    q, stem, choices = visible('math.times_as_much_p3', seed)
    x, n = (num(v) for v in re.findall(r'([\d,]+) (?:บาท|เท่า)', stem))
    # Repeated addition, not the multiplication the generator uses.
    expected = sum(x for _ in range(n))
    single(choices, lambda c: num(c.split()[0]) == expected, q.answer)


def test_every_branch_is_drawn():
    seen = set()
    for seed in range(300):
        for key in KEYS:
            stem = content(generate(key, Random(seed)).stem)
            seen.add((key, 'รวมกัน' in stem, 'ครึ่ง' in stem, 'ค่าผ่อน' in stem, 'ถูกกว่า' in stem,
                      'ขีด ชั่งรวม' in stem, 'ภาชนะ' in stem, 'ขวดใบใหญ่' in stem))
    flags = {k: {s[1:] for s in seen if s[0] == k} for k in KEYS}
    assert len(flags['math.mixed_weight_result_p3']) == 2
    assert len(flags['math.khit_gram_total_p3']) == 2
    assert len(flags['math.mixed_capacity_sum_p3']) == 2
    assert len(flags['math.capacity_top_up_p3']) == 3
    assert len(flags['math.cheaper_then_total_p3']) == 2
    assert len(flags['math.income_then_expense_p3']) == 2
