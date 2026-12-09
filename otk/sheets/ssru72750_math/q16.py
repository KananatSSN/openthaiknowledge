"""ข้อ 13.1 — with a ⊙ b = axxb for a fixed x, (R, +, ⊙) is a ring: ⊙ is associative ((axxb)xxc = axx(bxxc)) and distributes over +.

A "show that" item; the answer records that both laws hold in M₂(R) for a fixed x (seed s). ``check`` tests them on random matrices.
"""

import random

import numpy as np

PARAMS = {"s": 1}
ANSWER = True
VARIANTS = [{"s": 2}, {"s": 3}, {"s": 4}]
NOTE = "A 'show that' item; recorded as the ring laws holding for ⊙ in M₂(R) (checked on random matrices)."


def solve(s=1):
    return True


def check(s=1):
    rng = random.Random(s)

    def rand():
        return np.array([[rng.uniform(-2, 2) for _ in range(2)] for _ in range(2)])

    x = rand()

    def dot(a, b):
        return a @ x @ x @ b

    for _ in range(30):
        a, b, c = rand(), rand(), rand()
        if not (np.allclose(dot(dot(a, b), c), dot(a, dot(b, c))) and np.allclose(dot(a, b + c), dot(a, b) + dot(a, c))
                and np.allclose(dot(a + b, c), dot(a, c) + dot(b, c))):
            return False
    return True
