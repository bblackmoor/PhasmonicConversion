"""Apply bounded catalog support for the six batch conversions.

Preserve unrelated template text. May be rerun without duplicating definitions.
"""
from pathlib import Path
import re
import xml.etree.ElementTree as E

P = Path(__file__).resolve().parent / 'templates/Phasmonic-Base.hdt'
text = P.read_text()

def edit_tag(tag, change):
    global text
    pat = re.compile(r'<' + tag + r'\b[^>]*>.*?</' + tag + r'>',re.S)
    matches = list(pat.finditer(text))
    assert len(matches) == 1,(tag,len(matches))
    m = matches[0]
    node = E.fromstring(m.group())
    change(node)
    text = text[:m.start()] + E.tostring(node,encoding='unicode') + text[m.end():]

def define(n, words):
    d = n.find('DEFINITION')
    if d is None:d=E.SubElement(n,'DEFINITION')
    d.text=words

def power(n):
    n.set('USESEND','No')
    for a in list(n.findall('ADDER')):
        if a.get('XMLID') in {'PLUSONEHALFDIE','PLUSONEPIP','MINUSONEPIP'}:n.remove(a)

used = ['NIGHTVISION','POWERDEFENSE','FLIGHT','FIXEDLOCATION','DESOLIDIFICATION',
    'TELEPORTATION','CHANGEENVIRONMENT','LIFESUPPORT','HRRP','DARKNESS','TELEKINESIS',
    'ENERGYBLAST','SUPPRESS','ENTANGLE','MINDCONTROL','RADAR','RADIOPERCEIVETRANSMIT',
    'MENTALDEFENSE','CLAIRSENTIENCE','EGOATTACK','HANDTOHANDATTACK','TELEPATHY',
    'INFRAREDPERCEPTION','RADIOPERCEPTION','FLASHDEFENSE','FLASH','DISPEL',
    'ULTRASONICPERCEPTION','HEALING','CLINGING','ULTRAVIOLETPERCEPTION','TRANSFORM',
    'SWINGING','GLIDING']
for tag in used:edit_tag(tag,power)

def healing(n):
    for m in list(n.findall('MODIFIER')):
        if m.get('XMLID') in {'REGENEXTRATIME','DECREASEDREUSE'}:n.remove(m)
    if not any(a.get('XMLID')=='REGENERATION' for a in n.findall('ADDER')):
        E.SubElement(n,'ADDER',XMLID='REGENERATION',DISPLAY='Regeneration',BASECOST='5')
    define(n,'Phasmonic: 10 points per whole d6. Restore the sum of the dice to Stamina or Character Points lost from one defined ability. The allowance is 6 points per die per target/resource; later loss replenishes it, and it resets after 24 hours. Regeneration (+5) instead restores Standard Effect Stamina automatically and Persistently each Turn, Self Only, without the normal allowance; do not take a second Self Only discount. Healing objects requires Affects Objects (+1/2). Can Heal Limbs and Resurrection remain separate Adders.')
edit_tag('HEALING',healing)

def entangle(n):
    n.find("ADDER[@XMLID='ADDITIONALBODY']").set('DISPLAY','+[LVL] Additional Durability')
    define(n,'Phasmonic: 10 points per die; each die provides fixed 1 Durability and 1 Defense. Do not roll. Additional Durability or Defense costs 5 points per +1. Resolve escape and barrier damage using Chapter Three, not BODY.')
edit_tag('ENTANGLE',entangle)

def hand(n):
    n.set('INPUTLABEL','Damage Type (Normal or Killing)');n.set('OTHERINPUT','Yes')
    # An inherited mandatory HA modifier must contribute no discount.
    for m in n.findall('MODIFIER'):
        if m.get('XMLID')=='HANDTOHANDATTACK':
            m.set('BASECOST','0');m.set('MINCOST','0');m.set('MAXCOST','0')
    define(n,'Phasmonic: 5 points per whole d6, No Range, adds Strength damage. Normal or Killing is fixed when purchased; no HA Limitation discount applies.')
edit_tag('HANDTOHANDATTACK',hand)

def survival(n):
    n.set('MINCOST','3')
    for a in list(n.findall('ADDER')):n.remove(a)
    choice=n.find('CHARACTERISTIC_CHOICE/ITEM')
    choice.set('BASECOST','3');choice.set('MINCOST','3')
    define(n,'Phasmonic: one complete Mind-based Skill covering environments generally, 3 points plus 2 per +1 roll. Unfamiliar environments impose penalties; do not purchase environment categories.')
edit_tag('SURVIVAL',survival)

# Used supply counts and future standard options use the current Phasmonic table.
def charges(n):
    vals={'ONE':-2.5,'TWO':-2,'THREE':-1.5,'FOUR':-1.5,'SIX':-1.25,
        'EIGHT':-1,'TWELVE':-.75,'SIXTEEN':-.5,'THIRTYTWO':0,
        'SIXTYFOUR':0,'ONETWENTYFIVE':0,'TWOFIFTY':0,'FIVEHUNDRED':0,
        'ONETHOUSAND':0,'TWOTHOUSAND':0,'FOURTHOUSAND':0,'EIGHTTHOUSAND':0,'SIXTEENTHOUSAND':0}
    for o in n.findall('OPTION'):
        o.set('BASECOST',str(vals[o.get('XMLID')]))
        if float(o.get('LVLVAL')) >= 250:
            o.attrib.pop('MINCOST',None);o.attrib.pop('MAXCOST',None)
    define(n,'Phasmonic Charges table. Ordinary Standard/Recoverable supply and Clip modifiers cap at zero. Continuing Charges move one price step per duration step, and may become Advantages. Check Boostable/Recoverable, Clips and nonuniform negative price steps against Chapter Three; the engine implementation is not yet verified. The supplied characters use only 8, 12 or 32 Standard Charges and their existing Continuing durations.')
# Only replace the Charges subtree, without reformatting every modifier.
pat=re.compile(r'<MODIFIER\b[^>]*XMLID="CHARGES"[^>]*>.*?</MODIFIER>',re.S)
m=pat.search(text);assert m
n=E.fromstring(m.group());charges(n)
text=text[:m.start()]+E.tostring(n,encoding='unicode')+text[m.end():]

# Killing Strike uses normal d6 formatting but still inflicts Killing Damage.
pat=re.compile(r'<MANEUVER\b[^>]*DISPLAY="Killing Strike"[^>]*>.*?</MANEUVER>',re.S)
m=pat.search(text);assert m
n=E.fromstring(m.group());n.set('DC','2');n.set('KILLING','No');n.set('MAXSTR','0')
n.set('USESEND','No');n.set('EFFECT','[NORMALDC] Killing Strike')
n.set('WEAPONEFFECT','Weapon [WEAPONDC] Killing Strike')
define(n,'Base 2d6 Killing; Strength and Extra Damage Classes add whole normal-sized dice. Use Chapter One damage-doubling limits. KILLING=No selects the normal dice formatter only; the damage type is Killing.')
text=text[:m.start()]+E.tostring(n,encoding='unicode')+text[m.end():]
def sense_adders(n,specs):
    for ident,attributes in specs:
        if n.find("ADDER[@XMLID='"+ident+"']") is None:
            E.SubElement(n,'ADDER',XMLID=ident,**attributes)
edit_tag('INFRAREDPERCEPTION',lambda n:sense_adders(n,[
    ('TELESCOPIC',dict(DISPLAY='Telescopic (+[LVL])',BASECOST='0',LVLCOST='1',LVLVAL='2',LEVELSTART='2',MINVAL='2')),
    ('DISCRIMINATORY',dict(DISPLAY='Discriminatory',BASECOST='5'))]))
edit_tag('ULTRASONICPERCEPTION',lambda n:sense_adders(n,[
    ('INCREASEDARC360',dict(DISPLAY='360-degree arc',BASECOST='5'))]))
edit_tag('CLAIRSENTIENCE',lambda n:sense_adders(n,[
    (ident,dict(DISPLAY=display,BASECOST='10')) for ident,display in
    [('TARGETINGSENSE','Targeting'),('SIGHTGROUP','Sight Group'),
     ('HEARINGGROUP','Hearing Group'),('SMELLGROUP','Smell/Taste Group'),('TOUCHGROUP','Touch Group')]]))
def dedupe_wf(n):
    seen=False
    for a in list(n):
        if a.get('XMLID')=='SMALLARMS':
            if seen:n.remove(a)
            seen=True
edit_tag('WEAPON_FAMILIARITY',dedupe_wf)
P.write_text(text)
E.parse(P)
print('Updated used template definitions')
