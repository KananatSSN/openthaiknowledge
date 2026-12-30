"""Knowledge claims for the TEDET mathematics papers of ป.5 (re-runnable, idempotent).

``mathematics/level/secondary-*/*-TEDET*.pdf``, claimed by their exam tag ``TEDET คณิตศาสตร์ ป.5 (year/n)``.

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_tedet_p5.py``
"""
from sheet_digestion_pat1_wave1 import apply

NEW = {}

# year of the test -> unit(s) of the items in order, without ``math.``
OWN = {
    '2557': '''
        entrance.fraction-order-of-operations entrance.solve-linear-equation entrance.flip-figures
        entrance.chart-two-series entrance.range-count-multiples entrance.shape-names-sides
        entrance.arithmetic-table-entry entrance.solid-net-folding entrance.ceiling-division-units
        entrance.inequality-bounds entrance.gcd-spacing entrance.angle-sum-straight-line
        entrance.fraction-order-of-operations entrance.lcm-meeting-time entrance.place-value-digit-values
        entrance.shape-names-sides entrance.overlap-outline entrance.row-pattern-position
        entrance.fraction-of-whole-equation entrance.arithmetic-sum entrance.order-of-operations-nested
        entrance.triangle-angle-sum entrance.cryptarithm-digits entrance.range-count-multiples
        entrance.figure-pattern-count entrance.counting-arrangements entrance.lcm-meeting-time
        entrance.digit-condition-casework entrance.number-triple-conditions entrance.count-squares-figure''',
    '2558': '''
        entrance.fraction-order-of-operations entrance.gcd-spacing entrance.fraction-order-of-operations
        entrance.composite-squares-area entrance.logic-deduction entrance.mirror-completed-figure
        entrance.chart-two-series entrance.inequality-bounds entrance.wire-shapes-perimeter entrance.grid-path-count
        entrance.distinct-digit-numbers entrance.lcm-meeting-time entrance.count-triangles-figure
        entrance.coin-change-count entrance.angle-sum-straight-line entrance.small-integer-system
        entrance.tile-shape-enumeration entrance.flip-figures entrance.inequality-bounds
        entrance.row-pattern-position entrance.ratio-chain-parts entrance.scoring-equation
        entrance.remainder-conditions entrance.magic-square entrance.fraction-of-whole-equation
        entrance.triangle-angle-sum entrance.figure-pattern-count entrance.paper-folding entrance.triangle-angle-sum
        entrance.periodic-schedule-total''',
    '2559': '''
        entrance.fraction-of-whole-equation entrance.ratio-chain-parts entrance.square-rectangle-area
        entrance.unit-length-counting entrance.composite-squares-area entrance.inequality-bounds
        entrance.fraction-order-of-operations entrance.calendar-weekday entrance.distinct-digit-numbers
        entrance.rate-over-time entrance.age-ratio-system entrance.gcd-spacing entrance.round-robin-points
        entrance.mirror-completed-figure entrance.map-directions entrance.clock-elapsed-time
        entrance.row-pattern-position entrance.board-invariant entrance.logic-deduction
        entrance.number-triple-conditions entrance.powers-evaluate entrance.fraction-order-of-operations
        entrance.work-backwards-money entrance.shortest-route-network entrance.gcd-spacing
        entrance.solid-net-folding entrance.composite-squares-area entrance.pigeonhole-basic
        entrance.remainder-conditions entrance.wire-shapes-perimeter''',
}

if __name__ == '__main__':
    apply([('math.' + uid, f'TEDET คณิตศาสตร์ ป.5 ({sat}/{n})') for sat, text in OWN.items()
           for n, joined in enumerate(text.split(), 1) for uid in joined.split('+')], {}, NEW, {})
