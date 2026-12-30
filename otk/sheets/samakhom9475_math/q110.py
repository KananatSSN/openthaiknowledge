"""ข้อ 110 — ax + b with a + b = 2 and 2a + b = 1 is −x + 3.

``check`` tests remainders on built polynomials; v is the remainder for x − 2."""
PARAMS = {'v': 1}
ANSWER = '−x + 3'
VARIANTS = [{'v': 5}]


def solve(v=1):
    a, b = v - 2, 4 - v
    lead = {1: 'x', -1: '−x'}.get(a, f'{a}x'.replace('-', '−'))
    return f"{lead} {'+' if b > 0 else '−'} {abs(b)}"


def check(v=1):
    found = []
    for a in range(-9, 10):
        for b in range(-9, 10):
            polys = [lambda x, q=q: (x * x - 3 * x + 2) * (q * x + 4) + a * x + b for q in (0, 1, -3)]
            if all(p(1) == 2 and p(2) == v for p in polys):
                found.append((a, b))
    assert len(found) == 1
    a, b = found[0]
    head = '−x' if a == -1 else 'x' if a == 1 else f"{'−' if a < 0 else ''}{abs(a)}x"
    return head + (f' + {b}' if b > 0 else f' − {-b}')
