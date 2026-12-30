"""Knowledge claims for the TEDET mathematics papers of ป.6 (re-runnable, idempotent).

``mathematics/level/secondary-*/*-TEDET*.pdf``, claimed by their exam tag ``TEDET คณิตศาสตร์ ป.6 (year/n)``.

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_tedet_p6.py``
"""
from sheet_digestion_pat1_wave1 import apply

NEW = {}

# year of the test -> unit(s) of the items in order, without ``math.``
OWN = {
    '2557': '''
        entrance.place-value-digit-values entrance.fraction-order-of-operations entrance.triangle-angle-sum
        entrance.place-value-digit-values entrance.fraction-order-of-operations entrance.solid-net-folding
        entrance.mean-total-parts entrance.place-value-digit-values entrance.solid-lines-planes
        entrance.number-triple-conditions entrance.figure-pattern-count entrance.unit-length-counting
        entrance.fraction-of-whole-equation entrance.composite-squares-area entrance.figure-pattern-count
        entrance.legs-count-equation entrance.views-surface-area entrance.composite-squares-area
        entrance.range-count-multiples entrance.views-surface-area entrance.solve-linear-equation
        entrance.composite-squares-area entrance.number-triple-conditions entrance.fraction-of-whole-equation
        entrance.mean-total-parts entrance.views-surface-area entrance.fraction-of-remainder
        entrance.row-pattern-position entrance.wire-shapes-perimeter''',
    '2558': '''
        entrance.solve-linear-equation entrance.pouring-shares entrance.ratio-chain-parts
        entrance.row-pattern-position entrance.composite-squares-area entrance.shaded-area-circles
        entrance.flip-figures entrance.overlap-outline entrance.stacked-blocks-volume entrance.overlap-outline
        entrance.ratio-chain-parts entrance.scoring-equation entrance.gcd-spacing entrance.shaded-area-circles
        entrance.lcm-meeting-time entrance.figure-pattern-count entrance.fraction-of-whole-equation
        entrance.ratio-chain-parts entrance.overlap-outline entrance.inequality-bounds
        entrance.composite-squares-area entrance.small-integer-system entrance.composite-squares-area
        entrance.work-backwards-money entrance.figure-pattern-count entrance.range-count-multiples
        entrance.shaded-area-circles entrance.magic-square entrance.sign-grid-count entrance.shaded-area-circles''',
    '2559': '''
        entrance.shaded-area-circles entrance.rate-over-time entrance.legs-count-equation
        entrance.fraction-order-of-operations entrance.wire-shapes-perimeter entrance.fraction-of-whole-equation
        entrance.mean-total-parts entrance.composite-squares-area entrance.solid-lines-planes
        entrance.shaded-area-circles entrance.distinct-digit-numbers entrance.arithmetic-sum
        entrance.angle-sum-straight-line entrance.venn-region-counts entrance.grid-path-count
        entrance.solid-net-folding entrance.venn-region-counts entrance.best-buy-unit-price
        entrance.figure-pattern-count entrance.paper-folding entrance.gcd-spacing entrance.program-flow-steps
        entrance.range-count-multiples entrance.angle-sum-straight-line entrance.figure-pattern-count
        entrance.table-reading entrance.views-surface-area entrance.ceiling-division-units entrance.chart-two-series
        entrance.views-surface-area''',
    '2562 All Star': '''
        entrance.defined-operation entrance.inequality-bounds entrance.stacked-blocks-volume entrance.gcd-spacing
        entrance.cryptarithm-digits entrance.mean-total-parts entrance.composite-squares-area
        entrance.cryptarithm-digits entrance.range-count-multiples entrance.small-integer-system
        entrance.coin-change-count entrance.small-integer-system entrance.work-rate-people
        entrance.ratio-chain-parts entrance.work-backwards-money entrance.fraction-order-of-operations
        entrance.counting-arrangements entrance.magic-square entrance.pigeonhole-basic entrance.solid-net-folding
        entrance.wire-shapes-perimeter entrance.flip-figures entrance.mean-total-parts
        entrance.tile-shape-enumeration entrance.round-robin-points entrance.cryptarithm-digits
        entrance.tile-shape-enumeration entrance.counting-arrangements entrance.unit-length-counting
        entrance.shaded-area-circles''',
    '2568': '''
        entrance.ratio-chain-parts entrance.ceiling-division-units entrance.compare-large-numbers
        entrance.fraction-of-whole-equation entrance.shape-names-sides entrance.rate-over-time
        entrance.chart-two-series entrance.chart-two-series entrance.square-rectangle-area
        entrance.solid-net-folding entrance.shape-names-sides entrance.arithmetic-pattern-term
        entrance.ceiling-division-units entrance.fraction-of-whole-equation entrance.ratio-chain-parts
        entrance.composite-squares-area entrance.angle-sum-straight-line entrance.triangle-angle-sum
        entrance.figure-pattern-count entrance.remainder-conditions entrance.lcm-meeting-time
        entrance.best-buy-unit-price entrance.taxicab-distance entrance.best-buy-unit-price
        entrance.chart-two-series entrance.fraction-of-whole-equation entrance.solid-net-folding
        entrance.lcm-meeting-time entrance.number-triple-conditions entrance.fraction-of-whole-equation''',
    '2569': '''
        entrance.stacked-blocks-volume entrance.ratio-chain-parts entrance.best-buy-unit-price
        entrance.mean-total-parts entrance.mean-total-parts entrance.solid-net-folding entrance.solid-net-folding
        entrance.rate-over-time entrance.gcd-spacing entrance.range-count-multiples entrance.shape-names-sides
        entrance.work-backwards-money entrance.event-certainty entrance.chart-two-series entrance.mean-total-parts
        entrance.chart-two-series entrance.ratio-chain-parts entrance.remainder-conditions
        entrance.triangle-angle-sum entrance.wire-shapes-perimeter entrance.mean-total-parts entrance.table-reading
        entrance.composite-squares-area entrance.inequality-bounds entrance.figure-pattern-count
        entrance.stacked-blocks-volume entrance.figure-pattern-count entrance.range-count-multiples
        entrance.pigeonhole-basic entrance.count-triangles-figure''',
    '2560': '''
        entrance.overlap-outline entrance.ceiling-division-units entrance.order-of-operations-nested
        entrance.range-count-multiples entrance.percent-change-count entrance.solid-lines-planes
        entrance.compass-arc-centres entrance.composite-squares-area entrance.rate-over-time
        entrance.stacked-blocks-volume entrance.digit-condition-casework entrance.lcm-meeting-time
        entrance.solid-net-folding entrance.wire-shapes-perimeter entrance.mirror-completed-figure
        entrance.triangle-angle-sum entrance.paper-folding entrance.counting-arrangements
        entrance.angle-sum-straight-line entrance.counting-arrangements entrance.table-reading
        entrance.queue-position-count entrance.row-pattern-position entrance.count-squares-figure
        entrance.small-integer-system primary5.find-percent-from-part entrance.mean-total-parts
        entrance.tile-shape-enumeration entrance.logic-deduction entrance.inequality-bounds''',
    '2561': '''
        entrance.angle-sum-straight-line entrance.square-rectangle-area entrance.compass-arc-centres
        entrance.shape-names-sides entrance.tile-shape-enumeration entrance.markup-then-discount
        entrance.fraction-of-whole-equation entrance.triangle-angle-sum entrance.solid-net-folding
        entrance.paper-folding entrance.units-digit-power entrance.gcd-spacing entrance.defined-operation
        entrance.work-rate-people entrance.stacked-blocks-volume entrance.inequality-bounds
        entrance.solid-net-folding entrance.gcd-spacing entrance.wire-shapes-perimeter
        entrance.composite-squares-area entrance.telescoping-product entrance.fraction-of-whole-equation
        entrance.cryptarithm-digits entrance.polygon-diagonals-angle-sum entrance.remainder-conditions
        entrance.views-surface-area entrance.digit-triple-count entrance.chart-two-series entrance.logic-deduction
        entrance.weight-relations''',
    '2562 All Thailand': '''
        entrance.compass-arc-centres entrance.stacked-blocks-volume entrance.composite-squares-area
        entrance.angle-sum-straight-line entrance.lcm-meeting-time entrance.stacked-blocks-volume
        entrance.range-count-multiples entrance.work-rate-people entrance.wire-shapes-perimeter
        entrance.digit-condition-casework entrance.cryptarithm-digits entrance.composite-squares-area
        entrance.fraction-of-remainder entrance.unit-length-counting entrance.clock-hands
        entrance.solve-linear-equation entrance.table-reading entrance.figure-pattern-count
        entrance.chart-two-series entrance.unit-length-counting finance.compound
        entrance.polygon-diagonals-angle-sum entrance.fraction-of-whole-equation entrance.count-triangles-figure
        entrance.gcd-spacing entrance.parallel-tasks-time entrance.arithmetic-table-entry
        entrance.shortest-route-network entrance.program-flow-steps entrance.program-flow-steps''',
    '2563': '''
        entrance.fraction-order-of-operations entrance.shaded-percent-grid entrance.arithmetic-pattern-term
        entrance.capacity-compare entrance.markup-then-discount entrance.square-rectangle-area
        entrance.pictograph-reading entrance.lcm-meeting-time entrance.order-of-operations-nested
        entrance.best-buy-unit-price entrance.clock-elapsed-time entrance.successive-percent-increase
        entrance.solid-net-folding entrance.remainder-conditions entrance.gcd-spacing
        entrance.polygon-diagonals-angle-sum entrance.digit-condition-casework entrance.inequality-bounds
        entrance.stacked-blocks-volume entrance.range-count-multiples entrance.angle-sum-straight-line
        entrance.triangle-angle-sum entrance.views-surface-area entrance.chart-two-series entrance.pipe-fill-rates
        entrance.ratio-chain-parts entrance.calendar-weekday entrance.wire-shapes-perimeter entrance.overlap-outline
        entrance.cryptarithm-digits''',
    '2564': '''
        entrance.order-of-operations-nested entrance.square-rectangle-area entrance.composite-squares-area
        entrance.fraction-order-of-operations entrance.stacked-blocks-volume entrance.stacked-blocks-volume
        entrance.stacked-blocks-volume entrance.percent-categories entrance.composite-squares-area
        entrance.map-directions entrance.angle-sum-straight-line entrance.age-ratio-system entrance.chart-two-series
        entrance.fraction-order-of-operations entrance.gcd-spacing entrance.remainder-conditions
        entrance.figure-pattern-count entrance.chart-two-series entrance.ratio-chain-parts
        entrance.clock-elapsed-time entrance.paper-folding entrance.range-count-multiples
        entrance.counting-arrangements entrance.rate-over-time entrance.arithmetic-sum
        entrance.range-count-multiples entrance.figure-pattern-count entrance.program-flow-steps
        entrance.range-count-multiples entrance.arithmetic-pattern-term''',
    '2565': '''
        entrance.shape-names-sides entrance.weight-relations entrance.angle-sum-straight-line
        entrance.percent-change-count entrance.stacked-blocks-volume entrance.composite-squares-area
        entrance.solid-net-folding entrance.polygon-diagonals-angle-sum entrance.rate-over-time
        entrance.percent-change-count entrance.figure-pattern-count entrance.best-buy-unit-price
        entrance.fraction-of-remainder entrance.range-count-multiples entrance.lcm-meeting-time
        entrance.lcm-meeting-time entrance.ratio-chain-parts entrance.rate-over-time
        entrance.adjacent-colour-sequences entrance.chart-two-series entrance.shaded-area-circles
        entrance.table-reading entrance.best-buy-unit-price entrance.triangle-angle-sum
        entrance.successive-percent-increase entrance.work-rate-people entrance.mean-total-parts
        entrance.periodic-schedule-total entrance.number-triple-conditions entrance.paper-folding''',
    '2566': '''
        entrance.compare-large-numbers entrance.composite-squares-area entrance.pictograph-reading
        entrance.fraction-order-of-operations entrance.ratio-chain-parts entrance.lcm-meeting-time
        entrance.triangle-angle-sum entrance.solid-net-folding entrance.mean-total-parts entrance.percent-categories
        entrance.rate-over-time entrance.scale-reading entrance.percent-categories
        entrance.fraction-order-of-operations entrance.successive-percent-increase entrance.figure-pattern-count
        entrance.composite-squares-area entrance.mirror-completed-figure entrance.percent-categories
        entrance.chart-two-series entrance.stacked-blocks-volume entrance.fraction-of-remainder entrance.gcd-spacing
        entrance.digit-position-sequence entrance.views-surface-area entrance.composite-squares-area
        entrance.logic-deduction entrance.weight-relations entrance.shaded-area-circles entrance.shaded-area-circles''',
    '2567': '''
        entrance.weight-relations entrance.compare-large-numbers entrance.mean-total-parts primary6.discount-rate
        entrance.solid-lines-planes entrance.solid-lines-planes entrance.percent-categories entrance.arithmetic-sum
        entrance.paper-folding entrance.triangle-angle-sum entrance.percent-change-count
        primary5.find-percent-from-part entrance.percent-categories entrance.program-flow-steps
        entrance.inequality-bounds entrance.decode-from-examples entrance.angle-sum-straight-line
        entrance.ratio-chain-parts entrance.meeting-speed-system entrance.square-rectangle-area
        entrance.pie-angle-share entrance.grid-path-count entrance.digit-condition-casework
        entrance.calendar-weekday entrance.percent-categories entrance.number-triple-conditions
        entrance.best-buy-unit-price entrance.counting-arrangements entrance.board-invariant
        entrance.assign-names-permutation''',
}

if __name__ == '__main__':
    apply([('math.' + uid, f'TEDET คณิตศาสตร์ ป.6 ({sat}/{n})') for sat, text in OWN.items()
           for n, joined in enumerate(text.split(), 1) for uid in joined.split('+')], {}, NEW, {})
