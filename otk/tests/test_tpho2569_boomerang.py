"""Independent checks for TPhO 2569 theory problem 3 (a simple boomerang model)."""

from importlib import import_module
from math import asin, cos, radians
from random import Random
import re

import pytest
import sympy as sp

from otk.core import REGISTRY, generate
from otk.sets.physics.olympiad.tpho2569 import DIRECTION_TEXT, number


def solver(n):
    return import_module(f"otk.sheets.tpho2569_physics.q{n:02}")


@pytest.mark.parametrize("n", range(18, 28))
def test_independent_solvers(n):
    m = solver(n)
    tol = getattr(m, "TOL", 1e-9)
    assert m.ANSWER == m.solve(**m.PARAMS)
    for params in [m.PARAMS, *m.VARIANTS]:
        a, b = m.solve(**params), m.check(**params)
        assert a == b if isinstance(a, (int, tuple)) else a == pytest.approx(b, rel=tol)


def test_official_results_symbolically():
    mass, ell, beta, rho, c, omega, v, r, theta, phi = sp.symbols(
        "M ell beta rho C omega v r theta phi", positive=True)
    s, t = sp.symbols("s t", real=True)
    # a: integrate r^2 dm over one plate and multiply by four.
    sigma = (mass / 4) / (beta * ell * ell)
    plate = sp.integrate(sp.integrate(sigma * (s**2 + t**2), (t, -beta * ell / 2, beta * ell / 2)), (s, 0, ell))
    inertia = sp.simplify(4 * plate)
    assert sp.simplify(inertia - mass * ell**2 * (beta**2 + 4) / 12) == 0
    # b: M L T^-2 = (M L^-3)^p (L T^-1)^q L^2.
    p, q = sp.symbols("p q")
    assert sp.solve([p - 1, -3 * p + q + 2 - 1, -q + 2], [p, q]) == {p: 1, q: 2}
    # e, f: sum four wings at angles theta + k pi/2.
    force, tx, ty = 0, 0, 0
    for k in range(4):
        tk = theta + k * sp.pi / 2
        strip = sp.Rational(1, 2) * c * rho * (omega * r + v * sp.cos(tk)) ** 2 * beta * ell
        force += sp.integrate(strip, (r, 0, ell))
        moment = sp.integrate(r * strip, (r, 0, ell))
        tx += moment * sp.cos(tk)
        ty -= moment * sp.sin(tk)
    assert sp.simplify(force - rho * c * beta * ell**2 * (sp.Rational(2, 3) * omega**2 * ell**2 + v**2)) == 0
    torque_x, torque_y = sp.simplify(sp.expand_trig(tx)), sp.simplify(sp.expand_trig(ty))
    assert sp.simplify(torque_y) == 0
    assert sp.simplify(sp.Abs(torque_x) - sp.Rational(2, 3) * rho * c * beta * ell**4 * omega * v) == 0
    # h, i: Omega = tau / (I omega cos phi), R = v / Omega.
    big_omega = sp.Rational(2, 3) * rho * c * beta * ell**4 * omega * v / (inertia * omega * sp.cos(phi))
    assert sp.simplify(big_omega - 8 * rho * c * beta * ell**2 * v / (mass * (beta**2 + 4) * sp.cos(phi))) == 0
    radius = sp.simplify(v / big_omega)
    assert sp.simplify(radius - mass * (beta**2 + 4) * sp.cos(phi) / (8 * rho * c * beta * ell**2)) == 0


def test_source_values():
    assert solver(19).solve() == (1, 2)
    assert solver(24).solve() == 0
    # j: a faster throw at fixed spin gives a larger orbit.
    assert solver(27).solve() > 1


def given(text, name):
    return float(re.search(re.escape(name) + r"=(-?[0-9.]+)", text).group(1))


@pytest.mark.parametrize("n", (18, 20, 21, 22, 23, 25, 26, 27))
def test_visible_stems(n):
    key = f"phys.tpho2569_q{n:02}"
    for seed in range(40):
        t = "".join(getattr(b, "text", "") for b in REGISTRY[key].build(Random(seed)).stem)
        q = generate(key, rng=Random(seed))
        answer = q.choices[q.answer].content[0].tex
        if n in (18, 25, 26, 27):
            mass, ell, beta = given(t, "M") / 1000, given(t, "ℓ") / 100, given(t, "β")
        if n == 18:
            expected = mass * ell**2 * (beta**2 + 4) / 12
        elif n == 20:
            expected = given(t, "ω") * given(t, "r") + given(t, "v") * cos(radians(given(t, "θ")))
        elif n == 21:
            v, w, ell = given(t, "v"), given(t, "ω"), given(t, "ℓ")
            expected = (v + w * ell) / (v - w * ell)
        elif n in (22, 23):
            k = given(t, "ρ") * given(t, "C_L") * given(t, "β")
            ell, w, v = given(t, "ℓ") / 100, given(t, "ω"), given(t, "v")
            expected = (k * ell**2 * (2 / 3 * w**2 * ell**2 + v**2) if n == 22
                        else 2 / 3 * k * ell**4 * w * v)
        elif n == 25:
            k = given(t, "ρ") * given(t, "C_L") * beta
            expected = 8 * k * ell**2 * given(t, "v") / (mass * (beta**2 + 4) * cos(radians(given(t, "φ"))))
        elif n == 26:
            k = given(t, "ρ") * given(t, "C_L") * beta
            expected = mass * (beta**2 + 4) * cos(radians(given(t, "φ"))) / (8 * k * ell**2)
        else:
            k = given(t, "ρ") * given(t, "C_L") * beta * ell**2
            w = given(t, "ω")
            v1, v2 = (float(x) for x in re.search(r"เพิ่มจาก ([0-9.]+) m/s เป็น ([0-9.]+) m/s", t).groups())

            def tilt(v):
                return cos(asin(mass * 9.8 / (k * (2 / 3 * w**2 * ell**2 + v**2))))

            expected = tilt(v2) / tilt(v1)
        assert answer == number(expected)


def test_text_choices():
    for seed in range(20):
        q = generate("phys.tpho2569_q24", rng=Random(seed))
        texts = [c.content[0].text for c in q.choices]
        assert texts[q.answer] == DIRECTION_TEXT["L_normal_torque_along_v"]
        assert len(set(texts)) == 4
        q = generate("phys.tpho2569_q19", rng=Random(seed))
        assert len({c.content[0].tex for c in q.choices}) == 4
