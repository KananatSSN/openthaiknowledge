"""Knowledge claims for the O-NET mathematics papers of ม.3 (re-runnable, idempotent).

``mathematics/level/secondary-3/*-O-NET-.3-*.pdf``, claimed by their exam tag ``O-NET คณิตศาสตร์ ม.3 (month year/n)``.

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_onet_m3.py``
"""
from sheet_digestion_pat1_wave1 import apply

# month and year of the exam -> unit(s) of the items in order, without ``math.``
OWN = {
    'ก.พ. 2559': '''
        entrance.gcd-spacing entrance.integer-statements entrance.successive-percent-increase
        entrance.mixed-operations entrance.digit-condition-casework entrance.square-rectangle-area
        entrance.painted-cube-faces preolympiad.cylinder-volume secondary3.square-pyramid-slant-volume
        entrance.angle-bisection-construction entrance.parallel-angle-chase entrance.similar-triangles-ratio
        entrance.triangle-angle-sum entrance.transformations-coordinates entrance.row-pattern-position
        entrance.line-through-point secondary3.exact-linear-system secondary3.number-story-system
        entrance.integer-bounds-inequalities entrance.age-fraction-relations probability.random-experiment
        probability.ordered-pairs probability.draw-together entrance.mean-adjust-total entrance.pie-angle-share
        trig.right-triangle-ratios entrance.count-squares-figure entrance.triple-count-constraint
        entrance.symbol-grid-equations entrance.magic-square''',
    'ก.พ. 2560': '''
        entrance.lcm-meeting-time entrance.fraction-order-of-operations power.laws entrance.ratio-chain-parts
        entrance.prism-net secondary3.rectangular-pyramid-volume entrance.rate-over-time
        entrance.triangle-area-ratio secondary3.cone-radius-height-volume entrance.composite-solid-surface
        entrance.views-surface-area entrance.views-surface-area entrance.triangle-angle-sum
        entrance.pythagoras-figures entrance.transformations-coordinates entrance.similar-triangles-ratio
        entrance.arithmetic-pattern-term entrance.solve-linear-equation linear.word-inequality
        entrance.line-through-point secondary3.number-story-system secondary3.exact-linear-system
        entrance.ratio-chain-parts+linear.word-inequality counting.multiplication probability.draw-together
        entrance.solid-net-folding entrance.legs-count-equation entrance.symbol-grid-equations
        entrance.count-squares-figure probability.draw-together''',
    'ก.พ. 2561': '''
        entrance.fraction-order-of-operations entrance.roots-arithmetic entrance.ratio-chain-parts
        entrance.lcm-meeting-time entrance.coin-count-system linear.word-inequality sequence.patterns
        line.slope-equation entrance.transformations-coordinates entrance.square-circle-radius
        entrance.wire-shapes-perimeter entrance.congruence-reasoning preolympiad.cylinder-volume
        entrance.views-surface-area entrance.views-surface-area entrance.mean-adjust-total
        entrance.mean-median-mode-conditions probability.complement entrance.fraction-inequality-statements
        entrance.fraction-of-remainder entrance.prism-net entrance.algebraic-price entrance.pie-angle-share
        entrance.similar-right-triangles-parallel probability.draw-together''',
    'ก.พ. 2563': '''
        entrance.exponent-laws-m2 entrance.exponent-laws-compare entrance.roots-arithmetic
        entrance.gcd-lcm-statements entrance.ratio-chain-parts preolympiad.cylinder-volume entrance.prism-net
        entrance.views-surface-area entrance.views-surface-area entrance.similar-triangles-ratio
        entrance.transformations-coordinates function.piecewise preolympiad.line-intercepts sequence.patterns
        secondary3.two-item-prices entrance.linear-distribution-equation entrance.pie-angle-share
        entrance.mean-adjust-total probability.sequential-no-replacement probability.classical
        entrance.fraction-order-of-operations entrance.square-rectangle-area entrance.parallel-angle-chase
        entrance.savings-schedule entrance.mean-median-mode-conditions''',
    'ก.พ. 2562': '''
        power.laws entrance.roots-arithmetic entrance.exponent-laws-m2 entrance.gcd-lcm-statements
        entrance.ratio-chain-parts entrance.composite-solid-surface entrance.square-circle-radius
        entrance.transformations-coordinates entrance.transformations-coordinates entrance.congruence-reasoning
        entrance.views-surface-area entrance.views-surface-area secondary3.two-item-prices linear.word-inequality
        sequence.patterns line.slope-equation entrance.mean-total-parts entrance.pie-angle-share
        probability.classical probability.solve-for-count entrance.mixed-number-quantities
        entrance.tank-volume-fraction entrance.mean-median-mode-conditions secondary3.two-item-prices
        entrance.similar-triangles-ratio''',
    'มี.ค. 2564': '''
        entrance.roots-arithmetic quad.discriminant preolympiad.special-products entrance.parabola-from-vertex-point
        entrance.ratio-after-removal entrance.linear-cost-model linear.word-inequality
        secondary3.quadratic-geometric-dimension function.piecewise entrance.transformations-coordinates
        entrance.views-surface-area entrance.composite-solid-surface secondary3.hemisphere-sphere-recast-radius
        entrance.congruence-reasoning entrance.paper-folding entrance.parallel-angle-chase
        entrance.two-observer-elevation entrance.similar-triangles-ratio probability.classical
        entrance.box-plot-quartiles secondary3.two-rate-allocation power.laws entrance.mean-to-median
        entrance.chord-angle-chase entrance.prism-pyramid-volume''',
    'ก.พ. 2565': '''
        entrance.ratio-chain-parts entrance.mean-total-parts entrance.quadratic-substitution-equation
        entrance.parabola-from-vertex-point entrance.table-reading entrance.fence-area-partition
        secondary3.two-item-prices secondary3.quadratic-number-relations entrance.composite-solid-volume
        entrance.composite-solid-surface entrance.similar-triangles-ratio entrance.two-observer-elevation
        entrance.arc-perimeter entrance.transformations-coordinates entrance.mean-adjust-total probability.classical
        entrance.roots-arithmetic entrance.ratio-chain-parts entrance.shaded-area-circles
        entrance.mean-median-mode-conditions''',
    'ก.พ. 2566': '''
        entrance.ratio-chain-parts entrance.large-add-sub entrance.square-rectangle-area
        entrance.parabola-from-vertex-point entrance.percent-categories entrance.table-reading
        entrance.mean-total-parts entrance.ceiling-division-units entrance.hollow-cylinder
        entrance.pyramid-lateral-area entrance.solve-linear-equation entrance.arc-perimeter
        trig.right-triangle-ratios entrance.similar-right-triangles-parallel entrance.mean-to-median
        probability.complement radical.simplify secondary3.number-story-system entrance.pythagoras-figures
        entrance.mean-median-mode-conditions''',
}

if __name__ == '__main__':
    apply([('math.' + uid, f'O-NET คณิตศาสตร์ ม.3 ({sat}/{n})') for sat, text in OWN.items()
           for n, joined in enumerate(text.split(), 1) for uid in joined.split('+')], {}, {}, {})
