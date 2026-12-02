"""Independent source, spectrum, density and visible-stem checks."""

from importlib import import_module
from math import pi, sqrt
from random import Random
import re

import pytest
import sympy as sp

from otk.core import REGISTRY, generate
from otk.sets.physics.olympiad.tpho2566 import quantum_variant, optical_number


def module(n):
    return import_module(f"otk.sheets.tpho2566_physics.q{n:02}")


@pytest.mark.parametrize("n", range(22, 35))
def test_solver_variants(n):
    m = module(n)
    assert m.ANSWER == m.solve(**m.PARAMS)
    for params in [m.PARAMS, *m.VARIANTS]:
        assert m.solve(**params) == pytest.approx(m.check(**params), rel=m.TOL, abs=1e-300)


def test_source_values_and_spin_states():
    assert module(22).solve() == pytest.approx(7.18e12, rel=0.001)
    assert module(23).solve() == pytest.approx(1.15e-4, rel=0.001)
    assert module(28).solve() == pytest.approx(6.60e-9, rel=0.002)
    assert module(32).solve() == pytest.approx(5.02e12, rel=0.001)
    assert module(29).solve() == 0
    for count in range(1, 25):
        occupied = [(j, s) for j in range(1, count + 1) for s in ("up", "down")][:count]
        assert len(occupied) == len(set(occupied)) == count
        assert module(26).solve(count) == occupied[-1][0]
        assert module(27).solve(count=count) == pytest.approx(
            module(25).solve(mode=occupied[-1][0]), rel=1e-12
        )
    assert [(2 / j, s) for j in (1, 2) for s in ("up", "down")] == [
        (2.0, "up"),
        (2.0, "down"),
        (1.0, "up"),
        (1.0, "down"),
    ]


def test_strict_resolution_boundary():
    width = module(28).solve()
    gap = lambda a: 3 * 6.626e-34**2 / (8 * 9.11e-31 * a * a)
    thermal = 1.38e-23 * 300
    assert gap(width) == pytest.approx(thermal, rel=1e-12)
    assert gap(width * 0.999) > thermal
    assert gap(width * 1.001) < thermal


def test_graphene_root_and_capacitance_symbolically():
    y, cg, e, h, v = sp.symbols("y cg e h v", positive=True)
    n = sp.symbols("n", positive=True)
    ef = h * v * sp.sqrt(sp.pi * n)
    assert (
        sp.simplify(e**2 / sp.diff(ef, n) - 2 * e**2 * sp.sqrt(n) / (h * v * sp.sqrt(sp.pi))) == 0
    )
    voltage = (e**2 * n / cg + ef) / e
    assert sp.simplify(sp.diff(voltage, n) / e - 1 / cg - sp.diff(ef, n) / e**2) == 0


def test_small_voltage_root_and_density_order():
    cg = 3.9 * 8.854e-12 / 300e-9
    for voltage in (1e-12, 1e-8, 0.001, 0.01, 0.1):
        n = module(32).solve(voltage=voltage)
        assert n > 0
        assert n < cg * voltage / 1.602e-19
        energy = 1.602e-19**2 * n / cg + 1.055e-34 * 1.15e6 * sqrt(pi * n)
        assert energy == pytest.approx(1.602e-19 * voltage, rel=1e-12)
    assert module(32).solve(voltage=0) == 0


def read(t, name):
    return float(re.search(re.escape(name) + r"=([+\-0-9.e]+)", t).group(1))


@pytest.mark.parametrize("number", range(22, 35))
def test_visible_stems(number):
    for seed in range(100):
        d = quantum_variant(number, Random(seed))
        t = d.prompt
        if number in (22, 23, 30, 31, 32, 34):
            cg = read(t, "εr") * 8.854e-12 / read(t, "d")
        if number == 22:
            expected = cg * read(t, "V") / 1.602e-19
        elif number == 23:
            expected = cg
        elif number == 24:
            expected = 2 * read(t, "a") / read(t, "j")
        elif number == 25:
            momentum = 6.626e-34 / (2 * read(t, "a") / read(t, "j"))
            expected = momentum**2 / (2 * 9.11e-31)
        elif number in (26, 27):
            count = int(read(t, "N"))
            highest = len(range(0, count, 2))
            expected = (
                highest
                if number == 26
                else 6.626e-34**2 * highest**2 / (8 * 9.11e-31 * read(t, "a") ** 2)
            )
        elif number == 28:
            expected = sqrt(3 * 6.626e-34**2 / (8 * 9.11e-31 * 1.38e-23 * read(t, "T")))
        elif number == 29:
            expected = -1.602e-19 * read(t, "φ")
        elif number == 30:
            expected = 1.602e-19**2 * read(t, "n") / cg
        elif number == 31:
            expected = (1.055e-34 * 1.15e6 * sqrt(pi) * cg / (2 * 1.602e-19**2)) ** 2
        elif number in (32, 34):
            # Independent high-precision quadratic root from the displayed inputs.
            e = sp.Float("1.602e-19", 40)
            hb = sp.Float("1.055e-34", 40)
            cap = sp.Float(str(cg), 40)
            voltage = sp.Float(str(read(t, "V")), 40)
            b = hb * sp.Float("1.15e6", 40) * sp.sqrt(sp.pi)
            a = e**2 / cap
            y = (-b + sp.sqrt(b * b + 4 * a * e * voltage)) / (2 * a)
            ng = float(y * y)
            expected = ng if number == 32 else float(cap * voltage / e) / ng
        else:
            n = read(t, "n")
            expected = 1.602e-19**2 / (1.055e-34 * 1.15e6 * sqrt(pi) / (2 * sqrt(n)))
        assert d.answer_tex == (str(expected) if number == 26 else optical_number(expected))
        q = generate(f"phys.tpho2566_q{number:02}", rng=Random(seed))
        assert len(q.choices) == REGISTRY[f"phys.tpho2566_q{number:02}"].max_choices
