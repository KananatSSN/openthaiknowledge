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
    '2560': '''
        entrance.best-buy-unit-price entrance.large-add-sub entrance.block-fraction-sum entrance.clock-hands
        entrance.solid-lines-planes entrance.fraction-order-of-operations entrance.angle-sum-straight-line
        entrance.clock-elapsed-time entrance.square-rectangle-area entrance.paper-folding
        entrance.integer-part-division entrance.unit-length-counting entrance.rate-over-time
        entrance.fraction-order-of-operations entrance.chart-two-series entrance.calendar-weekday
        entrance.paper-folding entrance.logic-deduction entrance.solid-net-folding entrance.mirrored-clock-time
        entrance.stacked-blocks-volume entrance.board-invariant entrance.solid-net-folding
        entrance.small-integer-system entrance.small-integer-system entrance.symbol-grid-equations
        entrance.shortest-route-network entrance.decode-from-examples entrance.unit-fraction-sum
        entrance.venn-region-counts''',
    '2561': '''
        entrance.unit-length-counting entrance.polygon-diagonals-angle-sum entrance.wire-shapes-perimeter
        entrance.compare-large-numbers entrance.clock-elapsed-time entrance.shaded-percent-grid
        entrance.fraction-order-of-operations entrance.fraction-of-whole-equation entrance.wire-shapes-perimeter
        entrance.weight-relations entrance.flip-figures entrance.clock-elapsed-time entrance.legs-count-equation
        entrance.scoring-equation entrance.composite-squares-area entrance.small-integer-system
        entrance.powers-evaluate entrance.angle-sum-straight-line entrance.venn-region-counts
        entrance.integer-part-division entrance.defined-operation entrance.ratio-chain-parts
        entrance.wire-shapes-perimeter entrance.train-passing entrance.digit-condition-casework
        entrance.solid-lines-planes entrance.paper-folding entrance.arithmetic-sum entrance.pigeonhole-basic
        entrance.taxicab-distance''',
    '2562 All Thailand': '''
        entrance.place-value-digit-values entrance.block-fraction-sum entrance.block-fraction-sum
        entrance.square-rectangle-area entrance.table-reading entrance.inequality-bounds
        entrance.digit-condition-casework entrance.triangle-angle-sum entrance.table-reading
        entrance.latin-square-fill entrance.unit-length-counting entrance.scoring-equation entrance.pipe-fill-rates
        entrance.figure-pattern-count entrance.wire-shapes-perimeter entrance.fraction-of-whole-equation
        entrance.range-count-multiples entrance.solid-lines-planes entrance.composite-squares-area
        entrance.fraction-of-remainder entrance.arithmetic-pattern-term entrance.stacked-blocks-volume
        entrance.work-rate-people entrance.fraction-of-whole-equation entrance.assign-names-permutation
        entrance.figure-pattern-count entrance.digit-condition-casework entrance.triangle-angle-sum
        entrance.tile-shape-enumeration entrance.task-scheduling''',
    '2563': '''
        entrance.block-fraction-sum entrance.fraction-of-whole-equation entrance.fraction-order-of-operations
        entrance.large-add-sub entrance.place-value-digit-values entrance.inequality-bounds
        entrance.angle-sum-straight-line entrance.square-rectangle-area entrance.chart-two-series
        entrance.table-reading entrance.fraction-order-of-operations entrance.digit-condition-casework
        entrance.work-backwards-money entrance.rate-over-time entrance.gcd-spacing entrance.table-reading
        entrance.weight-relations entrance.chart-two-series entrance.unit-length-counting
        entrance.digit-position-sequence entrance.range-count-multiples entrance.composite-squares-area
        entrance.count-triangles-figure entrance.wire-shapes-perimeter entrance.wire-shapes-perimeter
        entrance.fraction-of-remainder entrance.digit-condition-casework entrance.arithmetic-pattern-term
        entrance.remainder-conditions entrance.calendar-weekday''',
    '2564': '''
        entrance.place-value-digit-values entrance.chart-two-series entrance.integer-part-division
        entrance.inequality-bounds entrance.square-rectangle-area entrance.fraction-order-of-operations
        entrance.composite-squares-area entrance.fraction-of-whole-equation entrance.block-fraction-sum
        entrance.composite-squares-area entrance.wire-shapes-perimeter entrance.rate-over-time
        entrance.scale-reading primary5.profit-loss-price entrance.gcd-spacing entrance.range-count-multiples
        entrance.place-value-digit-values entrance.cryptarithm-digits entrance.wire-shapes-perimeter
        entrance.wire-shapes-perimeter entrance.decode-from-examples entrance.figure-pattern-count
        entrance.arithmetic-table-entry entrance.digit-position-sequence entrance.arithmetic-pattern-term
        entrance.small-integer-system entrance.count-squares-figure entrance.mean-total-parts
        entrance.row-pattern-position entrance.arithmetic-table-entry''',
    '2565': '''
        entrance.inequality-bounds entrance.unit-length-counting entrance.clock-hands entrance.chart-two-series
        entrance.program-flow-steps entrance.angle-sum-straight-line entrance.fraction-of-whole-equation
        entrance.fraction-order-of-operations entrance.solid-lines-planes entrance.pictograph-reading
        entrance.paper-folding entrance.angle-sum-straight-line entrance.chart-two-series
        entrance.fraction-order-of-operations entrance.square-rectangle-area entrance.chart-two-series
        entrance.unit-fraction-sum entrance.angle-sum-straight-line entrance.venn-region-counts
        entrance.route-count-bridges entrance.paper-folding entrance.board-move-count entrance.weight-relations
        entrance.remainder-conditions entrance.best-buy-unit-price entrance.pictograph-reading
        entrance.small-integer-system entrance.mirrored-clock-time entrance.wire-shapes-perimeter
        entrance.digit-position-sequence''',
    '2566': '''
        entrance.arithmetic-pattern-term entrance.polygon-diagonals-angle-sum entrance.shortest-route-network
        entrance.block-fraction-sum entrance.fraction-of-whole-equation entrance.angle-sum-straight-line
        entrance.block-fraction-sum entrance.wire-shapes-perimeter entrance.scale-reading entrance.scale-reading
        entrance.chart-two-series entrance.rate-over-time entrance.block-fraction-sum
        entrance.fraction-order-of-operations entrance.unit-length-counting entrance.percent-change-count
        entrance.large-add-sub entrance.square-rectangle-area entrance.digit-position-sequence
        entrance.unit-fraction-sum entrance.best-buy-unit-price entrance.fraction-order-of-operations
        entrance.sign-grid-count entrance.flip-figures entrance.row-pattern-position entrance.fraction-of-remainder
        entrance.arithmetic-pattern-term entrance.small-integer-system entrance.coin-change-count
        entrance.clock-hands''',
    '2567': '''
        entrance.compare-large-numbers entrance.arithmetic-sum entrance.scale-reading entrance.overlap-outline
        entrance.block-fraction-sum entrance.rate-over-time entrance.clock-hands entrance.composite-squares-area
        entrance.ceiling-division-units entrance.chart-two-series entrance.wire-shapes-perimeter
        entrance.chart-two-series entrance.small-integer-system entrance.gcd-spacing entrance.wire-shapes-perimeter
        entrance.triangle-angle-sum entrance.clock-hands entrance.small-integer-system
        entrance.wire-shapes-perimeter entrance.count-squares-figure entrance.square-rectangle-area
        entrance.paper-folding entrance.powers-evaluate entrance.units-digit-power entrance.rate-over-time
        entrance.calendar-weekday entrance.solve-linear-equation entrance.square-rectangle-area
        entrance.composite-squares-area entrance.shortest-route-network''',
}

if __name__ == '__main__':
    apply([('math.' + uid, f'TEDET คณิตศาสตร์ ป.5 ({sat}/{n})') for sat, text in OWN.items()
           for n, joined in enumerate(text.split(), 1) for uid in joined.split('+')], {}, NEW, {})
