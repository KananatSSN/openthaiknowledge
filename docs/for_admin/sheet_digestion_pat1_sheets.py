"""Write ``sheet.json`` for the PAT 1 sheets, Rathcenter edition (re-runnable).

Same method as ``sheet_digestion_wichasaman_sheets.py``, whose ``build`` it uses.

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_pat1_sheets.py 2561 2559_mar …``
"""
import sys

from sheet_digestion_wichasaman_sheets import build

FILES = {'2552_mar': '71-PAT1-*-52.pdf', '2552_jul': '72-PAT1-*-52.pdf', '2552_oct': '73-PAT1-*-52.pdf',
         '2553_mar': '74-PAT1-*-53.pdf', '2553_jul': '75-PAT1-*-53.pdf', '2553_oct': '76-PAT1-*-53.pdf',
         '2554_mar': '77-PAT1-*-54.pdf', '2554_dec': '78-PAT1-*-54.pdf', '2555_mar': '79-PAT1-*-55.pdf',
         '2555_oct': '80-PAT1-*-55.pdf', '2556_mar': '81-PAT1-*-56.pdf', '2557_mar': '82-PAT1-*-57.pdf',
         '2557_apr': '83-PAT1-*-57.pdf', '2557_nov': '84-PAT1-*-57.pdf', '2558_mar': '85-PAT1-*-58.pdf',
         '2558_oct': '86-PAT1-*-58.pdf', '2559_mar': '87-PAT1-*-59.pdf', '2559_oct': '88-PAT1-*-59.pdf',
         '2560': '89-PAT1-*-60.pdf', '2561': '90-PAT1-*-61.pdf', '2562': '91-PAT1-*-62.pdf', '2563': '92-PAT1-*-63.pdf'}

if __name__ == '__main__':
    for sitting in sys.argv[1:]:
        build(FILES[sitting], f'pat1_{sitting}_math')
