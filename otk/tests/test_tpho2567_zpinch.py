"""Independent checks for all reviewed Z-pinch derivations and visible data."""

from importlib import import_module
from math import pi, sqrt
from random import Random
import re

import pytest
import sympy as sp

from otk.core import REGISTRY, generate
from otk.sets.physics.olympiad.tpho2567 import zpinch_number, zpinch_variant
from otk.sheets.tpho2567_physics._zpinch import BETA, MU0


def solver(n):
    return import_module(f"otk.sheets.tpho2567_physics.q{n:02}")


@pytest.mark.parametrize("n", range(12, 21))
def test_independent_solvers(n):
    m = solver(n)
    assert m.ANSWER == m.solve(**m.PARAMS)
    for params in [m.PARAMS, *m.VARIANTS]:
        assert m.solve(**params) == pytest.approx(m.check(**params), rel=m.TOL)


def test_source_constants_and_estimates():
    assert BETA == pytest.approx(MU0 / (2 * pi**2))
    assert solver(18).solve() == pytest.approx(5.56e7, rel=0.001)
    assert solver(19).solve() == pytest.approx(4.8838e11, rel=0.001)
    assert solver(20).solve() == pytest.approx(5.5e5, rel=0.01)
    assert solver(14).solve() * 1e-4**4 / (5e5) ** 2 == pytest.approx(BETA)


def test_boundaries_and_radius_invariance():
    assert solver(12).solve(radial=0) == 0
    assert solver(12).check(radial=0) == 0
    assert solver(16).solve(radial=1e-4) == 0
    assert solver(16).check(radial=1e-4) == 0
    assert solver(15).solve(radial=5e-5) < 0
    central = solver(16).solve(radial=0)
    assert solver(17).solve() == pytest.approx(central / 2)
    for radius in (0.03, 0.05, 0.1, 0.2, 0.5):
        assert solver(20).solve(radius_mm=radius) == solver(20).solve()
        assert solver(20).check(radius_mm=radius) == pytest.approx(solver(20).solve(), rel=1e-12)


def test_pressure_profile_symbolically():
    r, a, current, mu = sp.symbols("r a current mu", positive=True)
    pressure = mu * current**2 * (a * a - r * r) / (4 * sp.pi**2 * a**4)
    assert sp.simplify(sp.diff(pressure, r) + mu * current**2 * r / (2 * sp.pi**2 * a**4)) == 0
    mean = sp.integrate(pressure * 2 * sp.pi * r, (r, 0, a)) / (sp.pi * a * a)
    assert sp.simplify(mean - mu * current**2 / (8 * sp.pi**2 * a * a)) == 0


def read(t, name):
    return float(re.search(re.escape(name) + r"=([0-9.e+\-]+)", t).group(1))


@pytest.mark.parametrize("n", range(12, 21))
def test_visible_stems(n):
    for seed in range(100):
        d = zpinch_variant(n, Random(seed))
        t = d.prompt
        if n <= 17:
            current = read(t, "I")
            radius = read(t, "a")
        if n in (12, 13, 15, 16):
            radial = read(t, "r")
        if n == 12:
            enclosed = current * (radial / radius) ** 2
            expected = 4 * pi * 1e-7 * enclosed / (2 * pi * radial)
        elif n == 13:
            area = radial * read(t, "Δθ") * read(t, "Δr")
            cell_current = current * area / (pi * radius**2)
            field = 2e-7 * current * radial / radius**2
            expected = cell_current * read(t, "Δℓ") * field
        elif n == 14:
            density = current / (pi * radius**2)
            expected = density * (2e-7 * current / radius**2)
        elif n == 15:
            expected = -current / (pi * radius**2) * (2e-7 * current * radial / radius**2)
        elif n == 16:
            expected = 1e-7 / pi * current**2 / radius**2 * (1 - (radial / radius) ** 2)
        elif n == 17:
            expected = (1e-7 / pi * current**2 / radius**2) / 2
        elif n == 18:
            distance = read(t, "s") * 1e-15
            barrier = 1.60e-19**2 / (4 * pi * 8.85e-12 * distance)
            expected = barrier / (2 * 1.5 * 1.38e-23)
        else:
            electrons_per_m = read(t, "λe") * 100
            temperature = read(t, "T")
            radius = read(t, "a") * 0.001
            pressure = 2 * electrons_per_m * 1.38e-23 * temperature / (pi * radius**2)
            expected = (
                pressure if n == 19 else sqrt(pressure * 8 * pi * pi * radius**2 / (4 * pi * 1e-7))
            )
        assert d.answer_tex == zpinch_number(expected)
        q = generate(f"phys.tpho2567_q{n:02}", rng=Random(seed))
        assert len(q.choices) == REGISTRY[f"phys.tpho2567_q{n:02}"].max_choices


def test_halfway_rounding_is_stable():
    assert zpinch_number(562.5) == zpinch_number(562.5000000000001) == r"5.63\times10^{2}"
    assert zpinch_number(-562.5) == r"-5.63\times10^{2}"
