"""The first-order equations of ข้อ 11 and 14–16 as M dx + N dy = 0 term lists."""


def P(*terms):
    return [(c, i, j, "poly") for c, i, j in terms]


# ข้อ 14: which is not homogeneous
Q14 = {
    1: (P((1, 0, 1), (1, 0, 0)), P((-1, 1, 0))),                        # xy′ − y = 1
    2: (P((1, 2, 0), (3, 1, 1), (1, 0, 2)), P((-1, 2, 0))),              # (x² + 3xy + y²)dx − x²dy
    3: ([(1, 0, 1, "poly"), (2, 1, 0, "exp_ratio")], P((-1, 1, 0))),     # xy′ = y + 2x e^{y/x}
    4: (P((-3, 1, 1), (-2, 0, 2)), P((1, 2, 0))),                        # x²y′ − 3xy − 2y² = 0
    5: (P((1, 2, 0), (-2, 0, 2)), P((1, 1, 1))),                         # (x² − 2y²)dx + xy dy
}
# ข้อ 15: which is not linear
Q15 = {
    1: (P((-3, 1, 1), (-2, 0, 1)), P((1, 2, 0))),                        # x²y′ − 3xy − 2y = 0
    2: (P((1, 2, 0), (-2, 0, 1)), P((1, 1, 1))),                         # (x² − 2y)dx + xy dy
    3: (P((1, 0, 1), (1, 1, 0)), P((-1, 1, 0))),                         # xy′ − y = x
    4: ([(1, 0, 1, "poly"), (2, 1, 0, "exp_x")], P((-1, 1, 0))),         # xy′ = y + 2x eˣ
    5: (P((1, 2, 0), (3, 1, 1)), P((-1, 2, 0))),                         # (x² + 3xy)dx − x²dy
}
# ข้อ 16: which is not exact
Q16 = {
    1: (P((3, 1, 1), (2, 0, 1)), P((1.5, 2, 0), (2, 1, 0))),             # (3xy + 2y)dx + ((3/2)x² + 2x)dy
    2: (P((1, 2, 0), (-2, 0, 1)), P((-2, 1, 0))),                        # (x² − 2y)dx − 2x dy
    3: (P((1, 2, 0), (2, 1, 1)), P((-1, 2, 0))),                         # (x² + 2xy)dx − x²dy
    4: (P((1, 0, 1), (-1, 1, 0)), P((1, 1, 0))),                         # xy′ + y = x
    5: ([(1, 0, 1, "poly"), (2, 1, 0, "exp_x")], P((-1, 1, 0))),         # xy′ = y + 2x eˣ
}
# extra equations used only by VARIANTS
EXTRA = {
    6: (P((1, 1, 0)), P((1, 0, 1))),                                     # x dx + y dy (all four)
    7: (P((1, 2, 1), (1, 0, 0)), P((1, 1, 0))),                          # (x²y + 1)dx + x dy
}
