"""Independent checks for TPhO 2569 theory problem 2 (electron flow in graphene)."""

from importlib import import_module
from random import Random
import re

import pytest
import sympy as sp

from otk.core import REGISTRY, generate
from otk.sets.physics.olympiad.tpho2569 import PROFILE_TEXT, number

E = 1.602e-19
M = 0.01 * 9.109e-31


def solver(n):
    return import_module(f"otk.sheets.tpho2569_physics.q{n:02}")


@pytest.mark.parametrize("n", range(9, 18))
def test_independent_solvers(n):
    m = solver(n)
    tol = getattr(m, "TOL", 1e-9)
    assert m.ANSWER == m.solve(**m.PARAMS)
    for params in [m.PARAMS, *m.VARIANTS]:
        a, b = m.solve(**params), m.check(**params)
        assert a == b if isinstance(a, int) else a == pytest.approx(b, rel=tol)


def test_boundary_value_problems_symbolically():
    y, w, n, e, field, nu, m, tau, eta = sp.symbols("y w n e E nu m tau eta", positive=True)
    # d: nu Pi'' = n e E with Pi(+-w/2) = 0; j = -(e/m) Pi.
    pi_x = sp.Function("Pi")
    flow = sp.dsolve(sp.Eq(nu * pi_x(y).diff(y, 2), n * e * field), pi_x(y),
                     ics={pi_x(-w / 2): 0, pi_x(w / 2): 0}).rhs
    current = sp.simplify(-(e / m) * flow)
    assert sp.simplify(current - n * e**2 * field * (w**2 / 4 - y**2) / (2 * nu * m)) == 0
    # f: I/w = n e^2 E w^2 / (12 nu m).
    per_width = sp.integrate(current, (y, -w / 2, w / 2)) / w
    assert sp.simplify(per_width - n * e**2 * field * w**2 / (12 * nu * m)) == 0
    # h, i: -eta T'' = j E with T = T0 at the edges; mean rises 1/12 and 1/120.
    rise = sp.Function("T")
    ohmic = sp.dsolve(sp.Eq(-eta * rise(y).diff(y, 2), n * e**2 * field**2 * tau / m), rise(y),
                      ics={rise(-w / 2): 0, rise(w / 2): 0}).rhs
    mean = sp.integrate(ohmic, (y, -w / 2, w / 2)) / w
    assert sp.simplify(mean - n * e**2 * field**2 * tau * w**2 / (12 * eta * m)) == 0
    viscous = sp.dsolve(sp.Eq(-eta * rise(y).diff(y, 2), current * field), rise(y),
                        ics={rise(-w / 2): 0, rise(w / 2): 0}).rhs
    mean = sp.integrate(viscous, (y, -w / 2, w / 2)) / w
    assert sp.simplify(mean - n * e**2 * field**2 * w**4 / (120 * nu * eta * m)) == 0


def test_source_values():
    # Official graph reading: sigma = 1.9 (kOhm)^-1 at w^2 = 0.25 um^2, nu ~ 0.3 m^2/s.
    assert solver(15).solve() == pytest.approx(0.309, rel=0.01)
    assert solver(10).solve() == 0 and solver(13).solve() == 2


def given(text, name):
    return float(re.search(re.escape(name) + r"=(-?[0-9.]+(?:×10[⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+)?)", text).group(1)
                 .replace("×10", "e").translate(str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻", "0123456789-")))


@pytest.mark.parametrize("n", (9, 11, 12, 14, 15, 16, 17))
def test_visible_stems(n):
    key = f"phys.tpho2569_q{n:02}"
    for seed in range(40):
        t = "".join(getattr(b, "text", "") for b in REGISTRY[key].build(Random(seed)).stem)
        q = generate(key, rng=Random(seed))
        answer = q.choices[q.answer].content[0].tex
        dens = given(t, "n") * 1e4
        if n == 9:
            expected = dens * E**2 * given(t, "E") * given(t, "τ") * 1e-12 / M
        elif n == 11:
            expected = dens * E**2 * given(t, "E") * given(t, "τ") * 1e-12 * given(t, "w") * 1e-6 / M * 1e6
        elif n == 12:
            w, y = given(t, "w") * 1e-6, given(t, "y") * 1e-6
            expected = dens * E**2 * given(t, "E") * (w * w / 4 - y * y) / (2 * given(t, "ν") * M)
        elif n == 14:
            w = given(t, "w") * 1e-6
            expected = dens * E**2 * given(t, "E") * w * w / (12 * given(t, "ν") * M)
        elif n == 15:
            slope = given(t, "σ") * 1e-3 / (given(t, "w²") * 1e-12)
            expected = dens * E**2 / (12 * M * slope)
        elif n == 16:
            w = given(t, "w") * 1e-6
            expected = dens * E**2 * given(t, "E") ** 2 * given(t, "τ") * 1e-12 * w * w / (12 * given(t, "η") * M)
        else:
            w = given(t, "w") * 1e-6
            expected = dens * E**2 * given(t, "E") ** 2 * w**4 / (120 * given(t, "ν") * given(t, "η") * M)
        assert answer == number(expected)


@pytest.mark.parametrize("n", (10, 13))
def test_profile_choices(n):
    key = f"phys.tpho2569_q{n:02}"
    correct = PROFILE_TEXT["uniform_against_field" if n == 10 else "parabolic_against_field"]
    for seed in range(20):
        q = generate(key, rng=Random(seed))
        texts = [c.content[0].text for c in q.choices]
        assert texts[q.answer] == correct
        assert len(set(texts)) == len(texts) == REGISTRY[key].max_choices
