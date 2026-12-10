"""ข้อ 18 — expanding: ก gives BA = AB, ข gives BA = AB, ค gives AB = BA; ง gives AB + BA = 0, which anticommuting matrices satisfy
without commuting ([[0, 1], [1, 0]] and [[1, 0], [0, −1]]). Three are true.

The answer is the count of true statements among ``which``. ``solve`` uses the expansions and the named counterexample; ``check``
searches 2 × 2 matrices with entries −1, 0, 1 for counterexamples."""

PARAMS = {'which': ('ก', 'ข', 'ค', 'ง')}
ANSWER = 3
VARIANTS = [{'which': ('ก', 'ง')}, {'which': ('ข', 'ค')}, {'which': ('ง',)}]


def solve(which=('ก', 'ข', 'ค', 'ง')):
    import numpy as np
    X, Z = np.array([[0, 1], [1, 0]]), np.array([[1, 0], [0, -1]])
    assert np.array_equal(X @ X + Z @ Z, (X + Z) @ (X + Z)) and not np.array_equal(X @ Z, Z @ X)
    truth = {"ก": True, "ข": True, "ค": True, "ง": False}
    return sum(truth[w] for w in which)


def check(which=('ก', 'ข', 'ค', 'ง')):
    import numpy as np
    from itertools import product
    mats = [np.array(v).reshape(2, 2) for v in product((-1, 0, 1), repeat=4)]
    eq = np.array_equal
    hyp = {"ก": lambda A, B: eq((A + B) @ (A + B), A @ A + 2 * A @ B + B @ B),
           "ข": lambda A, B: eq((A - B) @ (A - B), A @ A - 2 * A @ B + B @ B),
           "ค": lambda A, B: eq(A @ A - B @ B, (A - B) @ (A + B)),
           "ง": lambda A, B: eq(A @ A + B @ B, (A + B) @ (A + B))}
    count = 0
    for w in which:
        count += all(eq(A @ B, B @ A) for A in mats for B in mats if hyp[w](A, B))
    return count
