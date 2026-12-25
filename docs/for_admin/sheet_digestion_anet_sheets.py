"""Write ``sheet.json`` for the A-NET คณิตศาสตร์ sheets, Rathcenter edition (re-runnable).

Same method as ``sheet_digestion_wichasaman_sheets.py``, whose ``build`` it uses.

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_anet_sheets.py 2549 2550 2551 2552``
"""
import sys

from sheet_digestion_wichasaman_sheets import build

if __name__ == '__main__':
    for year in sys.argv[1:]:
        build(f'*-A-NET-{year}.pdf', f'anet_{year}_math', 'mathematics/level/unspecified-level')
