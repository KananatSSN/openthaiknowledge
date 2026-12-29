"""The three sets added for the ม.6 O-NET papers of 2551–2553: skew, random experiments, steps of a statistical decision."""
from __future__ import annotations

import random
import re

import pytest

from otk.core import generate

SEEDS = range(80)


def _q(key, seed):
    q = generate(f"math.{key}", rng=random.Random(seed))
    texts = [c.content[0].text for c in q.choices]
    assert len(set(texts)) == len(texts)
    return "".join(getattr(b, "text", "") for b in q.stem), texts, texts[q.answer]


@pytest.mark.parametrize("seed", SEEDS)
def test_skew_side_is_the_side_the_mean_is_pulled_to(seed):
    stem, _, right = _q("skew_from_averages_m6", seed)
    numbers = [int(v) for v in re.findall(r"\d+", stem)]
    if numbers:
        mean, median, mode = numbers
        assert (mean - mode) * (median - mode) >= 0 and abs(mean - mode) >= abs(median - mode)
        assert right == ("เบ้ทางขวา" if mean > mode else "เบ้ทางซ้าย" if mean < mode else "สมมาตร")
    else:
        # an actual data set of the asked shape has its averages in the keyed order
        data = {"ขวา": [1, 1, 1, 2, 2, 3, 9], "ซ้าย": [1, 7, 8, 8, 9, 9, 9], "สมมาตร": [1, 2, 2, 3, 3, 3, 4, 4, 5]}
        d = next(v for k, v in data.items() if k in stem)
        values = {"ค่าเฉลี่ยเลขคณิต": sum(d) / len(d), "มัธยฐาน": sorted(d)[len(d) // 2], "ฐานนิยม": max(d, key=d.count)}
        parts = re.split(" ([<=]) ", right)
        pairs = zip(parts[::2], parts[1::2], parts[2::2])
        assert all(values[a] < values[b] if op == "<" else values[a] == values[b] for a, op, b in pairs)


@pytest.mark.parametrize("seed", SEEDS)
def test_random_experiment_and_its_results(seed):
    stem, texts, right = _q("random_experiment_m4", seed)
    if "ปริภูมิตัวอย่าง" in stem:
        n = int(re.search(r"\d+", stem)[0])
        totals = {0}
        for _ in range(n):
            totals |= {t + 1 for t in totals}
        assert {int(v) for v in re.findall(r"\d+", right)} == totals
    else:
        chancy = [bool(re.search("ลูกเต๋า|เหรียญ|ไม่มอง|สลาก|วงล้อ|ไพ่", t)) for t in texts]
        assert chancy.count(True) == 1 and texts[chancy.index(True)] == right


@pytest.mark.parametrize("seed", SEEDS)
def test_statistics_steps_follow_one_another(seed):
    stem, texts, right = _q("statistics_steps_m6", seed)
    order = ["กำหนดปัญหา", "เลือกวิธีเก็บ", "ลงมือเก็บ", "วิเคราะห์", "นำผล"]
    place = next(i for i, w in enumerate(order) if right.startswith(w))
    done = re.search("“(.+?)”", stem)
    assert place == (0 if done is None else 1 + next(i for i, w in enumerate(order) if done[1].startswith(w)))
    if done:
        assert done[1] not in texts
