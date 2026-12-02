"""Source conventions, independent optics checks and visible-stem validation."""

from importlib import import_module
from math import pi, sin, sqrt
from random import Random
import re

import pytest
import sympy as sp

from otk.core import REGISTRY, generate
from otk.sets.physics.olympiad.tpho2566 import faraday_variant, optical_number


def module(number):
    return import_module(f"otk.sheets.tpho2566_physics.q{number:02}")


@pytest.mark.parametrize("number", range(10, 22))
def test_independent_solvers(number):
    m = module(number)
    assert m.ANSWER == m.solve(**m.PARAMS)
    for params in [m.PARAMS, *m.VARIANTS]:
        assert m.solve(**params) == pytest.approx(m.check(**params), rel=m.TOL)


def test_source_quarter_period_directions():
    for fraction, left, right in [(0, 0, 0), (0.25, -4, 4), (0.5, 0, 0), (0.75, 4, -4)]:
        assert module(10).solve(amplitude=4, fraction=fraction) == pytest.approx(left, abs=1e-12)
        assert module(14).solve(amplitude=4, fraction=fraction) == pytest.approx(right, abs=1e-12)


def test_index_reciprocity_and_rotation_sign():
    left, right = module(13), module(15)
    for strength in (2e20, 4e20, 8e20):
        for field in (-2e20, 0, 2e20):
            assert left.solve(strength=strength, magnetic=field) == right.solve(
                strength=strength, magnetic=-field
            )
    rotation = module(17)
    assert rotation.solve(left=1.5, right=1.5) == 0
    assert rotation.solve(left=1.4, right=1.6) == pytest.approx(-rotation.solve())


def test_symbolic_index_expansion():
    b, A, D = sp.symbols("b A D", positive=True)
    nl = sp.sqrt(1 + A / (D - b))
    nr = sp.sqrt(1 + A / (D + b))
    assert sp.simplify(sp.diff(nl - nr, b).subs(b, 0) - A / (D**2 * sp.sqrt(1 + A / D))) == 0


def test_source_glass_rounding_and_rotation():
    # Independently evaluate the source formula without adopting its rounded 7.41.
    lam = 510e-9
    omega = 2 * pi * 3e8 / lam
    n = sqrt(1 + 1.265 / (1 - (96.65 / 510) ** 2))
    expected = 0.788 * 1.75882e11 / (6e8) * (n - 1 / n) / ((1.950e16 / omega) ** 2 - 1)
    assert module(20).solve() == pytest.approx(expected, rel=1e-12)
    assert module(20).solve() == pytest.approx(7.41, rel=0.003)
    assert module(21).solve() == pytest.approx(0.21242410254475272)


def read(text, name):
    return float(re.search(re.escape(name) + r"=([+\-0-9.e]+)", text).group(1))


@pytest.mark.parametrize("number", range(10, 22))
def test_visible_stems(number):
    for seed in range(100):
        draw = faraday_variant(number, Random(seed))
        t = draw.prompt
        if number in (10, 14):
            amplitude = read(t, "E₀")
            phase = 2 * pi * read(t, "t/T") / 12
            expected = amplitude * sin(phase) * (-1 if number == 10 else 1)
        elif number == 11:
            expected = (
                -(read(t, "ω₀") ** 2) * read(t, "x")
                - read(t, "e/m") * read(t, "Ex")
                - read(t, "e/m") * read(t, "Bz") * read(t, "vy")
                - read(t, "b/m") * read(t, "vx")
            )
        elif number == 12:
            expected = -read(t, "e/m") * read(t, "B₀")
        elif number in (13, 15):
            A = float(re.search(r"A=Ne²/\(mε₀\)=([0-9.e+]+)", t).group(1))
            D = float(re.search(r"Δ=ω₀²−ω²=([0-9.e+]+)", t).group(1))
            b = float(re.search(r"b=eB₀ω/m=([0-9.e+]+)", t).group(1))
            expected = sqrt(1 + A / (D + (-1 if number == 13 else 1) * b))
        elif number == 16:
            expected = float(re.search(r"Ex=([0-9.]+)cos", t).group(1)) / 2
        elif number in (17, 18):
            kl = 2 * pi * read(t, "nL") / read(t, "λ")
            kr = 2 * pi * read(t, "nR") / read(t, "λ")
            expected = (kl - kr) * read(t, "ℓ") / 2 if number == 17 else (kl + kr) / 2
        elif number == 19:
            expected = read(t, "e/m") / read(t, "c") / 2
        elif number == 20:
            lam = float(re.search(r"โดย λ=([0-9.]+)", t).group(1))
            gamma = read(t, "γ")
            omega = 2 * pi * 3e8 / (lam * 1e-9)
            n = sqrt(1 + 1.265 / (1 - (96.65 / lam) ** 2))
            expected = gamma * 1.75882e11 / (6e8) * (n - 1 / n) / ((1.950e16 / omega) ** 2 - 1)
        else:
            expected = read(t, "V") * read(t, "ℓ") * read(t, "B") * 180 / pi
        assert draw.answer_tex == optical_number(expected, 4 if number in (13, 15) else 2)
        question = generate(f"phys.tpho2566_q{number:02}", rng=Random(seed))
        assert len(question.choices) == REGISTRY[f"phys.tpho2566_q{number:02}"].max_choices
