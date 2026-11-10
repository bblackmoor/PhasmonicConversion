"""Validate the current rules and HDC examples as Standard Superheroes."""
from pathlib import Path
import re
import xml.etree.ElementTree as ET

from audit_batch import audit, check
from validate_templates import validate

ROOT = Path(__file__).resolve().parents[1]


def audit_book():
    path = next((ROOT / 'Phasmonic Conversion').glob('01a*/01a*.md'))
    sections = path.read_text(encoding='utf-8').split('\n## ')[1:]
    check(len(sections) == 12, 'Expected all twelve rules examples')
    for section in sections:
        name = section.splitlines()[0]
        before, disadvantages = section.split('| Value | Disadvantage |', 1)
        cells = next(line for line in before.splitlines()
                     if line.startswith('|') and '(' in line).strip('|').split('|')
        values = [tuple(map(int, re.fullmatch(r'\s*(\d+) \((-?\d+)\)\s*', cell).groups()))
                  for cell in cells[:7]]
        toughness = values[2][0]
        costs = [(v - 10) * rate for (v, _), rate in zip(values[:5], (1, 3, 3, 2, 1))]
        costs += [(values[5][0] - (toughness + 2) // 5) * 2,
                  values[6][0] - toughness * 2]
        check(costs == [c for _, c in values], f'Characteristic purchase mismatch: {name}')
        characteristics = int(re.search(r'\*\*(\d+)\*\*', cells[7])[1])
        check(sum(costs) == characteristics, f'Characteristic subtotal differs: {name}')
        abilities = sum(map(int, re.findall(r'^\|\s*(\d+)\s*\|', before, re.M)))
        disads = sum(map(int, re.findall(r'^\|\s*(\d+)\s*\|', disadvantages, re.M)))
        check(characteristics + abilities == 250, f'Purchase total differs: {name}')
        check(disads == 75, f'Disadvantages differ: {name}')
        summary = section.split('**Point summary:**', 1)[1]
        check('**250 Total Character Points**' in summary and 'Base Points: **175**.' in summary,
              f'Printed budget differs: {name}')
        check('Experience: **0**.' in summary and 'Unspent Character Points: **0**.' in summary,
              f'Experience/unspent summary differs: {name}')
        subtotals = re.findall(r'(?:Characteristics|Powers|Skills|Perks|Talents) (\d+)', summary)
        check(sum(map(int, subtotals)) == 250, f'Printed section subtotals differ: {name}')
        print(f'{name}: 250 spent; 175 base + 75 Disadvantages; 0 experience; 0 unspent')


def main():
    validate()
    audit_book()
    paths = sorted((ROOT / 'HeroDesigner/characters').glob('*-Phasmonic.hdc'))
    check(len(paths) == 7, 'Expected all seven HDC examples')
    shared = ET.parse(ROOT / 'HeroDesigner/templates/Phasmonic-Base.hdt').getroot()
    expected_defense = shared.find('CHARACTERISTICS/PD').attrib
    for path in paths:
        audit(path)
        saved = ET.parse(path).getroot()
        check(saved.find('CHARACTERISTICS/PD') is not None, f'Defense missing: {path.name}')
        check(not any(x.tag == 'DEF' or x.get('XMLID') == 'DEF' for x in saved.iter()),
              f'Unsupported custom DEF identifier: {path.name}')
        bases = [x for x in saved.iter('TEMPLATE') if x.find('CHARACTERISTICS/CON') is not None]
        check(len(bases) == 1, f'Expected one embedded shared base: {path.name}')
        check(bases[0].find('CHARACTERISTICS/PD').attrib == expected_defense,
              f'Embedded Defense differs: {path.name}')
    print('PASS: all 19 examples are Standard Superheroes with zero experience and zero unspent points.')
    print('HeroDesigner application loading, displayed totals, and save/reopen still require application testing.')


if __name__ == '__main__':
    main()
