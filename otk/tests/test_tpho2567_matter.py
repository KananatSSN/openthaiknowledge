"""Independent checks for the reviewed TPhO 2567 properties-of-matter wave."""

from importlib import import_module
from math import pi, sqrt
from random import Random
import re

import pytest
import sympy as sp

from otk.core import REGISTRY, generate
from otk.sets.physics.olympiad.tpho2567 import matter_variant, zpinch_number


def solver(n):
    return import_module(f"otk.sheets.tpho2567_physics.q{n:02}")


@pytest.mark.parametrize("n", range(21, 34))
def test_independent_solvers(n):
    m = solver(n)
    assert m.ANSWER == m.solve(**m.PARAMS)
    for params in [m.PARAMS, *m.VARIANTS]:
        assert m.solve(**params) == pytest.approx(m.check(**params), rel=m.TOL)


def test_source_values():
    # Official solution: eta=2pi, Ps=2.3e12 Pa, rho=0.4A^(2/5) g/cm3,
    # beta=0.0072, H=16 km, H_M/H_E=2.1.
    assert solver(24).solve() == pytest.approx(2 * pi)
    assert solver(25).solve() == pytest.approx(13.6, rel=0.01)
    assert solver(23).solve() == pytest.approx(0.529, rel=0.01)
    assert solver(26).solve() == pytest.approx(2.35e12, rel=0.01)
    assert solver(28).solve(mass_number=1) == pytest.approx(0.418, rel=0.01)
    assert solver(29).solve() == pytest.approx(0.0072, rel=0.01)
    assert solver(30).solve() == pytest.approx(16, rel=0.01)
    assert solver(31).solve() == pytest.approx(15.9, rel=0.01)
    assert solver(33).solve() == pytest.approx(2.1, rel=0.01)
    # At r=a0 with eta=2pi the virial split holds: Ek=-E, U=2E.
    kinetic = solver(21).solve(radius_ang=0.5309603764258523)
    total = solver(22).solve(radius_ang=0.5309603764258523)
    assert kinetic == pytest.approx(-total, rel=1e-9)
    assert solver(25).solve(charge=3) == pytest.approx(9 * solver(25).solve())


def test_derivation_symbolically():
    h, m, e, eps, r, eta, v = sp.symbols("h m e epsilon r eta V", positive=True)
    energy = h**2 / (2 * m * eta**2 * r**2) - e**2 / (4 * sp.pi * eps * r)
    rmin = sp.solve(sp.diff(energy, r), r)[0]
    assert sp.solve(sp.Eq(rmin, eps * h**2 / (sp.pi * m * e**2)), eta) == [2 * sp.pi]
    rydberg = -energy.subs({eta: 2 * sp.pi, r: eps * h**2 / (sp.pi * m * e**2)})
    assert sp.simplify(rydberg - m * e**4 / (8 * eps**2 * h**2)) == 0
    kinetic = (h**2 / (8 * sp.pi**2 * m * r**2)).subs(r, (3 * v / (4 * sp.pi)) ** sp.Rational(1, 3))
    pressure = (-sp.diff(kinetic, v)).subs(v, 4 * sp.pi * r**3 / 3)
    assert sp.simplify(pressure - h**2 / (16 * sp.pi**3 * m * r**5)) == 0
    # H = beta Ry/(A mp g) with beta Ry = L A mp reduces to L/g.
    latent, mass_number, mp, g = sp.symbols("L A m_p g", positive=True)
    assert sp.simplify(latent * mass_number * mp / (mass_number * mp * g) - latent / g) == 0


def read(t, name):
    return float(re.search(re.escape(name) + r"=([0-9.e+\-]+)", t).group(1))


ME, MP, E, EPS0, G, H, EV = 9.11e-31, 1.67e-27, 1.60e-19, 8.85e-12, 6.67e-11, 6.63e-34, 1.602e-19


@pytest.mark.parametrize("n", range(21, 34))
def test_visible_stems(n):
    for seed in range(100):
        d = matter_variant(n, Random(seed))
        t = d.prompt
        if n in (21, 22, 23):
            eta = 2 * pi if "η=2π" in t else read(t, "η")
        if n in (21, 22, 26):
            r = read(t, "r") * 1e-10
        if n == 21:
            expected = (H / (eta * r)) ** 2 / (2 * ME) / EV
        elif n == 22:
            expected = ((H / (eta * r)) ** 2 / (2 * ME) - E**2 / (4 * pi * EPS0 * r)) / EV
        elif n == 23:
            expected = 4 * pi * EPS0 * H**2 / (eta**2 * ME * E**2) * 1e10
        elif n == 24:
            k = float(re.search(r"เท่ากับ ([0-9.]+) เท่า", t).group(1))
            expected = sqrt(4 * pi * pi / k)
        elif n == 25:
            z = read(t, "Z")
            expected = z * z * ME * E**4 / (8 * EPS0**2 * H**2) / EV
        elif n == 26:
            expected = H**2 / (16 * pi**3 * ME * r**5)
        elif n in (27, 28):
            a = read(t, "A")
            f = read(t, "f") if n == 27 else 1.5 * a**0.2
            expected = a * MP / (2 * f * 0.529e-10) ** 3
            if n == 28:
                expected /= 1000
        elif n == 29:
            latent = float(re.search(r"([0-9.]+) kJ/kg", t).group(1)) * 1000
            expected = latent * read(t, "A") * MP / (13.6 * EV)
        elif n == 30:
            expected = read(t, "β") * 13.6 * EV / (read(t, "A") * MP * read(t, "g")) / 1000
        elif n == 31:
            latent = float(re.search(r"([0-9.]+) kJ/kg", t).group(1)) * 1000
            expected = latent / read(t, "g") / 1000
        elif n == 32:
            beta, f, total, a = read(t, "β"), read(t, "f"), read(t, "N"), read(t, "A")
            mass = total * MP
            radius = (6 * total / (pi * a)) ** (1 / 3) * f * 0.529e-10
            gravity = G * mass / radius**2
            height = beta * E**2 / (8 * pi * EPS0 * 0.529e-10) / (a * MP * gravity)
            expected = height / 0.529e-10
        else:
            p, q = (float(x) for x in re.findall(r"มีมวล ([0-9.e+]+) kg", t))
            expected = (p / q) ** (1 / 3)
        assert d.answer_tex == zpinch_number(expected), (n, seed)
        q = generate(f"phys.tpho2567_q{n:02}", rng=Random(seed))
        assert len(q.choices) == REGISTRY[f"phys.tpho2567_q{n:02}"].max_choices
