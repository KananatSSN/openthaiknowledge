"""Independent checks for TPhO 2569 theory problem 1 (finite-time heat engines)."""

from importlib import import_module
from math import log, sqrt
from random import Random
import re

import pytest
import sympy as sp

from otk.core import REGISTRY, generate
from otk.sets.physics.olympiad.tpho2569 import number

R = 8.314


def solver(n):
    return import_module(f"otk.sheets.tpho2569_physics.q{n:02}")


@pytest.mark.parametrize("n", range(1, 9))
def test_independent_solvers(n):
    m = solver(n)
    assert m.ANSWER == m.solve(**m.PARAMS)
    for params in [m.PARAMS, *m.VARIANTS]:
        assert m.solve(**params) == pytest.approx(m.check(**params), rel=m.TOL)


def test_official_results_symbolically():
    th, tc, va, vb, a, v, al, be, g = sp.symbols("T_H T_C V_a V_b A v alpha beta gamma", positive=True)
    # b, c: isothermal heat and cycle work for one mole.
    q_hot = sp.integrate(sp.Symbol("R") * th / sp.Symbol("V"), (sp.Symbol("V"), va, vb))
    assert sp.simplify(q_hot - sp.Symbol("R") * th * sp.log(vb / va)) == 0
    # e: with V_c = beta^(3/2) alpha V_a, W/tau = p_a A v f(alpha, beta).
    p_a = sp.Symbol("R") * th / va
    work = sp.Symbol("R") * (th - th / be) * sp.log(al)
    tau = 2 * (be ** sp.Rational(3, 2) * al * va - va) / (a * v)
    f = (1 - 1 / be) * sp.log(al) / (2 * (be ** sp.Rational(3, 2) * al - 1))
    assert sp.simplify(work / tau - p_a * a * v * f) == 0
    # f: for alpha >> 1, the optimum of (1-1/beta)/beta^k is beta = (k+1)/k = gamma.
    k = 1 / (g - 1)
    shape = (1 - 1 / be) * be ** (-k)
    assert sp.simplify(sp.diff(shape, be).subs(be, g)) == 0
    assert sp.solve(sp.diff(shape.subs(g, sp.Rational(5, 3)), be), be) == [sp.Rational(5, 3)]
    # g, h: endoreversible power and its maximum.
    eta, e = sp.symbols("eta eta_p", positive=True)
    t1 = sp.solve(sp.Eq((1 - e) * sp.Symbol("t") - (1 - eta) * th, (1 - e) * (th - sp.Symbol("t"))), sp.Symbol("t"))[0]
    power = e * (th - t1) / 2  # k = 1
    assert sp.simplify(power - th * e * (eta - e) / (4 * (1 - e))) == 0
    best = sp.solve(sp.diff(e * (eta - e) / (1 - e), e), e)
    assert any(sp.simplify(b - (1 - sp.sqrt(1 - eta))) == 0 for b in best)


def test_source_values():
    assert solver(6).solve() == pytest.approx(2 / 5)
    assert solver(8).solve() == pytest.approx(1 - 1 / sqrt(2))
    assert solver(1).solve() == pytest.approx(500.0)


def stem(key, seed):
    q = REGISTRY[key].build(Random(seed))
    return "".join(getattr(b, "text", "") for b in q.stem)


def given(text, name):
    return float(re.search(re.escape(name) + r"=(-?[0-9.]+)", text).group(1))


@pytest.mark.parametrize("n", range(1, 9))
def test_visible_stems(n):
    key = f"phys.tpho2569_q{n:02}"
    for seed in range(40):
        t = stem(key, seed)
        q = generate(key, rng=Random(seed))
        answer = q.choices[q.answer].content[0].tex
        if n == 1:
            hot_c, cold_c = (float(x) for x in re.search(r"ระหว่างแหล่งความร้อน (-?[0-9.]+) °C และ (-?[0-9.]+) °C", t).groups())
            expected = given(t, "Q_H") * (1 - (cold_c + 273) / (hot_c + 273))
        elif n == 2:
            expected = R * given(t, "T_H") * log(given(t, "V_b/V_a"))
        elif n == 3:
            expected = R * (given(t, "T_H") - given(t, "T_C")) * log(given(t, "V_b/V_a"))
        elif n == 4:
            expected = 2 * (given(t, "V_c") - given(t, "V_a")) / (given(t, "A") * given(t, "v̄"))
        elif n == 5:
            beta = {"3/2": 1.5, "5/3": 5 / 3}.get(re.search(r"β=T_H/T_C=([0-9./]+)", t).group(1))
            beta = beta or float(re.search(r"β=T_H/T_C=([0-9.]+)", t).group(1))
            alpha = given(t, "α=V_b/V_a")
            f = (1 - 1 / beta) * log(alpha) / (2 * (beta**1.5 * alpha - 1))
            expected = given(t, "p_a") * 1e3 * given(t, "A") * 1e-4 * given(t, "v̄") * f
        elif n == 6:
            num, den = re.search(r"γ=(\d+)/(\d+)", t).groups()
            expected = 1 - int(den) / int(num)
        elif n == 7:
            th, tc, ep = given(t, "T_H"), given(t, "T_C"), given(t, "η′")
            expected = given(t, "k") * th * ep * ((1 - tc / th) - ep) / (4 * (1 - ep))
        else:
            expected = 1 - sqrt(given(t, "T_C") / given(t, "T_H"))
        assert answer == number(expected)
        assert len({str(c.content) for c in q.choices}) == len(q.choices) == REGISTRY[key].max_choices
