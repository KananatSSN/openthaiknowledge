"""Independent checks for POSN 2562 chemistry written questions 67–75."""

from importlib import import_module
from random import Random
import re

import pytest
import sympy as sp

from otk.core import REGISTRY, generate
from otk.sets.chemistry.olympiad.posn2562 import _sig3

def solver(n):
    return import_module(f"otk.sheets.posn2562_chemistry.q{n}")


@pytest.mark.parametrize("n", range(67, 76))
def test_independent_solvers(n):
    m = solver(n)
    tol = getattr(m, "TOL", 1e-9)
    assert m.ANSWER == m.solve(**m.PARAMS)
    for params in [m.PARAMS, *m.VARIANTS]:
        a, b = m.solve(**params), m.check(**params)
        assert a == b if isinstance(a, int) else a == pytest.approx(b, rel=tol)


def test_source_answers():
    assert solver(67).solve() == pytest.approx(9.00 * 6.02e23)
    assert solver(68).solve() == 0
    assert solver(69).solve() == pytest.approx(168.0)
    assert solver(71).solve() == pytest.approx(100 / 7)
    assert solver(72).solve() == pytest.approx(58.0)
    assert solver(73).solve() == pytest.approx(22.0)
    assert solver(74).solve() == pytest.approx(0.250)
    assert solver(75).solve() == 2  # (C4H6NO2)2 = C8H12N2O4


def test_symbolic_relations():
    x, z = sp.symbols("x z", positive=True)
    zx = sp.solve(sp.Eq(2 * x / (2 * x + z), sp.Rational(2, 5)), z)[0] / x
    assert sp.simplify(zx) == 3
    assert sp.simplify(1 / (1 + 2 * zx)) == sp.Rational(1, 7)
    # q75: M = mass*1000/(solvent * dT/Kb) = 200 = 2 * 100.
    molar = sp.Rational(400, 100) * 1000 / (10 * (sp.Rational(8094, 100) - sp.Rational(785, 10)) / sp.Rational(122, 100))
    assert molar == 200


def stem_and_answer(key, seed):
    q = REGISTRY[key].build(Random(seed))
    stem = "".join(getattr(b, "text", "") for b in q.stem)
    answer = "".join(getattr(b, "text", "") for b in q.correct)
    return stem, answer


@pytest.mark.parametrize("n", range(67, 76))
def test_visible_stems(n):
    key = f"chem.posn2562_q{n}"
    for seed in range(60):
        t, answer = stem_and_answer(key, seed)
        if n == 67:
            mol = float(re.search(r"CH₄ ([0-9.]+) mol", t).group(1))
            per = 3 if "CHCl₃" in t else 2
            assert answer == _sig3(mol * per * 6.02e23)
        elif n == 68:
            assert answer.startswith("ไอออนบวก A–D: NO⁺, NO₂⁺ | ไอออนลบ D–E: ClO") and "Cl⁻" not in answer
        elif n == 69:
            mass = float(re.search(r"NaN₃ ([0-9.]+) g", t).group(1))
            assert answer == _sig3(mass / 65 * 1.5 * 22.4)
        elif n == 70:
            m, v, temp, pr = (float(x) for x in re.search(
                r"([0-9.]+) g .*?ปริมาตร ([0-9.]+) cm³ ที่ ([0-9.]+) K มีความดัน ([0-9.]+) atm", t).groups())
            assert answer == _sig3(m * 0.0821 * temp / (pr * v / 1000))
        elif n == 71:
            pct = float(re.search(r"X₂Z เท่ากับ ([0-9.]+)", t).group(1))
            assert answer == _sig3(100 / (1 + 4 * (100 - pct) / pct))
        elif n == 72:
            metal, y1, y2, target = (float(x) for x in re.search(
                r"X = ([0-9.]+).*?ร้อยละ ([0-9.]+).*?ร้อยละ ([0-9.]+).*?X ([0-9.]+) g", t).groups())
            assert answer == _sig3(target / metal / (y1 / 100 * y2 / 100) * (metal + 32))
        elif n == 73:
            sample, nitrate = (float(x) for x in re.search(
                r"ตัวอย่าง ([0-9.]+) g.*?ไนเทรต ([0-9.]+) g", t).groups())
            moles = nitrate / (2 * 85 + 2 * 101)
            assert answer == _sig3((sample - moles * (62 + 94)) / sample * 100)
        elif n == 74:
            c1, v1, c2, v2 = (float(x) for x in re.search(
                r"NH₄Cl ([0-9.]+) mol/dm³ ([0-9.]+) cm³ กับ FeCl₃ ([0-9.]+) mol/dm³ ([0-9.]+) cm³", t).groups())
            assert answer == _sig3((c1 * v1 + 3 * c2 * v2) / (v1 + v2))
        else:
            mass, solvent, boiling = (float(x) for x in re.search(
                r"ละลาย ([0-9.]+) g ในเอทานอล ([0-9.]+) g ได้สารละลายจุดเดือด ([0-9.]+)", t).groups())
            multiple = round(mass / ((boiling - 78.5) / 1.22 * solvent / 1000) / 100)
            assert answer == ("C₄H₆NO₂", "C₈H₁₂N₂O₄", "C₁₂H₁₈N₃O₆", "C₁₆H₂₄N₄O₈")[multiple - 1]
        q = generate(key, rng=Random(seed))
        assert len(q.choices) == REGISTRY[key].max_choices
        assert len({str(c) for c in q.choices}) == len(q.choices)
