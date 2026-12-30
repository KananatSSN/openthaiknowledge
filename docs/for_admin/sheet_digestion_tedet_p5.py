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
    '2562 All Star': '''
        entrance.rate-over-time entrance.inequality-bounds entrance.arithmetic-pattern-term
        entrance.triangle-angle-sum entrance.fraction-order-of-operations entrance.polygon-diagonals-angle-sum
        entrance.distinct-digit-numbers entrance.meeting-speed-system entrance.stacked-blocks-volume
        entrance.rate-over-time entrance.cryptarithm-digits entrance.venn-region-counts
        entrance.fraction-of-whole-equation entrance.small-integer-system entrance.arithmetic-sum
        entrance.triangle-angle-sum entrance.gcd-spacing entrance.magic-square entrance.figure-pattern-count
        entrance.solid-net-folding entrance.counting-arrangements entrance.weight-relations
        entrance.calendar-weekday entrance.range-count-multiples entrance.periodic-schedule-total
        entrance.counting-arrangements entrance.tile-shape-enumeration entrance.tile-shape-enumeration
        entrance.tile-shape-enumeration entrance.route-count-bridges''',
    '2568': '''
        entrance.logic-deduction entrance.angle-sum-straight-line entrance.fraction-of-whole-equation
        entrance.place-value-digit-values entrance.mixed-operations entrance.chart-two-series
        entrance.rate-over-time entrance.fraction-of-remainder entrance.wire-shapes-perimeter
        entrance.triangle-angle-sum entrance.inequality-bounds entrance.fraction-order-of-operations
        entrance.square-rectangle-area entrance.capacity-compare entrance.chart-two-series entrance.chart-two-series
        entrance.chart-two-series entrance.small-integer-system entrance.distinct-digit-numbers
        entrance.inequality-bounds entrance.map-directions entrance.inequality-bounds entrance.fraction-of-remainder
        entrance.clock-hands entrance.pictograph-reading entrance.table-reading entrance.figure-pattern-count
        entrance.legs-count-equation entrance.figure-pattern-count entrance.flip-figures''',
    '2569': '''
        entrance.arithmetic-pattern-term entrance.weight-relations entrance.ceiling-division-units
        entrance.integer-part-division entrance.ceiling-division-units entrance.fraction-order-of-operations
        entrance.best-buy-unit-price entrance.venn-region-counts entrance.chart-two-series entrance.map-directions
        entrance.coin-change-count entrance.square-rectangle-area entrance.chart-two-series entrance.table-reading
        entrance.mean-total-parts entrance.place-value-digit-values entrance.gcd-spacing entrance.sign-grid-count
        entrance.inequality-bounds entrance.ratio-chain-parts entrance.rate-over-time entrance.table-reading
        entrance.small-integer-system entrance.fraction-order-of-operations entrance.best-buy-unit-price
        entrance.wire-shapes-perimeter entrance.count-squares-figure entrance.fraction-order-of-operations
        entrance.fraction-of-whole-equation entrance.program-flow-steps''',
}

if __name__ == '__main__':
    apply([('math.' + uid, f'TEDET คณิตศาสตร์ ป.5 ({sat}/{n})') for sat, text in OWN.items()
           for n, joined in enumerate(text.split(), 1) for uid in joined.split('+')], {}, NEW, {})
