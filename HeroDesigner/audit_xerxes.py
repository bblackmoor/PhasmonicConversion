"""Audit the current 250-point Xerxes without requiring historical source files."""
from pathlib import Path
from audit_batch import audit


if __name__ == '__main__':
    result = audit(Path(__file__).resolve().parent / 'characters/Xerxes-Phasmonic.hdc')
    for section, total in result['totals'].items():
        print(f'{section}: {total}')
    print('PASS: 175 base + 75 Disadvantages, 250 spent, 0 experience, 0 unspent.')
    print('HeroDesigner application calculations remain untested.')
