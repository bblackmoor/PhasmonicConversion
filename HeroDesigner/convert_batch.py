"""Historical conversion of six supplied HERO 5e characters.

This is the pre-rebalancing migration, not the current Standard Superhero build.
Outputs go to legacy-conversions/ and must not replace the current examples.

This is deliberately bounded to these sources, not a general HDC converter.
Run from any directory; outputs live in characters/. Application testing is pending.
"""
from copy import deepcopy
from pathlib import Path
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
NAMES = ['Grimknight', 'Manticore', 'Nemesis', 'Pulse', 'SAT-YR9', 'Widow']

def note(node, text):
    n = node.find('NOTES')
    if n is None:
        n = ET.SubElement(node, 'NOTES')
    n.text = ((n.text or '') + '\nPhasmonic: ' + text).strip()

def modifier(node, xid, cost, alias, suffix, **attrs):
    m = ET.SubElement(node, 'MODIFIER', XMLID=xid,
        ID=node.get('ID') + suffix, BASECOST=str(cost), LEVELS='0',
        ALIAS=alias, POSITION='-1', MULTIPLIER='1.0',
        INCLUDE_NOTES_IN_PRINTOUT='Yes', **attrs)
    ET.SubElement(m, 'NOTES')
    return m

def convert(source, dest):
    tree = ET.parse(source)
    root = tree.getroot()
    name = source.stem.split(' (')[0]
    if name not in NAMES:
        raise ValueError('Unreviewed source: ' + name)
    root.set('TEMPLATE', 'Phasmonic-Superheroic.hdt')
    chars = root.find('CHARACTERISTICS')
    orig = {x.tag: int(x.get('LEVELS')) for x in chars}
    # Preserve the stronger of intelligence and willpower when merging them.
    chars.find('EGO').set('LEVELS', str(max(orig['INT'], orig['EGO'])))
    defense = deepcopy(chars.find('PD'))
    defense.tag = 'DEF'
    defense.set('XMLID', 'DEF')
    defense.set('ALIAS', 'DEF')
    defense.set('LEVELS', str(max(orig['PD'], orig['ED'])))
    defense.set('POSITION', '10')
    for x in list(chars):
        if x.tag in {'BODY','INT','COM','PD','ED','SPD','REC','END'}:
            chars.remove(x)
    chars.insert(5, defense)
    for tag, label, pos in [('CON','TGH',3),('EGO','MND',4),('PRE','PRE',5),
        ('STUN','STA',11),('RUNNING','Running',12),('SWIMMING','Swimming',13),
        ('LEAPING','Leaping (running horizontal)',14)]:
        chars.find(tag).set('ALIAS', label)
        chars.find(tag).set('POSITION', str(pos))
    for x in root.iter():
        if x.get('CHARACTERISTIC') == 'INT':
            x.set('CHARACTERISTIC', 'EGO')
        if x.get('INPUT') == 'Nanotechnoloy':
            x.set('INPUT', 'Nanotechnology')
    powers = root.find('POWERS')
    for parent in list(root.iter()):
        for x in list(parent):
            xid = x.get('XMLID', x.tag)
            if x.tag == 'MODIFIER' and xid in {'REDUCEDEND','COSTSEND','INCREASEDEND','DOESBODY'}:
                parent.remove(x)
    for x in list(powers.iter()):
        xid = x.get('XMLID', x.tag)
        if xid in {'ARMOR','FORCEFIELD'}:
            points = max(int(x.get('PDLEVELS')), int(x.get('EDLEVELS')))
            x.tag = 'DEF'
            x.set('XMLID', 'DEF')
            x.set('ALIAS', 'Defense')
            x.set('LEVELS', str(points))
            x.set('AFFECTS_PRIMARY', 'No')
            x.set('AFFECTS_TOTAL', 'Yes')
            x.attrib.pop('PDLEVELS', None)
            x.attrib.pop('EDLEVELS', None)
            if xid == 'FORCEFIELD':
                modifier(x, 'NONPERSISTENT', '-0.25', 'Nonpersistent', '91')
            note(x, f'+{points} unified Defense; 2 points per +1 before modifiers.' +
                 (' Constant; turns off when Stunned or unconscious.' if xid == 'FORCEFIELD' else ' Persistent.'))
        elif xid in {'ENERGYBLAST','EGOATTACK'}:
            x.set('INPUT', 'Normal' if xid == 'ENERGYBLAST' else 'Human')
            if xid == 'EGOATTACK':
                x.set('ALIAS', 'Mental Attack')
            note(x, 'Normal Stamina damage; no END cost.')
        elif xid in {'RKA','HKA'}:
            dc = int(x.get('LEVELS')) * 3
            for a in list(x.findall('ADDER')):
                if a.get('XMLID') in {'PLUSONEPIP','PLUSONEHALFDIE','MINUSONEPIP'}:
                    dc += {'PLUSONEPIP':1, 'PLUSONEHALFDIE':2, 'MINUSONEPIP':-1}[a.get('XMLID')]
                    x.remove(a)
            new = 'ENERGYBLAST' if xid == 'RKA' else 'HANDTOHANDATTACK'
            x.set('XMLID', new)
            x.set('ALIAS', 'Energy Blast' if xid == 'RKA' else 'Hand-To-Hand Attack')
            x.set('INPUT', 'Killing')
            x.set('LEVELS', str(dc))
            note(x, f'{dc}d6 base Killing Stamina damage, 5 points per die. ' +
                 ('Strength adds normally; No Range is intrinsic, without a discount.' if xid == 'HKA' else
                  'Does BODY removed: Killing Damage is the damage type, not a paid Advantage. Retains the defined NND defense; GM approval is required for Killing NND.'))
        elif xid == 'HEALING':
            x.set('INPUT', 'Stamina')
            note(x, 'Activated Healing restores Stamina by the sum of the dice. This is not Regeneration; no automatic healing was present in the source.')
        elif xid == 'TELESCOPIC':
            x.set('LEVELS','2')
            x.set('LVLCOST','1.0'); x.set('LVLVAL','2.0')
            x.set('ALIAS','Telescopic (+2)')
            note(x, 'One complete +2 Telescopic purchase for 1 point; replaces the source odd +1 increment.')
        elif xid == 'ENTANGLE':
            n = x.get('LEVELS')
            note(x, f'{n} Durability and {n} Defense, fixed; do not roll BODY.')
        elif xid == 'TRANSFORM':
            for m in x.findall('MODIFIER'):
                if m.get('XMLID') == 'LIMITEDTARGET':
                    m.set('XMLID', 'LIMITEDPOWER')
                    m.set('ALIAS', 'Limited Power')
                    m.set('OPTION', '3')
                    m.set('OPTIONID', '3')
                    m.set('OPTION_ALIAS', 'Only clothing being worn')
                    m.set('COMMENTS', 'Only clothing being worn')
            x.find('ADDER').set('OPTION_ALIAS', 'another use of this Power')
            note(x, 'Cosmetic clothing change only; reversal by another use. No functional armor or equipment is created. Normal Transform action.')
        elif x.tag == 'MODIFIER' and xid == 'MEGASCALE':
            x.set('SCALE',x.get('SCALE','').replace('1"','1 hex'))
        if x.tag == 'MODIFIER' and xid == 'CHARGES':
            # The Phasmonic supply table doubles the source's ordinary counts.
            old = x.get('OPTIONID')
            options = {'FOUR':('EIGHT',8,-1), 'SIX':('TWELVE',12,-.75),
                       'SIXTEEN':('THIRTYTWO',32,0)}
            opt, count, cost = options[old]
            x.set('OPTION',opt); x.set('OPTIONID',opt)
            x.set('OPTION_ALIAS',str(count)); x.set('BASECOST',str(cost))
            note(x, f'{count} Charges. Continuing duration, if any, is unchanged; all recover daily outside danger.')
            ending={'1551888396904':'Ends if the breathing apparatus is removed',
                    '1551892077881':'Ends if dispersed by strong wind',
                    '1563565434953':'Ends if the foam is washed away or dispersed'}
            # The foam entry is keyed by its owning Power below.
            if x.get('ID') in ending:x.set('COMMENTS',ending[x.get('ID')])
    if name == 'Manticore':
        foam=next(x for x in powers if x.get('ID')=='1563565434953')
        foam.find("MODIFIER[@XMLID='CHARGES']").set('COMMENTS','Ends if the foam is washed away or dispersed')
    if name == 'Grimknight':
        reductions = [x for x in powers if x.get('XMLID') == 'DAMAGEREDUCTION']
        keep = reductions[0]
        keep.set('OPTION','LVL50NORMAL'); keep.set('OPTIONID','LVL50NORMAL')
        keep.set('OPTION_ALIAS','Damage Reduction, 50%')
        keep.set('BASECOST','60.0')
        keep.set('INPUT','Stamina damage')
        note(keep, 'One unified 50% reduction replaces both Physical and Energy purchases, for 60 Active Points and 34 Real Points after the existing -3/4 Limitations. Apply once after Defense; retain the ferrous-material exception and OIF. Phasmonic also applies it to NND/AVLD Stamina damage after their defenses.')
        powers.remove(reductions[1])
    if name == 'Manticore':
        powers.remove(next(x for x in powers if x.get('XMLID') == 'ENDURANCERESERVE'))
        ec = powers.find('ELEMENTAL_CONTROL')
        ec.set('BASECOST','20.0')
        note(ec, '20-point base; Defense and Flight each have 40 Active Points. Removed END Reserve and reserve Recovery because all powers are resource-free unless Charges limit them.')
    if name == 'SAT-YR9':
        ec = powers.find('ELEMENTAL_CONTROL')
        ec.set('BASECOST','4.0')
        note(ec, '4-point base, reduced from 5 because Ultrasonic Perception with 360-degree perception has 8 Active Points. All five slots qualify.')
        note(chars.find('SWIMMING'), 'Retained 0 Swimming as the existing Cannot Swim Physical Limitation explicitly establishes this character-specific exception to the usual 1-hex minimum.')
        for m in root.find('MARTIALARTS'):
            if m.get('ALIAS') == 'Killing Strike':
                m.set('DC','2'); m.set('MAXSTR','0'); m.set('KILLING','No')
                m.set('EFFECT','[NORMALDC] Killing Strike')
                m.set('WEAPONEFFECT','Weapon [WEAPONDC] Killing Strike')
                note(m, 'Base 2d6 Killing plus two Extra Damage Classes = base 4d6; STR 20 adds 4d6, for 8d6 Killing. Uses normal-damage dice formatting; damage type remains Killing. Maximum is twice the 4d6 base.')
    if name == 'Pulse':
        survival = next(x for x in root.find('SKILLS') if x.get('XMLID') == 'SURVIVAL')
        for a in list(survival.findall('ADDER')):
            survival.remove(a)
        survival.set('BASECOST','3.0')
        note(survival, 'Survival is one complete Mind-based Skill, 3 points; urban expertise remains background, not a separate environment purchase.')
    # Use the already-supported custom Defense characteristic for Combat Luck,
    # avoiding HeroDesigner's hard-coded additions to removed PD and ED.
    for talent in list(root.find('TALENTS')):
        if talent.get('XMLID') == 'COMBAT_LUCK':
            root.find('TALENTS').remove(talent)
            n = int(talent.get('LEVELS'))
            talent.tag = 'DEF'; talent.set('XMLID','DEF')
            talent.set('ALIAS','Defense'); talent.set('NAME','Combat Luck')
            talent.set('LEVELS',str(n*3))
            talent.set('AFFECTS_PRIMARY','No'); talent.set('AFFECTS_TOTAL','Yes')
            talent.set('QUANTITY','1')
            hard = modifier(talent,'HARDENED','0','Hardened','92')
            hard.set('LEVELS','1')
            modifier(talent,'LIMITEDPOWER','-0.25','Limited Power','93',OPTION='2',OPTIONID='2',
                OPTION_ALIAS='Combat Luck restrictions',COMMENTS='Not asleep, unconscious, Stunned, accepting an attack, or knowingly injuring oneself; PER Roll may be required when Surprised')
            note(talent, f'{n} purchases of Combat Luck: +{n*3} Hardened unified Defense, {n*6} points. Conditional Defense; subtract it whenever Combat Luck does not apply.')
            powers.append(talent)
    info = root.find('CHARACTER_INFO')
    n = info.find('NOTES5')
    if n is None:
        n = ET.SubElement(info,'NOTES5')
    summary = (f'PHASMONIC CONVERSION: {name}. MND uses the higher original INT/EGO score; '
        'purchased DEF uses the higher original PD/ED purchase. Removed BODY, INT, COM, SPD, REC and END. '
        'Retained original identity, biography, Disadvantages, and point budget. '
        'Keep all HDC and HDT files together; manually choose Phasmonic-Superheroic.hdt if prompted. '
        'Application loading, displayed totals, and save/reopen remain untested. See Batch-Conversion.md for costs and decisions.')
    n.text = ((n.text or '') + '\n\n' + summary).strip()
    ET.indent(tree,space='  ')
    dest.parent.mkdir(parents=True,exist_ok=True)
    tree.write(dest,encoding='UTF-8',xml_declaration=True)

if __name__ == '__main__':
    for name in NAMES:
        source = HERE / 'characters/source' / (name + ('.hdc' if name == 'SAT-YR9' else ' (bblackmoor).hdc'))
        convert(source,HERE / 'characters/legacy-conversions' / (name + '-Phasmonic.hdc'))
        print('Converted',name)


