"""Neurons, channel gates, spikes under drugs, two nerve chains and messengers on their receptors.

Drawn with the illustration kit from ``otk.sets._support.gateway_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.gateway_diagrams import DRUGS, MOMENTS, NEURONS

from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

NERVE, NERVE_EDGE, SHEATH = "#f0c860", "#7a5a10", "#cfe0f0"


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


def _fibre(c, points, wide, tone=NERVE, edge=NERVE_EDGE):
    c.line(points, wide + 5, edge)
    c.line(points, wide, tone)


def _endings(c, x, y, turn, tone=NERVE, edge=NERVE_EDGE):
    for t in (-38, 0, 38):
        tip = place([(34, 0)], x, y, turn + t)[0]
        _fibre(c, [(x, y), tip], 4, tone, edge)
        c.solid(ellipse(*tip, 8, 8), tone, depth=3, width=2.2, edge=edge)


# ---- Q33: neurons ----------------------------------------------------------------------------------------
def make_count_the_arms_of_a_neuron(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f6f8fc")
    arm = "#7ab0d8"
    arm_edge = "#1c4a70"
    for part, (px, py) in zip(spec.parts, corners):
        _, dendrites, stalk = NEURONS[part]

        def axon(points):
            _fibre(c, points, 8)
            for k in range(6, len(points) - 8, 10):
                c.line(points[k:k + 8], 24, "#6a8aa8")
                c.line(points[k:k + 8], 18, SHEATH)
        if part in ("many", "few"):
            x, y = px + 196, py + 206
            axon(smooth([(x + 40, y), (x + 140, y + 4), (x + 240, y - 4), (x + 316, y)]))
            _endings(c, x + 316, y, 0)
            for k in range(dendrites):
                t = math.radians(38 + (284 / (dendrites - 1)) * k)
                far = 146 if part == "many" else 138
                fy = 0.98
                tip = (x + far * math.cos(t), y + far * fy * math.sin(t))
                mid = (x + far * 0.6 * math.cos(t + 0.07), y + far * 0.6 * fy * math.sin(t + 0.07))
                _fibre(c, smooth([(x + 30 * math.cos(t), y + 30 * math.sin(t)), mid, tip]), 8 if part == "few" else 7, arm, arm_edge)
            c.solid(ellipse(x, y, 50, 48), arm, depth=12, shadow=2, width=3.2, edge=arm_edge)
            c.solid(ellipse(x, y, 19, 18), "#4a5a9a", depth=6, width=2.2, edge="#1c2450")
        elif part == "two":
            x, y = px + 290, py + 206
            _fibre(c, smooth([(x - 30, y), (x - 110, y - 6), (x - 176, y)]), 9, arm, arm_edge)
            for t in (-46, 0, 46):
                tip = place([(46, 0)], x - 176, y, 180 + t)[0]
                _fibre(c, [(x - 176, y), tip], 5, arm, arm_edge)
            axon(smooth([(x + 30, y), (x + 100, y + 4), (x + 170, y - 2), (x + 226, y)]))
            _endings(c, x + 226, y, 0)
            c.solid(ellipse(x, y, 54, 40), arm, depth=12, shadow=2, width=3.2, edge=arm_edge)
            c.solid(ellipse(x, y, 19, 17), "#4a5a9a", depth=6, width=2.2, edge="#1c2450")
        else:
            x, y = px + 300, py + 130
            _fibre(c, [(x, y + 20), (x, y + 122)], 9)
            axon(smooth([(x, y + 122), (x + 90, y + 126), (x + 180, y + 120), (x + 214, y + 122)]))
            axon(smooth([(x, y + 122), (x - 90, y + 126), (x - 164, y + 120), (x - 190, y + 122)]))
            _endings(c, x + 214, y + 122, 0)
            for t in (-46, 0, 46):
                tip = place([(44, 0)], x - 190, y + 122, 180 + t)[0]
                _fibre(c, [(x - 190, y + 122), tip], 5, arm, arm_edge)
            c.solid(ellipse(x, y, 50, 48), arm, depth=12, shadow=2, width=3.2, edge=arm_edge)
            c.solid(ellipse(x, y, 19, 18), "#4a5a9a", depth=6, width=2.2, edge="#1c2450")
    _fibre(c, [(300, 857), (360, 857)], 7, arm, arm_edge)
    c.text(446, 857, "dendrite", 25)
    _fibre(c, [(660, 857), (740, 857)], 7)
    c.line([(674, 857), (694, 857)], 22, SHEATH)
    c.line([(706, 857), (726, 857)], 22, SHEATH)
    c.text(800, 857, "axon", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q34: gates ---------------------------------------------------------------------------------------------
def make_gates_at_four_moments(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#e8f2f9")
    sodium, potassium = "#e07a3a", "#4a9a6a"
    for part, (px, py) in zip(spec.parts, corners):
        na, k_gate, volts = MOMENTS[part]
        low = sorted(((a, b) for a, b in rounded(px + 2, py + 2, px + 574, py + 389, 23) if b > py + 250), key=lambda p: -math.atan2(p[1] - py - 250, p[0] - px - 288))
        c.shape([(px + 2, py + 226), *low, (px + 574, py + 226)], "#fdeee2", depth=0)
        for n in range(26):
            x = px + 16 + 22 * n
            for y, s in ((py + 182, 1), (py + 250, -1)):
                for off in (-4, 4):
                    c.line([(x + off, y + 8 * s), (x + off, y + 30 * s)], 2.6, "#c8a878")
                c.solid(ellipse(x, y, 9.5, 9.5), "#e8b878", depth=3, width=1.6, edge="#8a5a28")
        for x, tone, state in ((px + 170, sodium, na), (px + 350, potassium, k_gate)):
            wide = 0 if state in ("shut",) else 15
            for s in (-1, 1):
                c.solid(smooth([(x + s * (wide + 2), py + 166), (x + s * (wide + 34), py + 164), (x + s * (wide + 42), py + 216), (x + s * (wide + 34), py + 268), (x + s * (wide + 2), py + 266), (x + s * (wide + (2 if state != "open" else 5)), py + 216)], True), tone, depth=9, shadow=2, width=3, edge=_dark(tone))
            if state == "plugged":
                c.line(smooth([(x + 44, py + 262), (x + 50, py + 304), (x + 20, py + 300), (x, py + 276)]), 5, _dark(tone))
                c.solid(ellipse(x, py + 268, 19, 19), mix(tone, "#ffffff", 0.2), depth=6, width=2.8, edge=_dark(tone))
            if state == "open":
                y0, y1 = (py + 132, py + 322) if tone == sodium else (py + 322, py + 128)
                c.arrow([(x, y0), (x, y1)], 7, _dark(tone), 25)
        for n in range(9):
            x = px + 92 + 25 * n
            c.solid(ellipse(x, py + 116 + 22 * (n % 2), 8, 8), sodium, depth=3, width=1.8, edge=_dark(sodium))
        for n in range(9):
            x = px + 252 + 25 * n
            c.solid(ellipse(x, py + 328 + 22 * (n % 2), 8, 8), potassium, depth=3, width=1.8, edge=_dark(potassium))
        c.solid(rounded(px + 416, py + 56, px + 556, py + 108, 12), "#1c2a3a", depth=4, shadow=2, width=3, edge="#0a121c")
        c.text(px + 486, py + 82, f"{volts:+d} mV".replace("-", "\u2212"), 26, "#8af0b0")
        c.text(px + 176, py + 48, "outside", 22)
        c.text(px + 96, py + 356, "inside", 22)
    c.solid(ellipse(150, 857, 11, 11), sodium, depth=4, width=2, edge=_dark(sodium))
    c.text(200, 857, "Na+", 25)
    c.solid(ellipse(330, 857, 11, 11), potassium, depth=4, width=2, edge=_dark(potassium))
    c.text(372, 857, "K+", 25)
    c.solid(rounded(500, 841, 540, 873, 9), sodium, depth=5, width=2.6, edge=_dark(sodium))
    c.text(638, 857, "Na+ channel", 25)
    c.solid(rounded(810, 841, 850, 873, 9), potassium, depth=5, width=2.6, edge=_dark(potassium))
    c.text(940, 857, "K+ channel", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q35: spikes under drugs ------------------------------------------------------------------------------------
def make_spikes_under_four_drugs(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fbfcfd")

    def spike(peak, lowest, lasts, at):
        """Voltage points of a spike set off at 1 ms."""
        if not lasts:
            return smooth([(0, -70), (0.8, -70), (1.1, -58), (1.4, peak), (1.8, -62), (2.4, -69), (3.2, -70), (6, -70)])
        up = [(0, -70), (0.8, -70), (1.05, -58), (1.25, (peak - 55) / 2), (1.42, peak)]
        end = 1.42 + lasts
        fall = [(1.42 + lasts * 0.5, (peak + lowest) / 2 + (18 if lasts > 1 else 0)), (end, lowest + 1)]
        if lasts > 1:
            fall = [(1.7, peak - 1), (2.2, peak - 8), *fall]
        tail = [(end + 0.5, lowest), (end + 1.3, (lowest - 70) / 2), (min(end + 2.0, 5.9), -70), (6, -70)]
        return smooth(up + fall + tail)
    for part, (px, py) in zip(spec.parts, corners):
        x0, x1 = px + 112, px + 540

        def spot(t, v):
            return x0 + (x1 - x0) * t / 6, py + 210 - 1.3 * (v + 20)
        for v in (40, 0, -70, -100):
            a, b = spot(0, v)
            c.line([(a, b), (x1, b)], 1.8, "#d4dae2")
            c.text(px + 78, b, str(v).replace("-", "\u2212"), 21)
        c.line([(x0, py + 98), (x0, py + 330), (x1, py + 330)], 4, INK)
        c.text(px + 152, py + 74, "mV", 22)
        c.text(px + 326, py + 356, "time", 22)
        base = [spot(*p) for p in spike(35, -80, 1, 0)]
        for k in range(0, len(base) - 3, 5):
            c.line(base[k:k + 4], 4, "#9aa4b0")
        c.line([spot(*p) for p in spike(*DRUGS[part], 0)], 6, "#c0303c")
    for k in range(3):
        c.line([(312 + 26 * k, 857), (328 + 26 * k, 857)], 4.4, "#9aa4b0")
    c.text(450, 857, "no drug", 25)
    c.line([(660, 857), (730, 857)], 6, "#c0303c")
    c.text(816, 857, "with drug", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q37: two chains from the cord ---------------------------------------------------------------------------------
def make_two_chains_from_the_cord(spec) -> Path:
    c = Canvas(1200, 900)
    c.solid(rounded(30, 30, 1170, 870, 24), "#fbf8f2", depth=0, width=2.4, edge="#d8ccb8")
    orange, o_edge, green, g_edge = "#f0a050", "#7a3c08", "#6ac0a0", "#144a3c"

    def cord(x, y, words):
        c.solid(ellipse(x, y, 118, 92), "#fdf4e0", depth=12, shadow=4, width=3.6, edge="#8a7a54")
        wing = [(6, -10), (30, -20), (52, -54), (68, -52), (58, -10), (74, 14), (66, 46), (40, 42), (28, 16), (6, 10)]
        c.solid(smooth([(x + a, y + b) for a, b in wing] + [(x - a, y + b) for a, b in reversed(wing)], True), "#d8a8a0", depth=5, width=2.6, edge="#8a4a44")
        c.shape(ellipse(x, y, 5, 5), "#8a4a44", depth=0)
        c.text(x, y + 124, words, 23)

    def cell(x, y, tone, edge):
        for k in range(6):
            t = math.radians(60 * k + 30)
            _fibre(c, [(x, y), (x + 40 * math.cos(t), y + 38 * math.sin(t))], 5, tone, edge)
        c.solid(ellipse(x, y, 23, 22), tone, depth=7, width=2.8, edge=edge)
        c.solid(ellipse(x, y, 9, 9), "#4a5a9a", depth=3, width=1.8, edge="#1c2450")
    cord(200, 210, "middle of the cord")
    cord(200, 620, "brain stem or tail end")
    # sympathetic: short, then long, to the artery
    c.solid(ellipse(520, 210, 74, 66), "#fbe4c8", depth=8, shadow=2, width=3, edge="#8a6a3a")
    _fibre(c, smooth([(262, 224), (330, 244), (420, 236), (486, 222)]), 9, orange, o_edge)
    _fibre(c, smooth([(524, 210), (640, 180), (780, 214), (890, 206)]), 9, orange, o_edge)
    cell(256, 222, orange, o_edge)
    cell(524, 210, orange, o_edge)
    _endings(c, 890, 206, 0, orange, o_edge)
    # small artery with a ring of muscle, cut across
    for r, tone, edge in ((104, "#d8505a", "#6a141c"), (62, "#f8d0cc", "#8a3a3c"), (52, "#a81c28", "#5a0f14")):
        c.solid(ellipse(1036, 210, r, r * 0.98), tone, depth=8, width=3, edge=edge)
    for k in range(10):
        t = math.radians(36 * k)
        c.solid(place(ellipse(0, 0, 20, 6), 1036 + 83 * math.cos(t), 210 + 81 * math.sin(t), 36 * k + 90), "#f0a0a0", depth=2, width=1.8, edge="#6a141c")
    c.text(1036, 344, "small artery", 25)
    # parasympathetic: long, then short, to the gut
    _fibre(c, smooth([(262, 634), (400, 676), (560, 640), (720, 616), (808, 622)]), 9, green, g_edge)
    gut = [(1054, 500), (1054, 704)]
    c.line(gut, 176, "#8a4a3a")
    c.line(gut, 166, "#f0a890")
    c.line(gut, 104, "#8a4a3a")
    c.line(gut, 96, "#fbe8dc")
    c.solid(ellipse(850, 620, 62, 56), "#d4eee4", depth=8, shadow=2, width=3, edge="#4a8a74")
    _fibre(c, smooth([(850, 620), (900, 606), (946, 612)]), 9, green, g_edge)
    cell(256, 632, green, g_edge)
    cell(846, 620, green, g_edge)
    _endings(c, 946, 612, 0, green, g_edge)
    c.text(1054, 830, "gut wall", 25)
    _fibre(c, [(420, 800), (490, 800)], 9, orange, o_edge)
    c.text(594, 800, "sympathetic", 24)
    _fibre(c, [(420, 842), (490, 842)], 9, green, g_edge)
    c.text(628, 842, "parasympathetic", 24)
    c.text(520, 122, "ganglion", 24)
    c.text(770, 548, "ganglion", 24)
    tips = {"s_first": ((390, 240), (380, 340)), "s_second": ((720, 198), (720, 320)), "p_first": ((520, 648), (540, 540)), "p_second": ((906, 607), (886, 500))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q39: messengers on their locks ---------------------------------------------------------------------------------
def make_four_messengers_on_their_locks(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f4f8fb")
    beads = ("#d9483a", "#e8b030", "#4a78d0", "#4a9a5a", "#9a5ab0")
    for part, (px, py) in zip(spec.parts, corners):
        pain = part in ("endorphin", "morphine")
        # the answering cell below
        top = py + 236
        low = sorted(((a, b) for a, b in rounded(px + 2, py + 2, px + 574, py + 389, 23) if b > top + 30), key=lambda p: -math.atan2(p[1] - top - 30, p[0] - px - 288))
        tone = {"acetylcholine": "#f0a8a4", "norepinephrine": "#e88a88"}.get(part, "#f8e4b0")
        c.shape([(px + 2, top), *low, (px + 574, top)], tone, depth=0)
        c.line([(px + 3, top), (px + 573, top)], 7, "#8a6a3a")
        lock = {"acetylcholine": "#4a9a6a", "norepinephrine": "#c0603a"}.get(part, "#6a5ab8")
        for x in (px + 176, px + 330):
            c.solid([(x - 34, top - 32), (x - 17, top - 32), (x - 13, top - 9), (x + 13, top - 9), (x + 17, top - 32), (x + 34, top - 32), (x + 28, top + 32), (x - 28, top + 32)], lock, depth=7, shadow=2, width=2.8, edge=_dark(lock))
        spots = [(px + 176, top - 27), (px + 330, top - 27), (px + 252, py + 132), (px + 376, py + 118), (px + 150, py + 120)]
        if part == "endorphin":
            c.solid(smooth([(px + 100, py + 4), (px + 440, py + 4), (px + 410, py + 62), (px + 270, py + 84), (px + 130, py + 62)], True), "#f8d890", depth=9, width=3, edge="#7a5a10")
            c.text(px + 270, py + 38, "nerve ending", 22)
            for a, b in spots:
                for k in range(5):
                    c.solid(ellipse(a + (k - 2) * 13 * (0.72 if b > py + 180 else 1), b + (6 * abs(k - 2) - 4) * (-1 if b > py + 180 else 1), 8.4, 8.4), beads[k], depth=3, width=1.8, edge=_dark(beads[k]))
        elif part == "morphine":
            c.solid(place(rounded(-46, -19, 46, 19, 19), px + 250, py + 52, -16), "#ffffff", depth=9, shadow=3, width=3, edge="#6a7480")
            c.solid(place([(0, -18), *[(27 + 19 * math.cos(math.radians(t)), 19 * math.sin(math.radians(t))) for t in range(-90, 91, 15)], (0, 18)], px + 250, py + 52, -16), "#e8505a", depth=7, width=2.6, edge="#6a141c")
            c.text(px + 390, py + 48, "from a pill", 22)
            for a, b in spots:
                for u, v in ((-11, 0), (8, -10), (8, 9)):
                    c.solid([(a + u + 11.5 * math.cos(math.radians(60 * j + 30)), b + v + 11.5 * math.sin(math.radians(60 * j + 30))) for j in range(6)], "#5ac0c8", depth=3, width=2.2, edge="#14545a")
        else:
            c.solid(smooth([(px + 100, py + 4), (px + 440, py + 4), (px + 410, py + 62), (px + 270, py + 84), (px + 130, py + 62)], True), "#f8d890", depth=9, width=3, edge="#7a5a10")
            c.text(px + 270, py + 38, "nerve ending", 22)
            for a, b in spots:
                if part == "acetylcholine":
                    c.solid(ellipse(a, b, 13, 13), "#7ad08a", depth=5, width=2.2, edge="#1c5a2a")
                else:
                    c.solid(place([(-13, -11), (13, -11), (0, 14)], a, b), "#f0905a", depth=5, width=2.2, edge="#7a2c08")
        x, y = px + 480, top + 82
        if pain:
            c.solid(smooth([(x - 30, y + 8), (x - 26, y - 34), (x, y - 50), (x + 26, y - 34), (x + 30, y + 8)], True), "#f0c040", depth=7, width=2.8, edge="#7a5a10")
            c.solid(rounded(x - 37, y + 4, x + 37, y + 18, 6), "#f0c040", depth=4, width=2.6, edge="#7a5a10")
            c.solid(ellipse(x, y + 25, 8, 8), "#c89020", depth=3, width=2, edge="#7a5a10")
            c.line([(x - 40, y + 30), (x + 40, y - 48)], 8, "#c0202c")
            c.text(px + 270, top + 92, "pain signal stopped", 23)
        elif part == "acetylcholine":
            for k in range(3):
                b = top + 66 + 30 * k
                c.solid(rounded(px + 60, b - 11, px + 400, b + 11, 5), "#d8606a", depth=5, width=2.2, edge="#6a141c")
                for j in range(20):
                    c.line([(px + 74 + 16.5 * j, b - 9), (px + 74 + 16.5 * j, b + 9)], 2.4, "#8a1a22")
            c.text(x, y, "arm", 23)
            c.text(x, y + 28, "muscle", 23)
        else:
            c.solid(smooth([(x, y + 46), (x - 48, y + 4), (x - 46, y - 30), (x - 18, y - 38), (x, y - 20), (x + 18, y - 38), (x + 46, y - 30), (x + 48, y + 4)], True), "#c0303c", depth=11, shadow=2, width=2.8, edge="#5a0f14")
            line = [(px + 64, top + 96)]
            for j in range(5):
                a = px + 98 + 62 * j
                line += [(a - 14, top + 96), (a - 6, top + 104), (a, top + 54), (a + 6, top + 118), (a + 14, top + 96)]
            c.line([*line, (px + 392, top + 96)], 4.4, "#6a141c")
    _letters(c, corners)
    return c.save(spec.asset_id)
