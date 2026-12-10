"""ข้อ 25 — the 7-bit codes 0110011 0110101 0101010 0110010 0101011 0110100 read 3, 5, *, 2, +, 4: 35 × 2 + 4 = 74.

The answer is the expression's value. ``solve`` decodes with ``chr`` and evaluates left to right with × before +; ``check`` decodes by place
values and a lookup table of digits and operators.
"""

PARAMS = {"codes": ("0110011", "0110101", "0101010", "0110010", "0101011", "0110100")}
ANSWER = 74
VARIANTS = [{"codes": ("0110001", "0101011", "0110010")}, {"codes": ("0111001", "0101010", "0111001")},
            {"codes": ("0110010", "0101011", "0110011", "0101010", "0110100")}]
NOTE = "Assumes the string decodes to an arithmetic expression, as the transcriber did; the ASCII table is missing."


def _evaluate(tokens):
    terms, cur, num = [], [], ""
    for t in tokens + ["+"]:
        if t.isdigit():
            num += t
        else:
            cur.append(int(num))
            num = ""
            if t == "+":
                prod = 1
                for v in cur:
                    prod *= v
                terms.append(prod)
                cur = []
    return sum(terms)


def solve(codes=("0110011", "0110101", "0101010", "0110010", "0101011", "0110100")):
    return _evaluate([chr(int(c, 2)) for c in codes])


def check(codes=("0110011", "0110101", "0101010", "0110010", "0101011", "0110100")):
    table = {48 + d: str(d) for d in range(10)}
    table.update({42: "*", 43: "+"})
    toks = [table[sum(int(b) << (len(c) - 1 - i) for i, b in enumerate(c))] for c in codes]
    return _evaluate(toks)
