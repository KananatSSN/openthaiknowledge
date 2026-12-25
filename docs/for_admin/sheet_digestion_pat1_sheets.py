"""Write ``sheet.json`` for the PAT 1 sheets, Rathcenter edition (re-runnable).

Same method as ``sheet_digestion_wichasaman_sheets.py``, whose ``build`` it uses.

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_pat1_sheets.py 2561 2562 2563``
"""
import sys

from sheet_digestion_wichasaman_sheets import build

FILES = {'2561': '90-PAT1-*-61.pdf', '2562': '91-PAT1-*-62.pdf', '2563': '92-PAT1-*-63.pdf'}

if __name__ == '__main__':
    for year in sys.argv[1:]:
        build(FILES[year], f'pat1_{year}_math')
