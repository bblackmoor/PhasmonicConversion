"""Generate rulebook-style write-ups of the seven original HDC examples.

Costs and descriptions are read from the saved purchases and shared definitions.
The export is delimited so repeated runs replace these seven sections only.
"""
from copy import deepcopy
from fractions import Fraction
from math import ceil
from pathlib import Path
import json
import re
import xml.etree.ElementTree as E
import audit_batch as a

HERE=Path(__file__).resolve().parent
BOOK=next((HERE.parent/'Phasmonic Conversion').glob('01a*/01a*.md'))
NAMES=['Grimknight','Manticore','Nemesis','Pulse','SAT-YR9','Widow','Xerxes']
START='<!-- BEGIN HERO DESIGNER EXAMPLES -->'
END='<!-- END HERO DESIGNER EXAMPLES -->'
CONCEPTS={
'Grimknight':'A New York prosecutor and heir to a faerie bloodline whose supernatural strength and mantle support his work as a vigilante.',
'Manticore':'An internationally famous performer and celebrity scientist who takes a heavily armed jet wing and armored suit into battle.',
'Nemesis':'A burned spy and private investigator whose psychic abilities make him an effective, reluctant defender of people in trouble.',
'Pulse':'A cynical young DJ whose electrokinesis produces lightning, interference, electrostatic flight, and protection against electrical attacks.',
'SAT-YR9':'An android infiltrator and assassin whose sensory systems, self-repair, martial training, and curiosity make her more than a weapon.',
'Widow':'A forensic scientist whose augmented identity combines great strength, climbing, web-like restraints, and gliding movement.',
'Xerxes':'A visitor from the thirty-first century who combines psionics, advanced clothing, compact sensors, and scientific training with private investigation.'}
COMBAT={
'Grimknight':'Strength 50 delivers 10d6 Normal Damage. Natural Defense 7; the mantle reduces remaining damage by 25%, except against ferrous material.',
'Manticore':'Defense 23 in the armor. Laser machineguns inflict 12d6 Normal Damage; Flight is 20 hexes per Phase.',
'Nemesis':'Defense 12 when Combat Luck applies. Mental Attack rolls 6d6 against Mental Defense. Brain Aneurysm is a Killing NND with its listed defense.',
'Pulse':'Defense 7 normally, 20 with Electrostatic Sphere, and 40 against electricity while both defensive Powers apply. Lightning Strike rolls 12d6 Normal Damage.',
'SAT-YR9':'Defense 10 with Android Body, or 13 with Combat Luck as well. Killing Strike rolls 10d6 Killing Damage, including Strength and the three Extra Damage Classes.',
'Widow':'Defense 16 with her protective costume. Augmented Strike reaches its 12d6 Normal Damage doubling limit with Strength.',
'Xerxes':'Defense 17 in Versatex clothing. Telekinetic Strike rolls 10d6 Normal Damage; Psionic Blast rolls 5d6 against Mental Defense.'}


def fmt(v):
 v=Fraction(v)
 v=abs(v)
 if v.denominator==1:return str(v.numerator)
 whole=v.numerator//v.denominator;remainder=v-whole
 return (str(whole)+' ' if whole else '')+str(remainder)


def details(n,d,kind='ADDER'):
 out=[]
 for x in n.findall(kind):
  xd=a.moddef(x,d) if kind=='MODIFIER' else a.childdef(d,n,a.xid(x))
  attrs=a.attrs(xd,x);label=x.get('COMMENTS') or x.get('INPUT') or attrs.get('DISPLAY') or a.xid(x)
  # Substitute the selected option, preserving the meaning of the parent control.
  if x.get('OPTIONID'):
   parent=xd.get('DISPLAY','')
   selected=attrs.get('DISPLAY','')
   label=selected if parent==selected or parent in ['Focus','Circumstances','Intensity Is','Appearance','Recognized','Situation Is','Concealability','Reaction','Sensing','Effects of Restrictions','Circumstances Occur'] else parent+': '+selected
   if x.get('OPTION_ALIAS') and a.xid(x) in ['NND','LIMITEDPOWER','ONLYAGAINSTLIMITEDTYPE','LIMITEDCLASS']:
    label=('No Normal Defense: ' if a.xid(x)=='NND' else '')+x.get('OPTION_ALIAS')
   if x.get('COMMENTS'):label+=': '+x.get('COMMENTS')
  lv=int(x.get('LEVELS','0'))
  if '[LVL]' in label:
   power=attrs.get('LVLPOWER')
   value=int(power)**lv*int(attrs.get('LVLMULTIPLIER','1')) if power else lv
   label=label.replace('[LVL]',str(value))
  elif lv and kind=='ADDER':label+=f' ({lv} levels)'
  if kind=='MODIFIER':
   cost=a.modifier(x,d);label+=' ('+('+' if cost>0 else '-')+fmt(cost)+')' if cost else ''
  child=details(x,xd)
  if child:label+='; '+', '.join(child)
  out.append(label)
 return out


def effect(n, common=None, parent_kind=None):
 inherited=dict(common or {});inherited.update({a.xid(m):m for m in n.findall('MODIFIER')})
 n=deepcopy(n)
 for m in list(n.findall('MODIFIER')):n.remove(m)
 for m in inherited.values():n.append(deepcopy(m))
 id=a.xid(n);lv=int(n.get('LEVELS','0'));name=n.get('NAME','')
 if n.tag in ['MULTIPOWER','ELEMENTAL_CONTROL']:
  text=('Multipower, '+n.get('BASECOST','0').removesuffix('.0')+'-point reserve') if n.tag=='MULTIPOWER' else ('Elemental Control, '+n.get('BASECOST','0').removesuffix('.0')+'-point base')
  d=a.RULES.find('POWERS')
 else:
  d=a.find_def(n);default=d.get('DISPLAY',id)
  if id=='COMPOUNDPOWER':
   text='Compound Power: '+'; '.join(effect(c) for c in n if c.tag in ['POWER','PD','STR','PRE','EGO','SKILL','TALENT'])
  elif id in ['PD','STR','EGO','PRE','RUNNING']:text={'PD':'Defense','STR':'Strength','EGO':'Mind','PRE':'Presence','RUNNING':'Running'}[id]+f' +{lv}'
  elif id in ['ENERGYBLAST','HANDTOHANDATTACK']:text=f'{default} '+('+' if id=='HANDTOHANDATTACK' else '')+f'{lv}d6 '+('Killing' if 'Killing' in n.get('INPUT','') else 'Normal')+' Damage'
  elif id=='EGOATTACK':text=f'Mental Attack {lv}d6 Normal Damage'
  elif id in ['FLIGHT','GLIDING','SWINGING','TELEPORTATION']:text=f'{default} {lv} hexes'
  elif id=='TELEKINESIS':text=f'Telekinesis {lv} STR'
  elif id=='ENTANGLE':text=f'Entangle: {lv} Durability and {lv} Defense (fixed)'
  elif id in ['TELEPATHY','MINDCONTROL','DISPEL','SUPPRESS','HEALING']:text=f'{default} {lv}d6'+(' Stamina' if id=='HEALING' else '')
  elif id=='DAMAGEREDUCTION':text=n.get('OPTION_ALIAS','Damage Reduction')
  elif id=='MENTALDEFENSE':text=f'Mental Defense +{lv}'
  elif id=='POWERDEFENSE':text=f'Power Defense {lv}'
  elif id=='FLASH':text=f'Flash {lv} Segments against '+n.get('OPTION_ALIAS','the selected Sense Group')
  elif id=='CHANGEENVIRONMENT':text='Change Environment: flashlight illumination'
  elif id=='FLASHDEFENSE':text=('Hearing' if n.get('OPTIONID')=='HEARINGGROUP' else 'Sight')+f' Group Flash Defense {lv}'
  elif id=='DARKNESS':text=f'Darkness, {lv}-hex radius, '+n.get('OPTION_ALIAS',n.get('OPTIONID','')).replace('GROUP',' Group').title()
  elif id=='DESOLIDIFICATION':text='Desolidification, affected normally by '+n.get('INPUT','the defined special effect')
  elif id=='TRANSFORM':text=f'Cosmetic Transform {lv}d6: '+n.get('INPUT','clothing into costume and back')
  elif id=='FIXEDLOCATION':text='Fixed Teleportation Location: '+n.get('INPUT',name)
  elif id=='CLAIRSENTIENCE':text='Clairsentience: '+n.get('OPTION_ALIAS','Sight Group')
  elif n.tag=='SKILL':return skill(n)
  else:text=default
  added=details(n,d)
  if added:text+='; '+', '.join(added)
 mods=details(n,d,'MODIFIER')
 if mods:text+='; '+', '.join(mods)
 if name and name not in text:text='**'+name.strip()+':** '+text
 if n.get('ULTRA_SLOT')=='Yes':text='Fixed slot: '+text
 elif parent_kind=='ELEMENTAL_CONTROL':text='Elemental Control slot: '+text
 return text


def skill(n,root=None):
 id=a.xid(n);d=a.definition(a.RULES.find('SKILLS'),id);attrs=a.attrs(d,n)
 if id=='LANGUAGES':return 'Language: '+(n.get('INPUT') or n.get('NAME',''))+', '+n.get('OPTION_ALIAS',attrs.get('DISPLAY',''))
 if id in ['COMBAT_LEVELS','SKILL_LEVELS']:
  text=f'+{n.get("LEVELS")} '+n.get('OPTION_ALIAS',attrs.get('DISPLAY','Skill Levels'))
  if n.get('INPUT') or n.get('NAME'):text+=': '+(n.get('INPUT') or n.get('NAME'))
 elif id in ['WEAPON_FAMILIARITY','TRANSPORT_FAMILIARITY']:text=d.get('DISPLAY')+': '+', '.join(details(n,d))
 else:
  label=n.get('ALIAS') or d.get('DISPLAY',id)
  sub=n.get('INPUT') or n.get('NAME')
  if sub:label+= ': '+sub
  if n.get('FAMILIARITY')=='Yes':roll=8;label+=' (Familiarity)'
  else:
   ch={'MND':'EGO','TGH':'CON','DEF':'PD'}.get(n.get('CHARACTERISTIC'),n.get('CHARACTERISTIC','GENERAL'))
   if root is not None and ch!='GENERAL':score=10+int(root.find('CHARACTERISTICS/'+ch).get('LEVELS'));roll=ceil(9+score/5)+int(n.get('LEVELS','0'))
   else:roll=11+int(n.get('LEVELS','0'))
  text=label+f' {roll}-'
 return text


def disad(n):
 d=a.definition(a.RULES.find('DISADVANTAGES'),a.xid(n));text=d.get('DISPLAY',a.xid(n))+': '+(n.get('INPUT') or n.get('ALIAS',''))
 extra=details(n,d)+details(n,d,'MODIFIER')
 if extra:text+='; '+', '.join(extra)
 return text


def render(name):
 path=HERE/'characters'/(name+'-Phasmonic.hdc');r=E.parse(path).getroot();data=a.audit(path);costs=data['purchase_costs'];heading='Xerxes (Psionic)' if name=='Xerxes' else name
 chars=list(r.find('CHARACTERISTICS'));by={a.xid(x):x for x in chars};v={k:10+int(by[k].get('LEVELS')) for k in ['STR','DEX','CON','EGO','PRE']}
 v['PD']=(v['CON']+2)//5+int(by['PD'].get('LEVELS'));v['STUN']=2*v['CON']+int(by['STUN'].get('LEVELS'))
 primary=['STR','DEX','CON','EGO','PRE','PD','STUN'];primary_cost=sum(costs[by[k].get('ID')] for k in primary)
 rows=['## '+heading,'','**Concept:** '+CONCEPTS[name],'','| STR | DEX | TGH | MND | PRE | DEF | STA | Characteristic Points |','| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |','| '+' | '.join(f'{v[k]} ({costs[by[k].get("ID")]})' for k in primary)+f' | **{primary_cost}** |','',f'**Combat:** OCV {a.rnd(Fraction(v["DEX"],3))}, DCV {a.rnd(Fraction(v["DEX"],3))}, MCV {a.rnd(Fraction(v["EGO"],3))}, PER {a.rnd(9+Fraction(v["EGO"],5))}-. '+COMBAT[name],'','| Cost | Ability |','| ---: | --- |']
 manifest=[]
 def row(n,text):
  cost=costs[n.get('ID')];rows.append(f'| {cost} | {text.replace("|","/")} |');manifest.append({'id':n.get('ID'),'section':'ABILITIES','cost':cost,'text':text})
 # Purchased movement belongs in the ability table; its cost remains in Characteristics.
 for k in ['RUNNING','SWIMMING','LEAPING']:
  n=by[k];lv=int(n.get('LEVELS'))
  if lv:row(n,{'RUNNING':'Running','SWIMMING':'Swimming','LEAPING':'Leaping'}[k]+f' {lv:+d} hexes'+('; cannot swim' if name=='SAT-YR9' and k=='SWIMMING' else ''))
 powers={x.get('ID'):x for x in r.find('POWERS')}
 def inherited(n):
  parent=powers.get(n.get('PARENTID'))
  if parent is None:return {}
  mods=inherited(parent);mods.update({a.xid(m):m for m in parent.findall('MODIFIER')});return mods
 for n in r.find('POWERS'):
  if n.tag!='LIST':
   parent=powers.get(n.get('PARENTID'));row(n,effect(n,inherited(n),parent.tag if parent is not None else None))
 for n in r.find('SKILLS'):row(n,skill(n,r))
 for n in r.find('TALENTS'):
  d=a.definition(a.RULES.find('TALENTS'),a.xid(n));row(n,d.get('DISPLAY',a.xid(n)).replace('[LVL]',n.get('LEVELS','0'))+(' +'+n.get('LEVELS') if a.xid(n)=='RESISTANCE' else ''))
 for n in r.find('MARTIALARTS'):
  row(n,n.get('ALIAS',a.xid(n)))
 for n in r.find('PERKS'):
  d=a.definition(a.RULES.find('PERKS'),a.xid(n));text=d.get('DISPLAY',a.xid(n))
  if n.get('INPUT') or n.get('NAME'):text+=': '+(n.get('INPUT') or n.get('NAME'))
  extra=details(n,d)
  if extra:text+='; '+', '.join(extra)
  row(n,text)
 if any(x.tag=='MULTIPOWER' for x in r.find('POWERS')):
  rows+=['','Fixed Multipower slots require their full Active Point allocation. Several may operate together only when their total allocations fit the reserve. Modifiers inherited from a Framework or equipment list are included in each entry above.']
 if any(x.tag=='ELEMENTAL_CONTROL' for x in r.find('POWERS')):
  rows+=['','Elemental Control shares a special effect and uses its normal cost rules; its slots do not allocate a Multipower reserve. Defense bought outside the Framework remains available independently.']
 if name=='SAT-YR9':rows+=['','Cannot Swim expressly permits Swimming 0. Killing Strike is base 2d6 Killing plus three Extra Damage Classes and 5d6 from Strength, for 10d6 Killing. Combat Luck does not apply when asleep, unconscious, Stunned, accepting an attack, or knowingly injuring oneself.']
 if name=='Widow':rows+=['','Augmented Strike is +6d6 Normal Damage. Strength 35 supplies 7d6, but the attack is capped at twice its purchased dice, for 12d6. It uses the costume Multipower and inherits its IIF restriction.']
 rows+=['','| Value | Disadvantage |','| ---: | --- |']
 for n in r.find('DISADVANTAGES'):
  text=disad(n).replace('|','/');cost=costs[n.get('ID')];rows.append(f'| {cost} | {text} |');manifest.append({'id':n.get('ID'),'section':'DISADVANTAGES','cost':cost,'text':text})
 totals=data['totals'];labels={'CHARACTERISTICS':'Characteristics','POWERS':'Powers','SKILLS':'Skills','PERKS':'Perks','TALENTS':'Talents','MARTIALARTS':'Martial Arts'}
 summary=' + '.join(f'{label} {totals[k]}' for k,label in labels.items() if totals[k])
 rows+=['','**Point summary:** '+summary+' = **250 Total Character Points**. Disadvantages: 75. Base Points: **175**. Experience: **0**. Unspent Character Points: **0**.','']
 return '\n'.join(rows).replace('1 hexes','1 hex').replace('machinguns','machineguns').replace('Second Cless','Second Class').replace('Healed back by: ;','Reversed by another use;'),{'name':heading,'file':path.name,'entries':manifest}


def main():
 text=BOOK.read_text()
 if START in text:text=text.split(START)[0].rstrip()+'\n\n'
 else:text=text.rstrip()+'\n\n'
 rendered=[render(name) for name in NAMES]
 text+=START+'\n\n'+'\n'.join(s for s,_ in rendered)+'\n'+END+'\n'
 text=text.replace('Each concentrates on the abilities that define the character in play, with primary combat options kept within a 10-14 Damage Class range.','Each concentrates on the abilities that define the character in play. The original twelve examples keep their primary combat options within a 10-14 Damage Class range. The seven additional examples retain their distinct Hero Designer builds. Xerxes Chuan uses future gadgets; Xerxes (Psionic) is a separate character build.')
 BOOK.write_text(text)
 (HERE/'characters/HDC-Rulebook-Mapping.json').write_text(json.dumps([m for _,m in rendered],indent=2)+'\n')
 print('Exported seven HDC characters to the sample chapter.')

if __name__=='__main__':main()
