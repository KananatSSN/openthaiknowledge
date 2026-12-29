"""ข้อ 28 — f(a)³ + 1 = v gives f(a); 3f²f′ = 0 gives f′(a) = 0; then 3f²f″ has the sign of f″(a).

``check`` tries both f = f(a) ± small curves and measures (h ∘ f)″."""
PARAMS = {'v': 9, 's': -1}
ANSWER = 'สูงสุด 2'
VARIANTS = [{'s': 1}, {'v': 28}]


def solve(v=9, s=-1):
    return f"{'สูงสุด' if s < 0 else 'ต่ำสุด'} {round((v - 1) ** (1 / 3), 9):g}"


def check(v=9, s=-1):
    for top in range(1, 20):
        for bend, name in ((-0.5, 'สูงสุด'), (0.5, 'ต่ำสุด')):
            def hf(x):
                return (top + bend * x * x) ** 3 + 1
            if hf(0) == v and (hf(1e-3) - 2 * hf(0) + hf(-1e-3)) * s > 0:
                return f'{name} {top}'
