"""First TPhO 2566 wave: independent mechanics and visible-number checks."""

from importlib import import_module
from math import pi, sqrt
from random import Random
import re

import pytest
import sympy as sp

from otk.core import REGISTRY, generate
from otk.sets.physics.olympiad.tpho2566 import scientific, variant


@pytest.mark.parametrize("number", range(1, 10))
def test_solver_variants(number):
    module = import_module(f"otk.sheets.tpho2566_physics.q{number:02}")
    assert module.ANSWER == module.solve(**module.PARAMS)
    for params in [module.PARAMS, *module.VARIANTS]:
        assert module.solve(**params) == pytest.approx(module.check(**params), rel=module.TOL)


def test_symbolic_contact_integrals():
    r, a, E, h, R = sp.symbols("r a E h R", positive=True)
    pressure = sp.sqrt(2) * E * h / (sp.pi * a) * sp.sqrt(1 - r * r / (a * a))
    force = sp.integrate(pressure * 2 * sp.pi * r, (r, 0, a)).subs(a, sp.sqrt(2 * R * h))
    assert sp.simplify(force - 4 * E * sp.sqrt(R) * h ** sp.Rational(3, 2) / 3) == 0
    energy = sp.integrate(force, (h, 0, h))
    assert sp.simplify(energy - 8 * E * sp.sqrt(R) * h ** sp.Rational(5, 2) / 15) == 0


def reading(prompt, name):
    return float(re.search(re.escape(name) + r"=([0-9.e+\-]+)", prompt).group(1))


@pytest.mark.parametrize("number", range(1, 10))
def test_visible_constants_and_choices(number):
    # Re-derive from the displayed constants, without invoking the solver.
    for seed in range(100):
        draw = variant(number, Random(seed))
        text = draw.prompt
        if number in (1, 2, 3, 4, 7, 9):
            R = reading(text, "R")
        if number in (1, 2, 3, 7, 9):
            h = reading(text, "h")
        if number in (2, 3, 6):
            E = reading(text, "E")
        if number in (4, 5, 6):
            u = reading(text, "u")
        if number in (4, 6):
            c = reading(text, "c")
        if number == 1:
            expected = sqrt(2 * R * h)
        elif number == 2:
            # Integral of the normalized pressure profile is 1/3.
            a = sqrt(2 * R * h)
            expected = 2 * sqrt(2) * E * h * a / 3
        elif number == 3:
            expected = (4 * E * sqrt(R) / 3) * h**2.5 / 2.5
        elif number == 4:
            mass = 4 * pi * R**3 / 3  # choose rho=1, E=c²
            expected = (0.5 * mass * u * u / (8 * c * c * sqrt(R) / 15)) ** 0.4
        elif number == 5:
            expected = 2 * reading(text, "hₘ") / u * 1.47
        elif number == 6:
            # Choose R=rho=1: E/c² is the density for the stated E.
            rho = E / c**2
            hmax = (0.5 * (4 * pi * rho / 3) * u * u / (8 * E / 15)) ** 0.4
            expected = E * sqrt(hmax) / pi
        elif number == 7:
            expected = R * (1 - (2 * h / R) / 6)
        elif number == 8:
            expected = reading(text, "W") / (1 + (1 - reading(text, "η")))
        else:
            eta, e = reading(text, "η"), reading(text, "e")
            front = 1 / (2 - eta)
            rear = 1 - front
            expected = (front - rear) * e / (R - h)
        assert draw.answer_tex == scientific(expected, 4 if number == 7 else 2)
        q = generate(f"phys.tpho2566_q{number:02}", rng=Random(seed))
        assert len(q.choices) == REGISTRY[f"phys.tpho2566_q{number:02}"].max_choices
