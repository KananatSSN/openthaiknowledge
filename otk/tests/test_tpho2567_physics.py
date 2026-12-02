"""Independent piston-model checks and reconstruction from visible givens."""

from importlib import import_module
from math import exp, log, pi, sqrt
from random import Random
import re

import pytest
import sympy as sp

from otk.core import REGISTRY, generate
from otk.sets.physics.olympiad.tpho2567 import number, variant


def solver(n):
    return import_module(f"otk.sheets.tpho2567_physics.q{n:02}")


@pytest.mark.parametrize("n", range(1, 12))
def test_independent_solvers(n):
    m = solver(n)
    assert m.ANSWER == m.solve(**m.PARAMS)
    for params in [m.PARAMS, *m.VARIANTS]:
        assert m.solve(**params) == pytest.approx(m.check(**params), rel=m.TOL)


def test_source_relations():
    thermal = 1e20 * 1.38e-23 * 300
    assert solver(1).solve() == pytest.approx(thermal / 0.2)
    assert solver(2).solve() == pytest.approx(thermal * log(2))
    assert 0.5 * 0.1 * solver(3).solve() ** 2 == pytest.approx(solver(2).solve())
    b = solver(4).solve()
    omega = solver(5).solve()
    assert omega**2 * b == pytest.approx(9.8)
    assert solver(11).solve() == b
    assert solver(6).solve() == 496
    assert solver(7).solve() == pytest.approx(4.65e-26 * (500 + 496))
    baseline = thermal * log(2)
    eta = (1 - solver(8).solve() / baseline) / sqrt(0.0001)
    assert eta == pytest.approx(8 / 3 * sqrt(log(2) / pi))
    assert solver(9).solve() / sqrt(0.0001) == pytest.approx(sqrt(2 / pi))
    assert solver(10).solve() == pytest.approx(0.01 / exp(1))


def test_dynamic_work_integral_symbolically():
    z, r, limit = sp.symbols("z r limit", positive=True)
    integral = sp.integrate(2 * z * (1 - 4 / sp.sqrt(sp.pi) * sp.sqrt(r) * z), (z, 0, limit))
    expected = limit**2 * (1 - sp.Rational(8, 3) / sp.sqrt(sp.pi) * sp.sqrt(r) * limit)
    assert sp.simplify(integral - expected) == 0


def test_reflection_sign_and_approximation_domain():
    assert solver(6).solve(incident=10, piston=4) == 2
    assert solver(6).solve(incident=10, piston=5) == 0
    # Negative result denotes failure of a leftward-speed interpretation.
    assert solver(6).solve(incident=10, piston=6) < 0
    for ratio in (0, 1e-5, 1e-4, 9e-4):
        work = solver(8).solve(mass_ratio=ratio)
        assert 0 < work <= solver(2).solve()


def read(t, name):
    return float(re.search(re.escape(name) + r"=([0-9.e+\-]+)", t).group(1))


@pytest.mark.parametrize("n", range(1, 12))
def test_visible_stems(n):
    for seed in range(100):
        d = variant(n, Random(seed))
        t = d.prompt
        if n in (1, 2, 3, 4, 5, 8, 11):
            thermal = read(t, "N") * 1.38e-23 * read(t, "T")
        if n == 1:
            expected = thermal / read(t, "x")
        elif n == 2:
            expected = thermal * log(read(t, "x") / read(t, "a"))
        elif n == 3:
            expected = sqrt(2 * thermal / read(t, "M") * log(read(t, "x") / read(t, "a")))
        elif n in (4, 11):
            expected = thermal / (read(t, "M") * 9.8)
        elif n == 5:
            expected = sqrt(read(t, "M") * 9.8**2 / thermal)
        elif n == 6:
            assert read(t, "u") > 2 * read(t, "v")
            expected = read(t, "u") - 2 * read(t, "v")
        elif n == 7:
            expected = read(t, "m") * (read(t, "u") + (read(t, "u") - 2 * read(t, "v")))
        elif n == 8:
            ratio = float(re.search(r"r=Mgas/M=([0-9.e+\-]+)", t).group(1))
            expansion = read(t, "λ")
            # Direct integrand in z=log(x/a), separately integrate the powers.
            expected = thermal * (
                log(expansion) - 4 / sqrt(pi) * sqrt(ratio) * 2 / 3 * log(expansion) ** 1.5
            )
            assert 4 / sqrt(pi) * sqrt(ratio * log(expansion)) < 0.1
        elif n == 9:
            ratio = float(re.search(r"r=Mgas/M=([0-9.e+\-]+)", t).group(1))
            expected = sqrt(8 * ratio / pi) / 2
        else:
            expected = read(t, "A₀") / exp(read(t, "γ") * read(t, "ω") * read(t, "t"))
        assert d.answer_tex == number(expected)
        q = generate(f"phys.tpho2567_q{n:02}", rng=Random(seed))
        assert len(q.choices) == REGISTRY[f"phys.tpho2567_q{n:02}"].max_choices
