"""(p xy + q y² − x) + (x² + 2xy) y′ = 0 of ข้อ 4–5, as term lists for otk.sheets._shared.odes."""


def terms(p, q):
    m = [(p, 1, 1, "poly"), (q, 0, 2, "poly"), (-1.0, 1, 0, "poly")]
    n = [(1.0, 2, 0, "poly"), (2.0, 1, 1, "poly")]
    return m, n


def scaled(terms_, power):
    return [(c, i + power, j, k) for c, i, j, k in terms_]
