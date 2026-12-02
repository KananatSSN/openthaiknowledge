"""Independent check for the Primary 4 train-timetable set adapted from the
Salesian ป.4 concept final 4504 (2/2563), items 7-10.

The test parses the table printed in the stem back into a grid, answers the
question from the grid, and checks that exactly that choice is keyed.
"""
from random import Random
import re

import pytest

from otk.core import generate

SEEDS = range(300)


def content(blocks):
    return ' '.join(getattr(b, 'text', getattr(b, 'tex', '')) for b in blocks)


def grid(stem):
    head, body = re.match(r'ตารางเวลาเดินรถไฟ \(สถานี \| (.*?)\): (.*?) \(เครื่องหมาย', stem).groups()
    trains = head.split(' | ')
    table = {}
    for row in body.split(' ; '):
        station, *cells = row.split(' | ')
        for train, cell in zip(trains, cells):
            table[train, station] = None if cell == '-' else cell
    stations = [row.split(' | ')[0] for row in body.split(' ; ')]
    return trains, stations, table


def minutes(cell):
    h, m = re.match(r'(\d\d)\.(\d\d)', cell).groups()
    return int(h) * 60 + int(m)


@pytest.mark.parametrize('seed', SEEDS)
def test_train_timetable(seed):
    q = generate('math.train_timetable_p4', Random(seed))
    stem = content(q.stem)
    choices = [content(c.content) for c in q.choices]
    assert len(set(choices)) == 4
    trains, stations, table = grid(stem)
    question = stem.split('นั้น) ')[1]
    if m := re.match(r'รถไฟขบวน(.+)ออกจากสถานี(.+)เวลาใด', question):
        expected = table[m.group(1), m.group(2)]
    elif m := re.match(r'รถไฟขบวนใดจอดสถานี(.+)', question):
        stopping = [t for t in trains if table[t, m.group(1)] is not None]
        assert len(stopping) == 1
        expected = stopping[0]
    else:
        last = stations[-1]
        arrivals = sorted((minutes(table[t, last]), t) for t in trains)
        assert arrivals[0][0] < arrivals[1][0]
        expected = arrivals[0][1]
    assert [i for i, c in enumerate(choices) if c == expected] == [q.answer]


def test_every_question_kind_is_drawn():
    kinds = set()
    for seed in range(60):
        question = content(generate('math.train_timetable_p4', Random(seed)).stem).split('นั้น) ')[1]
        kinds.add('ออกจาก' in question and 1 or 'จอดสถานี' in question and 2 or 3)
    assert kinds == {1, 2, 3}
