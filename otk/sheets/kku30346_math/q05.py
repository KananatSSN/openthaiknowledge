"""ข้อ 5 — A = {∅, a, b, {∅}, {a}, {a, ∅}, {a, {b}}} has 7 members, so P(A) has 128; the members of A that are also subsets of A are ∅,
{∅}, {a} and {a, ∅} ({b} is not a member), so |P(A) ∪ A| = 128 + 7 − 4 = 131.

The answer is the count. Members are written as strings ("∅" is the empty set, "{…}" a set). ``solve`` counts; ``check`` lists P(A).
"""

from itertools import combinations

PARAMS = {"A": ("∅", "a", "b", "{∅}", "{a}", "{a,∅}", "{a,{b}}")}
ANSWER = 131
VARIANTS = [{"A": ("∅", "a", "b", "{∅}", "{a}", "{a,∅}", "{a,{b}}", "{b}")}, {"A": ("a", "b", "{a}", "{a,b}")},
            {"A": ("∅", "{∅}", "{{∅}}")}]


def _parse(s):
    s = s.strip()
    if s == "∅":
        return frozenset()
    if not s.startswith("{"):
        return s
    inner, parts, depth, cur = s[1:-1], [], 0, ""
    for ch in inner:
        if ch == "," and depth == 0:
            parts.append(cur)
            cur = ""
            continue
        depth += (ch == "{") - (ch == "}")
        cur += ch
    if cur:
        parts.append(cur)
    return frozenset(_parse(p) for p in parts)


def solve(A=("∅", "a", "b", "{∅}", "{a}", "{a,∅}", "{a,{b}}")):
    S = {_parse(x) for x in A}
    both = sum(1 for x in S if isinstance(x, frozenset) and x <= S)
    return 2 ** len(S) + len(S) - both


def check(A=("∅", "a", "b", "{∅}", "{a}", "{a,∅}", "{a,{b}}")):
    S = [_parse(x) for x in A]
    power = {frozenset(c) for k in range(len(S) + 1) for c in combinations(S, k)}
    return len(power | set(S))
