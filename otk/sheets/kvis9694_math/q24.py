"""ข้อ 4.5 (first part) — guessing, P(all right) is (1/15)⁶⁰ for paper 1 (6 choices, 2 correct: 1/C(6, 2) each), (1/11)⁵⁴ for paper 2
(answers 11…21) and (1/11)²⁷(1/15)³⁰ for paper 3; paper 1 is the least likely.

The answer is that paper. ``solve`` compares logarithms; ``check`` compares the exact integers 15⁶⁰, 11⁵⁴ and 11²⁷·15³⁰.
"""

import math

PARAMS = {"papers": ((60, 0), (0, 54), (30, 27))}
ANSWER = 1
VARIANTS = [{"papers": ((10, 0), (0, 20), (5, 5))}, {"papers": ((1, 1), (0, 3), (2, 0))}, {"papers": ((0, 50), (40, 0), (20, 20))}]
NOTE = ("Each paper is (multiple-choice questions, written-answer questions). The item's second part, the paper's mean score, is "
        "not settled (the points per question are not stated) and is not recorded.")


def solve(papers=((60, 0), (0, 54), (30, 27))):
    logs = [m * math.log(15) + w * math.log(11) for m, w in papers]
    return 1 + max(range(len(papers)), key=lambda i: logs[i])


def check(papers=((60, 0), (0, 54), (30, 27))):
    ways = [15 ** m * 11 ** w for m, w in papers]
    return 1 + ways.index(max(ways))
