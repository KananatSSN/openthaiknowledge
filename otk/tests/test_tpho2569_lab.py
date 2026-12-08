"""Independent checks for the TPhO 2569 semiconductor-device laboratory."""

from importlib import import_module
from random import Random
import re

import numpy as np
import pytest
import sympy as sp

from otk.core import REGISTRY, generate
from otk.sets.physics.olympiad.tpho2569 import number


def solver(n):
    return import_module(f"otk.sheets.tpho2569_physics.q{n:02}")


@pytest.mark.parametrize("n", range(28, 38))
def test_independent_solvers(n):
    m = solver(n)
    tol = getattr(m, "TOL", 1e-9)
    assert m.ANSWER == m.solve(**m.PARAMS)
    for params in [m.PARAMS, *m.VARIANTS]:
        assert m.solve(**params) == pytest.approx(m.check(**params), rel=tol)


def test_linearisations_symbolically():
    vg, vp, r0, idss, q, k, t, n, i_s, v = sp.symbols("V_GS V_P R_0 I_DSS q k T n I_s V", real=True)
    # (3.1): 1/R_DS is linear in V_GS with slope -1/(R0 VP) and intercept 1/R0.
    conductance = sp.expand(1 / (r0 / (1 - vg / vp)))
    slope, intercept = sp.Poly(conductance, vg).all_coeffs()
    assert sp.simplify(1 / intercept - r0) == 0 and sp.simplify(-intercept / slope - vp) == 0
    # (3.2): sqrt(I_DS) = sqrt(I_DSS)(1 - V_GS/V_P) for V_P < V_GS <= 0.
    root = sp.sqrt(idss) * (1 - vg / vp)
    slope, intercept = sp.Poly(sp.expand(root), vg).all_coeffs()
    assert sp.simplify(intercept**2 - idss) == 0 and sp.simplify(-intercept / slope - vp) == 0
    # (2.1) with the exponential dominant: d ln I / dV = q/(n k T).
    assert sp.simplify(sp.diff(sp.log(i_s * sp.exp(q * v / (n * k * t))), v) - q / (n * k * t)) == 0


def test_source_values():
    # Meter example printed in the paper: +-0.9 mV.
    assert round(solver(28).solve(), 1) == 0.9
    assert solver(29).solve() == pytest.approx(1.64)
    assert round(solver(30).solve(), 1) == 1.1
    assert round(solver(31).solve(), 1) == 0.7
    assert solver(32).solve() == pytest.approx(40.2, abs=0.1)
    assert solver(33).solve() == pytest.approx(61.7, abs=0.1)
    assert solver(34).solve() == pytest.approx(-1.55, abs=0.01)
    assert solver(35).solve() == pytest.approx(60.9, abs=0.1)
    assert solver(36).solve() == pytest.approx(18.4, abs=0.1)
    assert solver(37).solve() == pytest.approx(-1.82, abs=0.01)


def given(text, name):
    return float(re.search(re.escape(name) + r"=(-?[0-9.]+)", text).group(1))


def series(text, label):
    found = re.search(re.escape(label) + r" = ([-0-9., ]+?)(?: และ| ตามลำดับ| ใช้| จงหา)", text).group(1)
    return np.array([float(x) for x in found.split(",")])


@pytest.mark.parametrize("n", range(28, 38))
def test_visible_stems(n):
    key = f"phys.tpho2569_q{n:02}"
    for seed in range(40):
        t = "".join(getattr(b, "text", "") for b in REGISTRY[key].build(Random(seed)).stem)
        q = generate(key, rng=Random(seed))
        answer = q.choices[q.answer].content[0].tex
        if n == 28:
            resolution = {"200 mV": 0.1, "2000 mV": 1.0, "20.00 V": 10.0}[re.search(r"ช่วงวัด (\S+ m?V)", t).group(1)]
            percent, digits = (float(x) for x in re.search(r"±\(([0-9.]+)% \+ ([0-9]+)\)", t).groups())
            shown, unit = re.search(r"แสดง ([0-9.]+) (mV|V)", t).groups()
            reading = float(shown) * (1000 if unit == "V" else 1)
            expected = reading * percent / 100 + digits * resolution
        elif n == 29:
            i = int(re.search(r"แพดถัดจาก R_([0-9]+)", t).group(1))
            expected = given(t, "ΔV_AB") * (20 - i) / 20
        elif n == 30:
            slope = np.polyfit(series(t, "V_d (mV)") / 1000, np.log(series(t, "I (mA)")), 1)[0]
            expected = 1.602e-19 / (1.381e-23 * 298.2 * slope)
        elif n == 31:
            v_r, dv_r = (float(x) for x in re.search(r"V_R=([0-9.]+)±([0-9.]+)", t).groups())
            r, dr = (float(x) for x in re.search(r"R_z=([0-9.]+)±([0-9.]+)", t).groups())
            expected = v_r / r * 1000 * (dv_r / v_r + dr / r)
        elif n == 32:
            r_z = given(t, "R_z")
            vd, vr = series(t, "|V_d| (mV)"), series(t, "V_R คร่อม R_z (mV)")
            top = np.argsort(vd)[-2:]
            expected = np.ptp(vd[top]) / np.ptp(vr[top] / r_z)
        elif n == 33:
            expected = np.polyfit(series(t, "V_R (mV)") / given(t, "R_j"), series(t, "V_DS (mV)"), 1)[0]
        elif n in (34, 35):
            slope, intercept = np.polyfit(series(t, "V_GS (mV)") / 1000, 1 / series(t, "R_DS (Ω)"), 1)
            expected = -intercept / slope if n == 34 else 1 / intercept
        else:
            slope, intercept = np.polyfit(series(t, "V_GS (mV)") / 1000, np.sqrt(series(t, "V_R (mV)") / 10), 1)
            expected = intercept**2 if n == 36 else -intercept / slope
        assert answer == number(expected), (seed, t)


def test_readings_are_marked_synthetic():
    for n in (30, 32, 33, 34, 35, 36, 37):
        t = "".join(getattr(b, "text", "") for b in REGISTRY[f"phys.tpho2569_q{n}"].build(Random(1)).stem)
        assert t.startswith("ข้อมูลสังเคราะห์")
