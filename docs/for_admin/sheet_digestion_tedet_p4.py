"""Knowledge claims for the TEDET mathematics papers of ป.4 (re-runnable, idempotent).

``mathematics/level/secondary-*/*-TEDET*.pdf``, claimed by their exam tag ``TEDET คณิตศาสตร์ ป.4 (year/n)``.

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_tedet_p4.py``
"""
from sheet_digestion_pat1_wave1 import apply

NEW = {}

# year of the test -> unit(s) of the items in order, without ``math.``
OWN = {
    '2557': '''
        entrance.place-value-digit-values entrance.mixed-operations entrance.mixed-operations entrance.large-add-sub
        entrance.polygon-diagonals-angle-sum entrance.mixed-operations entrance.arithmetic-pattern-term
        entrance.fraction-of-remainder entrance.clock-elapsed-time entrance.wire-shapes-perimeter
        entrance.triangle-angle-sum entrance.mixed-operations entrance.capacity-compare entrance.cryptarithm-digits
        entrance.shape-names-sides entrance.distinct-digit-numbers entrance.chart-two-series
        entrance.weight-relations entrance.small-integer-system entrance.angle-sum-straight-line
        entrance.square-rectangle-area entrance.figure-pattern-count entrance.rate-over-time entrance.gcd-spacing
        entrance.triangle-angle-sum entrance.remainder-conditions entrance.digit-condition-casework
        entrance.work-backwards-money entrance.count-triangles-figure entrance.row-pattern-position''',
    '2558': '''
        entrance.place-value-digit-values entrance.compare-large-numbers entrance.large-add-sub
        entrance.distinct-digit-numbers entrance.inequality-bounds entrance.mixed-operations
        entrance.mixed-operations entrance.unit-length-counting entrance.count-squares-figure
        entrance.clock-elapsed-time entrance.solve-linear-equation entrance.gcd-spacing
        entrance.polygon-diagonals-angle-sum entrance.square-rectangle-area entrance.remainder-conditions
        entrance.arithmetic-pattern-term entrance.polygon-diagonals-angle-sum entrance.clock-hands
        entrance.work-rate-people entrance.rate-over-time entrance.digit-condition-casework
        entrance.legs-count-equation entrance.remainder-conditions entrance.triangle-angle-sum
        entrance.train-passing entrance.count-triangles-figure entrance.clock-elapsed-time
        entrance.triangle-angle-sum entrance.fraction-of-whole-equation entrance.magic-square''',
    '2559': '''
        entrance.compare-large-numbers entrance.grid-pattern-relation entrance.calendar-weekday
        entrance.decode-from-examples entrance.board-move-count entrance.angle-sum-straight-line
        entrance.inequality-bounds entrance.chart-two-series entrance.defined-operation
        entrance.unit-length-counting entrance.row-pattern-position entrance.max-intersections
        entrance.arithmetic-sum entrance.latin-square-fill entrance.views-surface-area
        entrance.distinct-digit-numbers entrance.grid-pattern-relation entrance.logic-deduction
        entrance.wire-shapes-perimeter entrance.cryptarithm-digits entrance.small-integer-system
        entrance.ceiling-division-units entrance.paper-folding entrance.ceiling-division-units
        entrance.board-invariant entrance.meeting-speed-system entrance.flip-figures entrance.shortest-route-network
        entrance.parallel-tasks-time entrance.program-flow-steps''',
    '2562 All Star': '''
        entrance.integer-part-division entrance.remainder-conditions entrance.train-passing
        entrance.composite-squares-area entrance.stacked-blocks-volume entrance.square-rectangle-area
        entrance.clock-elapsed-time entrance.weight-relations entrance.work-rate-people entrance.cryptarithm-digits
        entrance.calendar-weekday entrance.round-robin-points entrance.distinct-digit-numbers
        entrance.scoring-equation entrance.small-integer-system entrance.views-surface-area
        entrance.tile-shape-enumeration entrance.figure-pattern-count entrance.digit-condition-casework
        entrance.calendar-weekday entrance.pipe-fill-rates entrance.defined-operation entrance.units-digit-power
        entrance.small-integer-system entrance.row-pattern-position entrance.tile-shape-enumeration
        entrance.clock-hands entrance.arithmetic-table-entry entrance.coin-change-count entrance.pigeonhole-basic''',
    '2568': '''
        entrance.overlap-outline entrance.stacked-blocks-volume entrance.chart-two-series entrance.mixed-operations
        entrance.clock-elapsed-time entrance.mixed-operations entrance.flip-figures entrance.weight-relations
        entrance.compare-large-numbers entrance.large-add-sub entrance.clock-elapsed-time entrance.weight-relations
        entrance.mixed-operations entrance.rate-over-time entrance.clock-elapsed-time entrance.chart-two-series
        entrance.chart-two-series entrance.defined-operation entrance.ceiling-division-units entrance.arithmetic-sum
        entrance.pictograph-reading entrance.place-value-digit-values entrance.place-value-digit-values
        entrance.overlap-outline entrance.coin-change-count entrance.paper-folding entrance.logic-deduction
        entrance.wire-shapes-perimeter entrance.coin-change-count entrance.distinct-digit-numbers''',
    '2569': '''
        entrance.mixed-operations entrance.capacity-compare entrance.unit-length-counting
        entrance.ceiling-division-units entrance.arithmetic-pattern-term entrance.clock-elapsed-time
        entrance.pictograph-reading entrance.table-reading entrance.mixed-operations entrance.stacked-blocks-volume
        entrance.clock-elapsed-time entrance.clock-elapsed-time entrance.ceiling-division-units
        entrance.venn-region-counts entrance.fraction-of-whole-equation entrance.small-integer-system
        entrance.board-move-count entrance.flow-splitting entrance.coin-change-count entrance.logic-deduction
        entrance.inequality-bounds entrance.calendar-weekday entrance.scoring-equation entrance.latin-square-fill
        entrance.digit-condition-casework entrance.figure-pattern-count entrance.coin-change-count
        entrance.table-reading entrance.small-integer-system entrance.counting-arrangements''',
    '2560': '''
        entrance.solve-linear-equation entrance.digit-condition-casework entrance.clock-hands entrance.gcd-spacing
        entrance.grid-pattern-relation entrance.wire-shapes-perimeter entrance.scale-reading entrance.table-reading
        entrance.pictograph-reading entrance.unit-length-counting entrance.inequality-bounds
        entrance.cryptarithm-digits entrance.clock-elapsed-time entrance.counting-arrangements
        entrance.arithmetic-pattern-term entrance.flip-figures entrance.views-surface-area
        entrance.row-pattern-position entrance.paper-folding entrance.flip-figures entrance.venn-region-counts
        entrance.row-pattern-position entrance.stacked-blocks-volume entrance.decode-from-examples
        entrance.assign-names-permutation entrance.compass-arc-centres entrance.digit-condition-casework
        entrance.capacity-compare entrance.paper-folding entrance.arithmetic-pattern-term''',
    '2561': '''
        entrance.shape-names-sides entrance.mirror-completed-figure entrance.inequality-bounds
        entrance.chart-two-series entrance.compass-arc-centres entrance.views-surface-area
        entrance.decode-from-examples entrance.angle-sum-straight-line entrance.compare-large-numbers
        entrance.large-add-sub entrance.compare-large-numbers entrance.arithmetic-pattern-term
        entrance.range-count-multiples entrance.integer-part-division entrance.best-buy-unit-price
        entrance.clock-elapsed-time entrance.latin-square-fill entrance.mean-total-parts entrance.grid-path-count
        entrance.table-reading entrance.round-robin-points entrance.rate-over-time entrance.grid-pattern-relation
        entrance.task-scheduling entrance.tile-shape-enumeration entrance.number-triple-conditions
        entrance.gcd-spacing entrance.angle-sum-straight-line entrance.calendar-weekday entrance.weight-relations''',
    '2562 All Thailand': '''
        entrance.legs-count-equation entrance.compare-large-numbers entrance.large-add-sub entrance.rate-over-time
        entrance.clock-hands entrance.capacity-compare entrance.clock-elapsed-time entrance.place-value-digit-values
        entrance.fraction-of-whole-equation entrance.pictograph-reading entrance.place-value-digit-values
        entrance.arithmetic-pattern-term entrance.scale-reading entrance.inequality-bounds
        entrance.compass-arc-centres entrance.shape-names-sides entrance.weight-relations
        entrance.fraction-of-remainder entrance.mean-total-parts entrance.calendar-weekday
        entrance.count-squares-figure entrance.composite-squares-area entrance.wire-shapes-perimeter
        entrance.weight-relations entrance.counting-arrangements entrance.max-intersections
        entrance.assign-names-permutation entrance.unit-length-counting entrance.arithmetic-sum
        entrance.program-flow-steps''',
    '2563': '''
        entrance.solve-linear-equation entrance.capacity-compare entrance.weight-relations
        entrance.best-buy-unit-price entrance.mirror-completed-figure entrance.weight-relations
        entrance.pipe-fill-rates entrance.clock-elapsed-time entrance.chart-two-series entrance.calendar-weekday
        entrance.wire-shapes-perimeter entrance.count-squares-figure entrance.fraction-order-of-operations
        entrance.inequality-bounds entrance.cryptarithm-digits entrance.integer-part-division
        entrance.weight-relations entrance.meeting-speed-system entrance.pictograph-reading
        entrance.digit-condition-casework entrance.figure-pattern-count entrance.digit-condition-casework
        entrance.small-integer-system entrance.fraction-of-whole-equation entrance.clock-hands
        entrance.units-digit-power entrance.venn-region-counts entrance.board-move-count
        entrance.arithmetic-pattern-term entrance.counting-arrangements''',
    '2564': '''
        entrance.order-of-operations-nested entrance.row-pattern-position entrance.pictograph-reading
        entrance.integer-part-division entrance.weight-relations entrance.integer-part-division
        entrance.unit-length-counting entrance.age-ratio-system entrance.scale-reading entrance.rate-over-time
        entrance.remainder-conditions entrance.remainder-conditions entrance.arithmetic-pattern-term
        entrance.clock-elapsed-time entrance.round-robin-points entrance.remainder-conditions
        entrance.small-integer-system entrance.digit-condition-casework entrance.capacity-compare
        entrance.ceiling-division-units entrance.best-buy-unit-price entrance.clock-elapsed-time
        entrance.weight-relations entrance.figure-pattern-count entrance.calendar-weekday entrance.age-ratio-system
        entrance.compare-large-numbers entrance.pipe-fill-rates entrance.place-value-digit-values
        entrance.coin-change-count''',
    '2565': '''
        entrance.compare-large-numbers entrance.weight-relations entrance.pictograph-reading
        entrance.compare-large-numbers entrance.table-reading entrance.flip-figures entrance.pictograph-reading
        entrance.chart-two-series entrance.capacity-compare entrance.tile-shape-enumeration
        entrance.decode-from-examples entrance.magic-square entrance.cryptarithm-digits entrance.pictograph-reading
        entrance.unit-length-counting entrance.fraction-order-of-operations entrance.flip-figures
        entrance.meeting-speed-system entrance.clock-elapsed-time entrance.clock-elapsed-time
        entrance.digit-condition-casework entrance.integer-part-division entrance.coin-count-system
        entrance.logic-deduction entrance.pigeonhole-basic entrance.wire-shapes-perimeter
        entrance.multiplier-pattern-terms entrance.map-directions entrance.range-count-multiples
        entrance.logic-deduction''',
    '2566': '''
        entrance.work-backwards-money entrance.capacity-compare entrance.integer-part-division
        entrance.shape-names-sides entrance.unit-length-counting entrance.ceiling-division-units
        entrance.best-buy-unit-price entrance.block-fraction-sum entrance.digit-condition-casework
        entrance.pictograph-reading entrance.scale-reading entrance.clock-elapsed-time
        entrance.composite-squares-area entrance.fraction-order-of-operations entrance.table-reading
        entrance.pictograph-reading entrance.chart-two-series entrance.rate-over-time entrance.small-integer-system
        entrance.unit-length-counting entrance.arithmetic-sum entrance.tile-shape-enumeration
        entrance.digit-position-sequence entrance.magic-square entrance.remainder-conditions
        entrance.arithmetic-pattern-term entrance.figure-pattern-count entrance.digit-condition-casework
        entrance.clock-hands entrance.table-reading''',
    '2567': '''
        entrance.weight-relations entrance.row-pattern-position entrance.assign-names-permutation
        entrance.inequality-bounds entrance.table-reading entrance.markup-then-discount entrance.scale-reading
        entrance.shape-names-sides entrance.pictograph-reading entrance.paper-folding entrance.ratio-chain-parts
        entrance.units-digit-power entrance.scale-reading entrance.digit-condition-casework
        entrance.chart-two-series entrance.unit-length-counting entrance.digit-condition-casework
        entrance.range-count-multiples entrance.calendar-weekday entrance.legs-count-equation
        entrance.clock-elapsed-time entrance.pictograph-reading entrance.small-integer-system
        entrance.defined-operation entrance.table-reading entrance.square-rectangle-area
        entrance.digit-position-sequence entrance.digit-triple-count entrance.figure-pattern-count
        entrance.program-flow-steps''',
}

if __name__ == '__main__':
    apply([('math.' + uid, f'TEDET คณิตศาสตร์ ป.4 ({sat}/{n})') for sat, text in OWN.items()
           for n, joined in enumerate(text.split(), 1) for uid in joined.split('+')], {}, NEW, {})
