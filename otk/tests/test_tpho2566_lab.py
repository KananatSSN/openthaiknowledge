"""Laboratory source fixtures, independent fits and visible-data checks."""

from importlib import import_module
from math import pi, sqrt
from random import Random
import re

import numpy as np
import pytest

from otk.core import REGISTRY, generate
from otk.sets.physics.olympiad.tpho2566 import lab_variant, optical_number


def module(number):
    return import_module(f"otk.sheets.tpho2566_physics.q{number:02}")


@pytest.mark.parametrize("number", range(35, 49))
def test_independent_solvers(number):
    m = module(number)
    assert m.ANSWER == m.solve(**m.PARAMS)
    for params in [m.PARAMS, *m.VARIANTS]:
        assert m.solve(**params) == pytest.approx(m.check(**params), rel=m.TOL)


def test_source_readings_and_graph_conventions():
    expected = {
        35: 0.624137931,
        36: 0.05,
        37: 1.529275358,
        38: 13.1045281,
        39: 0.51459102,
        40: 0.96875,
        41: 0.1240234375,
        42: 39.373352,
        43: 10.72669634,
        44: 17.72269526,
        45: 19.80096515,
        47: 0.40782804,
    }
    for n, value in expected.items():
        assert module(n).solve() == pytest.approx(value, rel=1e-7)
    assert abs(module(37).solve() - 1.55) < 0.15
    assert abs(module(43).solve() - 10.7) < 0.05
    assert abs(module(44).solve() - 17.7) < 0.05
    for active, folded, times, expected in [
        (28, 0, (7.71, 7.8), 0.408),
        (25, 3, (7.75, 7.79), 0.394),
        (19, 9, (7.57, 7.63), 0.377),
        (14, 14, (7.08, 7.14), 0.371),
        (10, 18, (6.36, 6.42), 0.371),
    ]:
        assert module(47).solve(active=active, folded=folded, times=times) == pytest.approx(
            expected, abs=0.001
        )


def test_continuous_spring_limits_and_monotonicity():
    values = [module(48).solve(ratio=r) for r in (0, 0.1, 0.5, 1, 2, 5, 50)]
    assert values[0] == pytest.approx(4 / pi**2)
    assert all(a > b > 1 / 3 for a, b in zip(values, values[1:]))
    assert values[-1] == pytest.approx(1 / 3, rel=0.002)


def read(t, name):
    return float(re.search(re.escape(name) + r"=([+\-0-9.e]+)", t).group(1))


def fit(x, y):
    return np.linalg.lstsq(np.column_stack([x, np.ones(len(x))]), y, rcond=None)[0]


@pytest.mark.parametrize("number", range(35, 49))
def test_visible_synthetic_stems(number):
    for seed in range(60):
        d = lab_variant(number, Random(seed))
        t = d.prompt
        assert "ข้อมูลสมมติ" in t
        if number == 35:
            expected = read(t, "m") / read(t, "N")
        elif number == 36:
            expected = float(re.search(r"±([0-9.]+)", t).group(1)) / read(t, "N")
        elif number == 37:
            data = re.search(r"เป็น (.*?) ใช้", t).group(1)
            rows = [[float(v) for v in row.split(":")] for row in data.split("; ")]
            expected = fit([n for n, y in rows], [y / n for n, y in rows])[1]
        elif number in (38, 39):
            mass = read(t, "m₁")
            b = read(t, "b")
            nominal = mass * 9.78 / (2 * b)
            if number == 38:
                expected = nominal
            else:
                low, high = map(
                    float, re.search(r"ช่วงความชันคือ \[([0-9.]+),([0-9.]+)\]", t).groups()
                )
                expected = max(
                    abs(mass * 9.78 / (2 * low) - nominal), abs(mass * 9.78 / (2 * high) - nominal)
                )
        elif number == 40:
            expected = read(t, "L₀") / read(t, "LT")
        elif number == 41:
            a, da = map(float, re.search(r"L₀=([0-9.]+)±([0-9.]+)", t).groups())
            b, db = map(float, re.search(r"LT=([0-9.]+)±([0-9.]+)", t).groups())
            expected = da / b + a * db / b**2
        elif number == 42:
            times = list(map(float, re.search(r"t\(s\)=([0-9.,]+)", t).group(1).split(",")))
            expected = (2 * pi * read(t, "N") / np.mean(times)) ** 2
        elif number in (43, 44):
            data = re.search(r"เป็น (.*?) ใช้ค่าเฉลี่ย", t).group(1)
            x = []
            y = []
            for row in data.split("; "):
                length, timings = row.split(":")
                x.append(1 / float(length))
                y.append((20 * pi / np.mean(list(map(float, timings.split("/"))))) ** 2)
            result = fit(x, y)
            expected = result[0 if number == 43 else 1]
        elif number == 45:
            data = re.search(r"เป็น (.*?) โดย", t).group(1)
            values = []
            for row in data.split("; "):
                length, period = map(float, row.split(":"))
                omega1 = sqrt(read(t, "g") / length)
                omega2 = omega1 + 2 * pi / period
                values.append(omega2**2 - omega1**2)
            expected = np.mean(values)
        elif number == 46:
            expected = (read(t, "N") - read(t, "n")) / read(t, "n")
        elif number == 47:
            active = read(t, "n")
            folded = read(t, "n′")
            times = tuple(map(float, re.search(r"รอบได้ ([0-9.]+),([0-9.]+)", t).groups()))
            period = np.mean(times) / 10
            expected = ((13.1 / active) * (period / (2 * pi)) ** 2 - folded * 0.62414e-3) / (
                active * 0.62414e-3
            )
        else:
            ratio = float(re.search(r"r=m′/m=([0-9.]+)", t).group(1))
            expected = module(48).check(ratio=ratio)
            # Finite element discretization is approximate, compare unrounded values.
            mantissa, exponent = re.match(r"([0-9.]+)\\times10\^\{(-?\d+)\}", d.answer_tex).groups()
            assert float(mantissa) * 10 ** int(exponent) == pytest.approx(expected, rel=0.002)
            continue
        # The answer is rounded from the generator's own fit; this one is
        # numpy's. They agree except on an exact half (seed 54 of item 37 is
        # 1.435), where BLAS libraries round the last bit either way, so a
        # nudge of 1e-12 accepts either side of a tie and nothing else.
        assert d.answer_tex in {optical_number(expected * (1 + k * 1e-12)) for k in (-1, 0, 1)}
        q = generate(f"phys.tpho2566_q{number:02}", rng=Random(seed))
        assert len(q.choices) == REGISTRY[f"phys.tpho2566_q{number:02}"].max_choices
