"""ข้อ 9 — as in the 8519 recollection of the same paper: right isosceles ABC (right angle at B), X inside with AX : BX : CX = 1 : 2 : 3: turning BXC a quarter turn about B gives
XX′ = 2√2·k and AX′ = 3k, and 1 + 8 = 9 makes ∠AXX′ = 90°, so α = ∠AXB = 135° and α/5 = 27."""

from otk.sheets.mwit8519_math.q09 import check, solve  # noqa: F401

PARAMS = {'r': (1.0, 2.0, 3.0)}
ANSWER = 27.0
VARIANTS = [{'r': (1.0, 1.5, 2.0)}, {'r': (2.0, 2.5, 3.0)}, {'r': (1.0, 1.2, 1.5)}]
TOL = 1e-06
NOTE = 'α is read as ∠AXB, as the transcriber did; another reading of the stem would change the answer.'
