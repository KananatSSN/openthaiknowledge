"""ข้อ 68 — ∠ABE = (180 − 79)/2 = 50.5° and ∠CBD = (180 − 64)/2 = 58°, so x = 71.5°.

``check`` uses the centre: ∠EOB = 101° and ∠BOD = 116° leave ∠EOD = 143°."""

PARAMS = {'a': 79, 'c': 64}
ANSWER = 71.5
VARIANTS = [{'a': 70}, {'c': 50}, {'a': 85, 'c': 61}]


def solve(a=79, c=64):
    return 180 - (180 - a) / 2 - (180 - c) / 2


def check(a=79, c=64):
    eob, bod = 180 - a, 180 - c
    return (360 - eob - bod) / 2
