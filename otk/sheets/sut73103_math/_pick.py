"""Pick the options that lack a type: closed classifier for solve, numeric for check."""

from otk.sheets._shared.odes import classify, classify_numeric

from . import _eqs


def lacking(table, options, kind, numeric=False):
    pool = {**table, **_eqs.EXTRA}
    test = classify_numeric if numeric else classify
    return tuple(o for o in options if kind not in test(*pool[o]))
