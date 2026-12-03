"""math.triangle_kind_statement_p6: exactly one choice has the truth the question asks for.

Checked by a route independent of the set's angle enumeration: triangles given by their
squared side lengths p ≤ q ≤ r (whole numbers, so equilateral (1, 1, 1) and right
isosceles (1, 1, 2) are both there), the kind by angle from the law of cosines
(p + q against r), the kind by side from equal lengths, all in exact integers."""

from __future__ import annotations

import re
from random import Random

import pytest

from otk.core.registry import REGISTRY

KEY = "math.triangle_kind_statement_p6"
KINDS = "ด้านเท่า|หน้าจั่ว|ด้านไม่เท่า|มุมแหลม|มุมฉาก|มุมป้าน"


def _triangles(exactly_two: bool, top: int = 30) -> list[set[str]]:
    out = []
    for p in range(1, top):
        for q in range(p, top):
            for r in range(q, top):
                # Non-degenerate: 16·area² = 4pq − (p + q − r)² > 0.
                if 4 * p * q - (p + q - r) ** 2 <= 0:
                    continue
                kinds = {"มุมแหลม" if p + q > r else "มุมฉาก" if p + q == r else "มุมป้าน"}
                equal = (p == q) + (q == r)
                if equal == 2:
                    kinds |= {"ด้านเท่า"} | (set() if exactly_two else {"หน้าจั่ว"})
                else:
                    kinds.add("หน้าจั่ว" if equal else "ด้านไม่เท่า")
                out.append(kinds)
    return out


RULES = (_triangles(False), _triangles(True))


def _truth(sentence: str) -> bool:
    none = re.fullmatch(f"ไม่มีรูปสามเหลี่ยม({KINDS})ที่เป็นรูปสามเหลี่ยม({KINDS})", sentence)
    if none:
        quantifier, first, second = "none", *none.groups()
    else:
        match = re.fullmatch(f"รูปสามเหลี่ยม({KINDS})(ทุกรูป|บางรูป)เป็นรูปสามเหลี่ยม({KINDS})", sentence)
        assert match, sentence
        first, word, second = match.groups()
        quantifier = "all" if word == "ทุกรูป" else "some"
    truths = set()
    for triangles in RULES:
        hits = [second in k for k in triangles if first in k]
        truths.add({"all": all(hits), "some": any(hits), "none": not any(hits)}[quantifier])
    assert len(truths) == 1, f"depends on the isosceles convention: {sentence}"
    return truths.pop()


@pytest.mark.parametrize("seed", range(60))
def test_exactly_one_choice_answers_the_question(seed):
    q = REGISTRY[KEY].generate(Random(seed))
    ask = q.stem[0].text
    want = {"ข้อใดถูกต้อง": True, "ข้อใดไม่ถูกต้อง": False}[ask]
    truths = [_truth(c.content[0].text) for c in q.choices]
    assert len(q.choices) == 4 and len({c.content[0].text for c in q.choices}) == 4
    assert truths.count(want) == 1 and truths[q.answer] == want


def test_the_papers_wrong_key_is_a_false_statement():
    # 4871 ข้อ 4: the printed key said every acute triangle is equilateral.
    assert _truth("รูปสามเหลี่ยมมุมแหลมทุกรูปเป็นรูปสามเหลี่ยมด้านเท่า") is False
    assert _truth("รูปสามเหลี่ยมมุมแหลมบางรูปเป็นรูปสามเหลี่ยมด้านเท่า") is True
