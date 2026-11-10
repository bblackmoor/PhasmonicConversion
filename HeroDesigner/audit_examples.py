"""Validate the current rules and HDC examples as Standard Superheroes."""
from pathlib import Path
import re
import json
import xml.etree.ElementTree as ET

from audit_batch import audit, check
from validate_templates import validate

ROOT = Path(__file__).resolve().parents[1]


def audit_book():
    path = next((ROOT / 'Phasmonic Conversion').glob('01a*/01a*.md'))
    sections = path.read_text(encoding='utf-8').split('\n## ')[1:]
    check(len(sections) == 19, 'Expected all nineteen rules examples')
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
        abilities = sum(map(int, re.findall(r'^\|\s*(-?\d+)\s*\|', before, re.M)))
        disads = sum(map(int, re.findall(r'^\|\s*(-?\d+)\s*\|', disadvantages, re.M)))
        check(characteristics + abilities == 250, f'Purchase total differs: {name}')
        check(disads == 75, f'Disadvantages differ: {name}')
        summary = section.split('**Point summary:**', 1)[1]
        check('**250 Total Character Points**' in summary and 'Base Points: **175**.' in summary,
              f'Printed budget differs: {name}')
        check('Experience: **0**.' in summary and 'Unspent Character Points: **0**.' in summary,
              f'Experience/unspent summary differs: {name}')
        subtotals = re.findall(r'(?:Characteristics|Powers|Skills|Perks|Talents|Martial Arts) (\d+)', summary)
        check(sum(map(int, subtotals)) == 250, f'Printed section subtotals differ: {name}')
        print(f'{name}: 250 spent; 175 base + 75 Disadvantages; 0 experience; 0 unspent')


def main():
    validate()
    audit_book()
    paths = sorted((ROOT / 'HeroDesigner/characters').glob('*-Phasmonic.hdc'))
    check(len(paths) == 19, 'Expected all nineteen HDC examples')
    shared = ET.parse(ROOT / 'HeroDesigner/templates/Phasmonic-Base.hdt').getroot()
    expected_defense = shared.find('CHARACTERISTICS/PD').attrib
    results={}
    for path in paths:
        results[path.name]=audit(path)
        saved = ET.parse(path).getroot()
        check(saved.find('CHARACTERISTICS/PD') is not None, f'Defense missing: {path.name}')
        check(not any(x.tag == 'DEF' or x.get('XMLID') == 'DEF' for x in saved.iter()),
              f'Unsupported custom DEF identifier: {path.name}')
        bases = [x for x in saved.iter('TEMPLATE') if x.find('CHARACTERISTICS/CON') is not None]
        check(len(bases) == 1, f'Expected one embedded shared base: {path.name}')
        check(bases[0].find('CHARACTERISTICS/PD').attrib == expected_defense,
              f'Embedded Defense differs: {path.name}')
    sections={s.splitlines()[0]:s for s in next((ROOT/'Phasmonic Conversion').glob('01a*/01a*.md')).read_text().split('\n## ')[1:]}
    mapped=[]
    for filename in ['Rulebook-Mapping.json','HDC-Rulebook-Mapping.json']:
        mapped+=json.loads((ROOT/'HeroDesigner/characters'/filename).read_text())
    check(len(mapped)==19 and {m['name'] for m in mapped}==set(sections),'Counterpart manifest must cover every character')
    for character in mapped:
        result=results[character['file']]
        saved=ET.parse(ROOT/'HeroDesigner/characters'/character['file']).getroot()
        bought={x.tag:int(x.get('LEVELS')) for x in saved.find('CHARACTERISTICS')}
        scores=[10+bought[x] for x in ['STR','DEX','CON','EGO','PRE']]
        scores += [(scores[2]+2)//5+bought['PD'],2*scores[2]+bought['STUN']]
        printed_line=next(line for line in sections[character['name']].splitlines() if line.startswith('|') and re.search(r'\d+ \(-?\d+\)',line))
        printed_scores=[int(x) for x in re.findall(r'(\d+) \(-?\d+\)',printed_line)]
        check(scores==printed_scores,'Counterpart Characteristics differ: '+character['name'])
        pre,post=sections[character['name']].split('| Value | Disadvantage |',1)
        for section,body in [('ABILITIES',pre),('DISADVANTAGES',post)]:
            printed=[(int(cost),text.replace('**','').strip()) for cost,text in re.findall(r'^\|\s*(-?\d+)\s*\|\s*(.*?)\s*\|$',body,re.M)]
            source=[(row['cost'],row['text'].replace('**','').strip()) for row in character['entries'] if row['section']==section]
            # Renderer normalizes spelling and singular units in displayed text.
            normalize=lambda t:t.replace('1 hexes','1 hex').replace('machinguns','machineguns').replace('Second Cless','Second Class').replace('Healed back by: ;','Reversed by another use;')
            check([(c,normalize(t)) for c,t in printed]==[(c,normalize(t)) for c,t in source], 'Printed purchases changed: '+character['name'])
        for row in character['entries']:
            check(result['purchase_costs'][row['id']]==row['cost'],'Counterpart purchase cost differs: '+character['name']+' '+row['text'])
    print('PASS: nineteen characters each have matching rules and HDC counterparts, with zero experience or unspent points.')
    print('HeroDesigner application loading, displayed totals, and save/reopen still require application testing.')


if __name__ == '__main__':
    main()
