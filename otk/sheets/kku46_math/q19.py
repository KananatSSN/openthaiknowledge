"""ข้อ 19 — AE is a diameter and ∠ABC = 35°, so ∠CBE = 90° − 35° = 55°, and ∠EDC stands on the same arc EC: 55°.

The answer is ∠EDC. The kku23631_math solver (∠CBE from ∠ABC) with this paper's angle."""

from otk.sheets.kku23631_math.q01 import check, solve  # noqa: F401

PARAMS = {'abc': 35.0}
ANSWER = 55.0
VARIANTS = [{'abc': 30.0}, {'abc': 60.0}, {'abc': 20.0}]
TOL = 1e-6
