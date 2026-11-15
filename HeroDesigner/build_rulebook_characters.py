"""Build editable HDC counterparts to the original rulebook examples and Alley Gator.

Reads the current printed purchases. Every created purchase is checked against
its printed cost; no custom cost-only placeholders are used. Application testing
is still required. Run audit_examples.py after building.
"""
from copy import deepcopy
from fractions import Fraction as F
from math import ceil
from pathlib import Path
import json
import re
import xml.etree.ElementTree as E
import audit_batch as audit

HERE=Path(__file__).resolve().parent
BOOK=next((HERE.parent/'Phasmonic Conversion').glob('01a*/01a*.md'))
NAMES=['Alley Gator','Avalon','Banshe','Blueshift','Doctor Neutron','Doctor Redgrave','Fiera',
       'Frank Jameson','Heretic','The Master','Nightfall','Talon','Xerxes Chuan']


def slug(s):return re.sub(r'[^A-Za-z0-9]+','-',s).strip('-')
def definition(section,xid):return audit.definition(audit.RULES.find(section),xid)
def clean(s):return s.replace('**','')


class Builder:
 def __init__(self,name,section):
  self.name=name;self.section=section;self.count=0;self.rows=[];self.parent=None;self.enhancers={}
  self.root=E.Element('CHARACTER',version='6.0',TEMPLATE='Phasmonic-Superheroic.hdt')
  E.SubElement(self.root,'BASIC_CONFIGURATION',BASE_POINTS='175',DISAD_POINTS='75',EXPERIENCE='0',RULES='Default')
  info=E.SubElement(self.root,'CHARACTER_INFO',CHARACTER_NAME=name,PLAYER_NAME='',ALTERNATE_IDENTITIES='',HEIGHT='0',WEIGHT='0')
  E.SubElement(info,'BACKGROUND').text=re.search(r'\*\*Concept:\*\* (.*)',section)[1]
  if name=='Alley Gator':
   info.set('ALTERNATE_IDENTITIES','Detective Dan Donovan');info.set('HEIGHT','96')
   info.find('BACKGROUND').text=section.split('**History:**\n\n',1)[1].split('\n| STR |',1)[0].strip()
   for label,tag in [('Personality and appearance','APPEARANCE'),('Campaign use','CAMPAIGN_USE')]:
    E.SubElement(info,tag).text=re.search(r'\*\*'+label+r':\*\* (.*)',section)[1]
   E.SubElement(info,'TACTICS').text=section.split('**Powers and tactics:** ',1)[1].split('**Personality and appearance:**',1)[0].strip()
  E.SubElement(info,'NOTES5').text='Rulebook example; 175 + 75 = 250 spent; experience and unspent points 0.\n\n'+clean(section)
  self.sections={sec:E.SubElement(self.root,sec) for sec in ['CHARACTERISTICS','SKILLS','PERKS','TALENTS','MARTIALARTS','POWERS','DISADVANTAGES','EQUIPMENT']}
  line=next(l for l in section.splitlines() if l.startswith('|') and re.search(r'\d+ \(\d+\)',l))
  self.values=[int(v) for v in re.findall(r'(\d+) \(-?\d+\)',line)]
  values=self.values;tgh=values[2]
  purchased=[v-10 for v in values[:5]]+[values[5]-(tgh+2)//5,values[6]-2*tgh,0,0,0]
  for tag,lv in zip(['STR','DEX','CON','EGO','PRE','PD','STUN','RUNNING','SWIMMING','LEAPING'],purchased):self.node('CHARACTERISTICS',tag,lv,tag=tag)

 def node(self,section,xid,levels=0,name='',tag=None,option=None,**attrs):
  self.count+=1
  if tag is None:tag={'CHARACTERISTICS':xid,'SKILLS':'SKILL','PERKS':'PERK','TALENTS':'TALENT','DISADVANTAGES':'DISAD','POWERS':'POWER'}[section]
  if tag in ['MULTIPOWER','ELEMENTAL_CONTROL']:d=None
  else:d=definition('SKILL_ENHANCERS' if xid in ['SCIENTIST','LINGUIST','JACK_OF_ALL_TRADES'] else section,xid)
  n=E.SubElement(self.sections[section],tag,XMLID=xid,ID=f'book-{slug(self.name)}-{self.count}',BASECOST='0.0',LEVELS=str(levels),ALIAS=d.get('DISPLAY',xid) if d is not None else name,NAME=name,POSITION=str(len(self.sections[section])),MULTIPLIER='1.0',INCLUDE_NOTES_IN_PRINTOUT='Yes',**{k:str(v) for k,v in attrs.items()})
  E.SubElement(n,'NOTES')
  if option:self.option(n,d,option)
  if section=='CHARACTERISTICS':n.set('AFFECTS_PRIMARY','Yes');n.set('AFFECTS_TOTAL','Yes')
  return n

 def option(self,n,d,opt):
  o=audit.definition(d,opt)
  for k,v in {'OPTION':opt,'OPTIONID':opt,'OPTION_ALIAS':o.get('DISPLAY',opt),'BASECOST':o.get('BASECOST','0')}.items():n.set(k,v)

 def adder(self,n,xid,levels=0,option=None,**attrs):
  sec='DISADVANTAGES' if n.tag=='DISAD' else 'SKILLS' if n.tag=='SKILL' else 'PERKS' if n.tag=='PERK' else 'POWERS'
  d=definition('CHARACTERISTICS' if n.tag in ['PD','STR','PRE','EGO'] else sec,audit.xid(n))
  df=audit.definition(d,xid);a=E.SubElement(n,'ADDER',XMLID=xid,ID=n.get('ID')+'-a'+str(len(n)),BASECOST=df.get('BASECOST','0'),LEVELS=str(levels),ALIAS=df.get('DISPLAY',xid))
  if option:self.option(a,df,option)
  for k,v in attrs.items():a.set(k,str(v))
  return a

 def mod(self,n,xid,option=None,levels=0,comments=''):
  try:d=audit.moddef(E.Element('MODIFIER',XMLID=xid),audit.find_def(n))
  except:d=definition('MODIFIERS',xid)
  m=E.SubElement(n,'MODIFIER',XMLID=xid,ID=n.get('ID')+'-m'+str(len(n)),BASECOST=d.get('BASECOST','0'),LEVELS=str(levels),ALIAS=d.get('DISPLAY',xid),COMMENTS=comments)
  if option:self.option(m,d,option)
  return m

 def power(self,xid,levels=0,name='',option=None,tag=None):
  sec='CHARACTERISTICS' if xid in ['PD','STR','EGO','PRE','RUNNING','SWIMMING'] else 'POWERS'
  n=self.node(sec,xid,levels,name,tag=tag or (xid if sec=='CHARACTERISTICS' else 'POWER'),option=option)
  if sec=='CHARACTERISTICS':self.sections[sec].remove(n);self.sections['POWERS'].append(n);n.set('AFFECTS_PRIMARY','No');n.set('AFFECTS_TOTAL','Yes')
  return n

 def common_modifiers(self,n,text):
  for focus in ['OAF','OIF','IAF','IIF']:
   if re.search(r'\b'+focus+r'\b',text):self.mod(n,'FOCUS',focus)
  if 'Only In Heroic Identity' in text:self.mod(n,'OIHID')
  if 'Nonpersistent' in text:self.mod(n,'NONPERSISTENT')
  if 'Hardened' in text:self.mod(n,'HARDENED',levels=1)
  if 'No Range' in text:self.mod(n,'NORANGE')
  if 'Self Only' in text:self.mod(n,'SELFONLY')
  if 'Area Of Effect Cone' in text:self.mod(n,'AOE','CONE')
  if 'Usable Simultaneously' in text:self.mod(n,'UOO','SIMULTANEOUSLY')
  if 'Indirect' in text:self.mod(n,'INDIRECT','SAMEAWAY')
  if 'Continuous' in text:self.mod(n,'CONTINUOUS')
  if 'Damage Shield' in text:self.mod(n,'DAMAGESHIELD')
  if 'Linked to' in text:
   m=self.mod(n,'LINKED',comments=text.split('Linked to ',1)[1].split(' (')[0])
   if '(-1/4)' in text.split('Linked to',1)[1]:
    E.SubElement(m,'ADDER',XMLID='POWERRARELYOFF',ID=m.get('ID')+'-constant',BASECOST='.25',LEVELS='0',ALIAS='Greater Power is Constant')
  for wording,opt in [('Only While Desolidified','3'),('Only Ferrous Materials','3'),('Limited Range 40 meters','2')]:
   if wording in text:self.mod(n,'LIMITEDPOWER',opt,comments=wording)
  if 'No Normal Defense:' in text:self.mod(n,'NND','STANDARD',comments=text.split('No Normal Defense: ',1)[1].split(' (+')[0])
  if 'Expanded Effect' in text:self.mod(n,'VARIABLEEFFECT','ONE',comments='any one electrical Power')

 def skill(self,xid,roll,text,input=''):
  n=self.node('SKILLS',xid,INPUT=input);d=definition('SKILLS',xid);choice=d.find('CHARACTERISTIC_CHOICE')
  if choice is not None:
   if xid in ['SCIENCE_SKILL','PROFESSIONAL_SKILL','KNOWLEDGE_SKILL']:
    characteristic='GENERAL' if roll==11 else 'EGO'
   else:characteristic='EGO' if xid=='POWERSKILL' else choice[0].get('CHARACTERISTIC')
   n.set('CHARACTERISTIC',characteristic)
   score=dict(zip(['STR','DEX','CON','EGO','PRE'],self.values))[characteristic] if characteristic!='GENERAL' else 10
   start=11 if characteristic=='GENERAL' else ceil(9+score/5)
   df=next(x for x in choice if x.get('CHARACTERISTIC')==characteristic)
   n.set('BASECOST',df.get('BASECOST'));n.set('LEVELS',str(roll-start))
  for typ,key in [('SCIENCE_SKILL','SCIENTIST'),('PROFESSIONAL_SKILL','JACK_OF_ALL_TRADES')]:
   if xid==typ and key in self.enhancers:n.set('PARENTID',self.enhancers[key])
  return n

 def ability(self,text):
  text=clean(text);name=''
  if text.startswith('Fixed slot: '):
   slot=True;text=text[len('Fixed slot: '):];name,text=text.split(', ',1)
  else:
   slot=False
   if ': ' in text and text.split(': ',1)[1].startswith(('Defense','Strength','Presence','Mind','Energy','Hand-to-Hand','Flight','Running','Desolidification','Self-Contained','Absorption','Multipower','Stretching','Spatial','Healing','Teleportation','Detect','Damage Reduction','Sight Group','Hearing Group','Ultraviolet')):name,text=text.split(': ',1)
  n=None
  if text.endswith('with Normal Smell') and text.startswith(('Discriminatory','Tracking')):
   n=self.power('DISCRIMINATORY' if text.startswith('Discriminatory') else 'TRACKINGSENSE')
   E.SubElement(n,'ADDER',XMLID='NORMALSMELL',ID=n.get('ID')+'-smell',BASECOST='5',LEVELS='0',ALIAS='Normal Smell',GROUP='No')
  elif text.startswith('Heavy Tail:'):
   n=self.power('EXTRALIMBS',1,'Heavy Tail');self.mod(n,'LIMITEDMANIPULATION')
  elif text.startswith('Sewer Swimmer:'):
   n=self.power('SWIMMING',int(re.search(r'Swimming \+(\d+)',text)[1]),'Sewer Swimmer')
  elif text=='Rapid Attack (HTH)':n=self.node('SKILLS','RAPID_ATTACK_HTH')
  elif 'Multipower,' in text:
   n=self.node('POWERS','GENERIC_OBJECT',name=name,tag='MULTIPOWER');n.set('BASECOST',re.search(r'(\d+)-point reserve',text)[1]);self.parent=n.get('ID')
  elif re.search(r'(?:Defense|Strength|Presence|Mind|Running) \+\d+',text) and not text.startswith(('Mental','Force Wall')):
   term,count=re.search(r'(Defense|Strength|Presence|Mind|Running) \+(\d+)',text).groups();n=self.power({'Defense':'PD','Strength':'STR','Presence':'PRE','Mind':'EGO','Running':'RUNNING'}[term],int(count),name)
  elif 'Energy Blast ' in text or 'Hand-to-Hand Attack ' in text:
   xid='ENERGYBLAST' if 'Energy Blast ' in text else 'HANDTOHANDATTACK';n=self.power(xid,int(re.search(r'\+?(\d+)d6',text)[1]),name);n.set('INPUT','Killing' if 'Killing Damage' in text else 'Normal')
  elif 'Damage Reduction' in text:n=self.power('DAMAGEREDUCTION',name=name,option='LVL'+re.search(r'(\d+)%',text)[1]+'NORMAL')
  elif re.search(r'\b(Flight|Gliding|Teleportation) \d+',text):
   typ,lv=re.search(r'\b(Flight|Gliding|Teleportation) (\d+)',text).groups();n=self.power(typ.upper(),int(lv),name)
  elif 'Telekinesis ' in text:n=self.power('TELEKINESIS',int(re.search(r'Telekinesis (\d+)',text)[1]),name)
  elif 'Entangle ' in text:n=self.power('ENTANGLE',int(re.search(r'Entangle (\d+)',text)[1]),name)
  elif 'Dispel ' in text:n=self.power('DISPEL',int(re.search(r'Dispel (\d+)',text)[1]),name)
  elif 'Healing ' in text:n=self.power('HEALING',int(re.search(r'Healing (\d+)',text)[1]),name);n.set('INPUT','Stamina')
  elif 'Absorption ' in text:n=self.power('ABSORPTION',int(re.search(r'Absorption (\d+)',text)[1]),name);n.set('INPUT','Firebolt')
  elif 'Stretching ' in text:n=self.power('STRETCHING',int(re.search(r'Stretching (\d+)',text)[1])//2,name)
  elif text.startswith('Desolidification'):
   n=self.power('DESOLIDIFICATION',name=name);n.set('INPUT',text.split('affected normally by ',1)[1].split(',')[0])
  elif text.startswith(('Self-Contained Breathing','Longevity')):
   n=self.power('LIFESUPPORT',name=name)
   if 'Self-Contained Breathing' in text:self.adder(n,'SELFCONTAINEDBREATHING')
   if 'Safe Environments' in text:
    for id in ['LOWPRESSUREVACUUM','HIGHRADIATION','INTENSECOLD','INTENSEHEAT']:self.adder(n,id)
   if 'Diminished Eating' in text:
    self.adder(n,'EATING',option='NEVER');self.adder(n,'SLEEPING',option='NEVER')
   if 'Does Not Age' in text:self.adder(n,'LONGEVITY',option='IMMORTAL')
  elif 'Flash Defense' in text:
   n=self.power('FLASHDEFENSE',int(re.search(r'Flash Defense (\d+)',text)[1]),name);n.set('OPTIONID','HEARINGGROUP' if 'Hearing Group' in text else 'SIGHTGROUP')
  elif text.startswith('Mental Defense'):n=self.power('MENTALDEFENSE',int(re.search(r'\+(\d+)',text)[1]),name)
  elif text.startswith('Force Wall'):
   n=self.power('FORCEWALL',int(re.search(r'\+(\d+)',text)[1]),name);n.set('PDLEVELS',n.get('LEVELS'));n.set('EDLEVELS','0');self.adder(n,'ADDITIONALLENGTH',2)
  elif text.startswith('Combat Luck:'):
   n=self.power('PD',int(re.search(r'\+(\d+)',text)[1]),'Combat Luck');self.mod(n,'HARDENED',levels=1);self.mod(n,'LIMITEDPOWER','2',comments='Combat Luck restrictions')
  elif text.startswith('Detect '):
   n=self.power('DETECT',name=name,option='CLASS');n.set('INPUT',text.split(',')[0][7:]);self.adder(n,'RANGE');self.adder(n,'DISCRIMINATORY' if 'Discriminatory' in text else 'MAKEASENSE')
  elif text.startswith('+') and 'PER Rolls' in text:n=self.power('ENHANCEDPERCEPTION',int(re.search(r'\+(\d+)',text)[1]));n.set('INPUT','Normal Hearing');n.set('SENSE','NORMALHEARING')
  elif text.startswith('+'):
   count=int(re.search(r'\+(\d+)',text)[1]);n=self.node('SKILLS','COMBAT_LEVELS',count,option='HTH' if 'hand-to-hand combat' in text else 'RANGED' if 'firearms' in text else 'BROAD');n.set('INPUT',text.split('with ',1)[1])
  elif text in ['Martial Strike','Martial Dodge','Martial Throw','Nerve Strike']:
   d=next(x for x in audit.RULES.find('MARTIAL_ARTS') if x.get('DISPLAY')==text);n=deepcopy(d);n.tag='MANEUVER';self.count+=1;n.set('ID',f'book-{slug(self.name)}-{self.count}');n.set('XMLID','MANEUVER');n.set('ALIAS',text);n.set('LEVELS','0');n.set('POSITION',str(len(self.sections['MARTIALARTS'])));self.sections['MARTIALARTS'].append(n)
   for x in list(n):n.remove(x)
   E.SubElement(n,'NOTES')
  elif text in ['Scientist','Linguist','Jack Of All Trades']:
   id={'Scientist':'SCIENTIST','Linguist':'LINGUIST','Jack Of All Trades':'JACK_OF_ALL_TRADES'}[text];n=self.node('SKILLS',id,tag=id);self.enhancers[id]=n.get('ID')
  elif re.match(r'(SS|PS|KS): ',text):
   kind,sub,roll=re.match(r'(SS|PS|KS): (.*?) (\d+)-$',text).groups();n=self.skill({'SS':'SCIENCE_SKILL','PS':'PROFESSIONAL_SKILL','KS':'KNOWLEDGE_SKILL'}[kind],int(roll),text,sub)
  elif re.match(r'Power: ',text):
   sub,roll=re.match(r'Power: (.*?) (\d+)-$',text).groups();n=self.skill('POWERSKILL',int(roll),text,sub)
  elif ', fluent conversation' in text or ', idiomatic' in text:
   n=self.node('SKILLS','LANGUAGES',INPUT=text.split(',')[0],option='IDIOMATIC' if 'idiomatic' in text else 'FLUENT')
   if 'LINGUIST' in self.enhancers:n.set('PARENTID',self.enhancers['LINGUIST'])
  elif text.startswith('Weapon Familiarity:'):
   n=self.node('SKILLS','WEAPON_FAMILIARITY');self.adder(n,'SMALLARMS')
  elif text.startswith('Transport Familiarity:'):
   n=self.node('SKILLS','TRANSPORT_FAMILIARITY');self.adder(n,'SINGLEDRIVING',INPUT='Skating')
  elif text.startswith('Fringe Benefit:'):
   n=self.node('PERKS','FRINGE_BENEFIT');self.adder(n,{'National police powers':'FEDERALPOLICE','Local police powers':'LOCALPOLICE','Passport':'PASSPORT'}[text.split(': ',1)[1]])
  elif text.startswith('Money:'):n=self.node('PERKS','MONEY',option='WELL_OFF');n.set('BASECOST','5')
  elif text.startswith('Contact:'):
   sub,roll=re.match(r'Contact: (.*?) (\d+)-$',text).groups();n=self.node('PERKS','CONTACT',int(roll)-9,INPUT=sub)
  elif text.startswith('Reputation:'):
   n=self.node('PERKS','REPUTATION',1,INPUT=text.split(': ',1)[1]);self.adder(n,'HOWWIDE',option='LARGEGROUP');self.adder(n,'HOWWELL',option='14')
  elif re.match(r'.* \d+-$',text):
   label,roll=re.match(r'(.*?) (\d+)-$',text).groups();d=next(x for x in audit.RULES.find('SKILLS') if x.get('DISPLAY','').casefold()==label.casefold());n=self.skill(audit.xid(d),int(roll),text)
  else:
   label=text.split(',')[0];talent=next((x for x in audit.RULES.find('TALENTS') if label.startswith(x.get('DISPLAY','!'))),None)
   sensory={'Infrared Perception':'INFRAREDPERCEPTION','Ultraviolet Perception':'ULTRAVIOLETPERCEPTION','High Range Radio Perception':'HRRP','Radio Perception':'RADIOPERCEPTION','Mental Awareness':'MENTALAWARENESS','Spatial Awareness':'SPATIALAWARENESS','Extra Limbs':'EXTRALIMBS','Lack Of Weakness':'LACKOFWEAKNESS','Clairsentience':'CLAIRSENTIENCE','Missile Deflection':'MISSILEDEFLECTION'}
   id=next((id for label2,id in sensory.items() if text.startswith(label2)),None)
   if id:
    n=self.power(id,4 if id=='LACKOFWEAKNESS' else 0,name,option='ANY' if id=='MISSILEDEFLECTION' else None)
    if id=='CLAIRSENTIENCE':n.set('OPTIONID','SIGHTGROUP')
   elif talent is not None:
    n=self.node('TALENTS',audit.xid(talent),1 if label.startswith(('Speed Reading','Resistance')) else 0)
   else:raise ValueError('Unknown ability: '+self.name+' '+text)
  self.common_modifiers(n,text)
  if slot:
   assert self.parent;n.set('PARENTID',self.parent);n.set('ULTRA_SLOT','Yes')
  return n

 def disad(self,text):
  text=clean(text);n=None
  def node(xid):return self.node('DISADVANTAGES',xid,INPUT=text)
  if text.startswith(('Hunted','Watched')):
   n=node('HUNTED');self.adder(n,'APPEARANCE',option='EIGHT');self.adder(n,'CAPABILITIES',option='MORE' if 'more powerful' in text else 'AS');self.adder(n,'MOTIVATION',option='WATCHING' if text.startswith('Watched') else 'CAPTURE')
   if 'extensive' in text:self.adder(n,'NCI')
   if 'publicly known' in text:self.adder(n,'PUBLIC')
  elif text.startswith('Psychological'):
   n=node('PSYCHOLOGICALLIMITATION');self.adder(n,'SITUATION',option='VERYCOMMON' if 'Very Common' in text else 'UNCOMMON' if 'Uncommon' in text else 'COMMON');self.adder(n,'INTENSITY',option='STRONG' if 'Strong' in text else 'MODERATE')
  elif text.startswith('Social'):
   n=node('SOCIALLIMITATION');self.adder(n,'OCCUR',option='FREQUENTLY');self.adder(n,'EFFECTS',option='MAJOR')
  elif 'Reputation:' in text:
   n=node('REPUTATION');self.adder(n,'RECOGNIZED',option='SOMETIMES' if '8-' in text else 'FREQUENTLY')
   if text.startswith('Extreme'):self.adder(n,'EXTREME')
  elif text.startswith('Distinctive'):
   n=node('DISTINCTIVEFEATURES');self.adder(n,'CONCEALABILITY',option='NOTCONCEALABLE');self.adder(n,'REACTION',option='ALWAYS' if 'major reaction' in text else 'NOTICED');self.adder(n,'SENSING',option='UNUSUAL' if 'specialized senses' in text else 'COMMON')
  elif text.startswith('Vulnerability'):
   n=node('VULNERABILITY');self.adder(n,'ATTACK',option='UNCOMMON' if 'Uncommon' in text else 'COMMON');self.mod(n,'MULTIPLIER','TWICESTUN' if 'x2' in text else 'HALFSTUN')
  elif text.startswith('Unluck'):n=node('UNLUCK');n.set('LEVELS',re.search(r'(\d+)d6',text)[1])
  elif text.startswith('Enraged'):
   n=node('ENRAGED');self.adder(n,'CIRCUMSTANCES',option='COMMON');self.adder(n,'CHANCETOGO',option='11-');self.adder(n,'CHANCETORECOVER',option='14-')
  elif text.startswith('Accidental'):
   n=node('ACCIDENTALCHANGE');self.adder(n,'CIRCUMSTANCES',option='UNCOMMON');self.adder(n,'CHANCETOCHANGE',option='FREQUENT')
  elif text.startswith('Susceptibility'):
   n=node('SUSCEPTIBILITY');self.adder(n,'CONDITION',option='UNCOMMON');self.adder(n,'DICE',option='2D6');self.adder(n,'DAMAGE',option='INSTANT')
  elif text.startswith('Physical'):
   n=node('PHYSICALLIMITATION');self.adder(n,'OCCURS',option='INFREQUENTLY');self.adder(n,'IMPAIRS',option='GREATLY')
  else:raise ValueError('Unknown Disadvantage: '+text)
  return n

 def build(self):
  pre,post=self.section.split('| Value | Disadvantage |',1)
  for section,text in [('ABILITIES',pre),('DISADVANTAGES',post)]:
   for cost,description in re.findall(r'^\|\s*(\d+)\s*\|\s*(.*?)\s*\|$',text,re.M):
    n=self.ability(description) if section=='ABILITIES' else self.disad(description)
    n.find('NOTES').text='Rulebook entry: '+clean(description)
    self.rows.append({'id':n.get('ID'),'section':section,'cost':int(cost),'text':clean(description)})
  # The list-based enhancers use native tags and parent references.
  wrapper=E.parse(HERE/'templates/Phasmonic-Superheroic.hdt').getroot();wrapper.set('id','Phasmonic-Superheroic.hdt')
  base=deepcopy(audit.RULES);base.set('id','Phasmonic-Base.hdt');wrapper.append(base);self.root.append(wrapper)
  tree=E.ElementTree(self.root);E.indent(tree,space='  ')
  path=HERE/'characters'/(slug(self.name)+'-Phasmonic.hdc')
  serialized=E.tostring(self.root,encoding='unicode')
  path.write_text('<?xml version="1.0" encoding="UTF-8"?>\n'+'\n'.join(line.rstrip() for line in serialized.splitlines())+'\n')
  return path


def main():
 sections={s.splitlines()[0]:s for s in BOOK.read_text().split('\n## ')[1:]}
 manifest=[]
 for name in NAMES:
  builder=Builder(name,sections[name]);path=builder.build()
  manifest.append({'name':name,'file':path.name,'entries':builder.rows})
 (HERE/'characters/Rulebook-Mapping.json').write_text(json.dumps(manifest,indent=2)+'\n')
 for item in manifest:
  result=audit.audit(HERE/'characters'/item['file'])
  for row in item['entries']:
   audit.check(result['purchase_costs'][row['id']]==row['cost'], 'Printed purchase cost differs: '+item['name']+' '+row['text'])
 print('Built',len(manifest),'rulebook HDC files.')

if __name__=='__main__':main()

