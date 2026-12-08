"""Independent checks for the reviewed TPhO 2567 rolling-friction laboratory."""

from importlib import import_module
from math import asin, degrees, radians, sin, sqrt, tan
from random import Random
import re

import numpy as np
import pytest

from otk.core import REGISTRY, generate
from otk.sets.physics.olympiad.tpho2567 import lab_variant, zpinch_number


def solver(n):
    return import_module(f"otk.sheets.tpho2567_physics.q{n:02}")


@pytest.mark.parametrize("n", range(34, 45))
def test_independent_solvers(n):
    m = solver(n)
    assert m.ANSWER == m.solve(**m.PARAMS)
    for params in [m.PARAMS, *m.VARIANTS]:
        assert m.solve(**params) == pytest.approx(m.check(**params), rel=m.TOL)


def test_official_tables_reproduce_the_marking_scheme():
    # Part 1: hand-drawn slope 4.51 -> eps1 1.17; least squares gives 4.48 -> 1.18.
    assert solver(35).solve() == pytest.approx(1.17, abs=0.02)
    assert solver(36).solve() == pytest.approx(1.11, abs=0.005)
    # Part 2, first row: dt = 0.032 s and da = 0.0013 m/s^2 as printed.
    assert solver(37).solve() == pytest.approx(0.032, abs=0.0005)
    assert solver(38).solve() == pytest.approx(0.0013, abs=0.00005)
    # Hand-drawn eps2 1.68 and d/R 0.0097; least squares gives 1.72 and 0.0094.
    assert solver(39).solve() == pytest.approx(1.68, abs=0.05)
    assert solver(40).solve() == pytest.approx(0.0097, abs=0.0005)
    k = 1.47 / sqrt(1.47**2 - 2.5**2 / 4)
    assert k == pytest.approx(1.90, abs=0.005)
    # Printed extreme slopes 3.966 and 3.281 -> eps2 1.47 and 1.98 -> +-0.26 (printed 0.3).
    assert solver(41).solve() == pytest.approx(0.257, abs=0.001)
    # Part 3: hand-drawn slope 0.833 cm -> C 0.666; least squares 0.849 -> 0.679.
    assert solver(43).solve() == pytest.approx(0.67, abs=0.015)
    # Theory value C = 1/sqrt(2) on the source's beta = 2 theta geometry.
    for angle in (1.0, 3.0, 5.0):
        x = solver(44).check(angle_deg=angle, radius_cm=1.25)
        assert x * tan(radians(angle)) / 1.25 == pytest.approx(1 / sqrt(2), rel=1e-9)


def numbers(text):
    return [float(v) for v in re.findall(r"-?[0-9]+(?:\.[0-9]+)?", text)]


def read(t, name):
    return float(re.search(re.escape(name) + r"=([0-9.]+)", t).group(1))


def table(t):
    body = t.split("= ", 1)[1].split(" ใช้", 1)[0] if "ข้อมูล" in t else ""
    return [tuple(float(v) for v in re.split(r"[:–]", row)) for row in body.split("; ")]


def three_times(t):
    return [float(v) for v in re.search(r"ได้ ([0-9., ]+) s", t).group(1).split(", ")]


@pytest.mark.parametrize("n", range(34, 45))
def test_visible_stems(n):
    for seed in range(100):
        d = lab_variant(n, Random(seed))
        t = d.prompt.split("ข้อมูลสังเคราะห์จากการทดลองรางคู่ ")[-1]
        if n == 34:
            s = read(t, "s") / 100
            expected = 2 * s / np.mean(three_times(t)) ** 2
        elif n in (35, 39, 40):
            rows = table(t)
            s = read(t, "s") / 100
            x = [sin(radians(a)) if n == 35 else radians(a) for a, _ in rows]
            y = [2 * s / time**2 for _, time in rows]
            slope, intercept = np.polyfit(x, y, 1)
            if n == 40:
                r, spacing = read(t, "R"), read(t, "L")
                expected = -intercept / slope * sqrt(r * r - spacing * spacing / 4) / r
            else:
                expected = 9.78 / slope - 1
        elif n == 36:
            r, spacing = read(t, "R"), read(t, "L")
            expected = 0.4 * r * r / (r * r - spacing * spacing / 4)
        elif n in (37, 38):
            times = three_times(t)
            dt = np.std(times, ddof=1) / sqrt(3)
            if n == 37:
                expected = dt
            else:
                s, ds = (float(v) for v in re.search(r"s=([0-9.]+)±([0-9.]+) cm", t).groups())
                a = 2 * s / 100 / np.mean(times) ** 2
                expected = a * (ds / s + 2 * dt / np.mean(times))
        elif n == 41:
            steep, shallow = (float(v) for v in re.findall(r"ความชัน ([0-9.]+) m/s²", t))
            expected = (9.78 / shallow - 9.78 / steep) / 2
        elif n == 42:
            expected = degrees(2 * asin(read(t, "Δy") / (2 * read(t, "ℓ"))))
        elif n == 43:
            rows = table(t)
            x = [1 / tan(radians(a)) for a, _, _ in rows]
            y = [(lo + hi) / 2 for _, lo, hi in rows]
            expected = np.polyfit(x, y, 1)[0] / read(t, "R")
        else:
            expected = read(t, "R") / (sqrt(2) * tan(radians(read(t, "θ"))))
        assert d.answer_tex == zpinch_number(float(expected)), (n, seed)
        q = generate(f"phys.tpho2567_q{n:02}", rng=Random(seed))
        assert len(q.choices) == REGISTRY[f"phys.tpho2567_q{n:02}"].max_choices


def test_synthetic_data_recover_their_hidden_parameters():
    # With no timing noise, the fits return the epsilon and d/R that made the data.
    from otk.sets.physics.olympiad.tpho2567 import _rolling_times

    class Quiet:
        def choice(self, options):
            return 0.0 if 0.0 in options else options[0]

    angles = (2.0, 3.0, 4.0, 5.0, 6.0)
    k = 1.47 / sqrt(1.47**2 - 2.5**2 / 4)
    times = _rolling_times(Quiet(), angles, 60.0, 1.7, offset=k * 0.01)
    assert solver(39).solve(angles_deg=angles, times=times) == pytest.approx(1.7, abs=0.05)
    assert solver(40).solve(angles_deg=angles, times=times) == pytest.approx(0.01, abs=0.001)
