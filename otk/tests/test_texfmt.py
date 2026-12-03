"""Unit coefficients are written bare, and nothing else is touched."""

from otk.core.texfmt import tidy_unit_coefficients as tidy


def test_unit_coefficients_are_dropped():
    assert tidy("1x + 2y = 2") == "x + 2y = 2"
    assert tidy("y = -1x + 3") == "y = -x + 3"
    assert tidy("e^{1x}") == "e^{x}"
    assert tidy(r"\sin 1x") == r"\sin x"
    assert tidy(r"f(x) = 1 \cdot 2^{x}") == "f(x) = 2^{x}"
    assert tidy("a^{1n}") == "a^{n}"


def test_other_ones_are_kept():
    for tex in ("11x", "0.1x", r"\frac{1}{x}", "x + 1", "10^{1}", "21y", r"\log_{1}", "1"):
        assert tidy(tex) == tex


def test_a_one_that_belongs_to_what_precedes_it_is_kept():
    # A subscript, an exponent, a command's brace-less argument, a digit of a
    # written-out number: none is a unit coefficient.
    for tex in ("r_1r_2", "a_2x^2 + a_1x + a_0", "g_1g_2 + b_1b", r"x^1y",
                r"\tfrac1b", r"a - \frac1a", r"\overline{a1b2c}", r"\overline{3ab1c}",
                r"m_1 \cdot g"):
        assert tidy(tex) == tex
