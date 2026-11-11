from pathlib import Path
from copy import deepcopy
import sys,xml.etree.ElementTree as E
sys.path.insert(0,str(Path(__file__).resolve().parent))
import audit_batch as audit

HERE=Path(__file__).resolve().parent; CHARS=HERE/'characters'
RULES=E.parse(HERE/'templates/Phasmonic-Base.hdt').getroot()
def xid(n):return n.get('XMLID',n.tag)
def defn(sec,n):
 if sec=='MARTIALARTS' and n.tag=='MANEUVER':return next(x for x in RULES.find('MARTIAL_ARTS') if x.get('DISPLAY')==n.get('ALIAS'))
 sec={'SKILL':'SKILLS','PERK':'PERKS','TALENT':'TALENTS','DISAD':'DISADVANTAGES'}.get(n.tag,sec)
 section='SKILL_ENHANCERS' if sec=='SKILLS' and xid(n) in {'SCIENTIST','LINGUIST','JACK_OF_ALL_TRADES','TRAVELER','SCHOLAR'} else 'MARTIAL_ARTS' if sec=='MARTIALARTS' else sec
 if n.tag in ['STR','DEX','CON','EGO','PRE','PD','STUN','RUNNING','SWIMMING','LEAPING']:section='CHARACTERISTICS'
 return audit.definition(RULES.find(section),xid(n))

def repair_node(n,d,generated):
 a=audit.attrs(d,n)
 # Save values explicitly, as Hero Designer restores BASECOST from the save.
 if generated and a.get('FIXEDVALUE')!='No':n.set('BASECOST',a.get('BASECOST','0'))
 if n.tag=='ADDER':
  n.set('SELECTED','YES');n.set('DISPLAYINSTRING','Yes');n.set('ALIAS',d.get('ALIAS',d.get('DISPLAY',xid(n))))
  for k,default in [('REQUIRED','No'),('INCLUDEINBASE','No'),('GROUP','No'),('PRIVATE','No')]:n.set(k,d.get(k,default))
 for child in list(n):
  if child.tag=='ADDER':
   cd=audit.childdef(d,n,xid(child));repair_node(child,cd,generated)
  elif child.tag=='MODIFIER':
   md=audit.moddef(child,d);repair_node(child,md,generated)
  elif child.tag in ['POWER','TALENT','PD','STR','EGO']:
   repair_node(child,defn('TALENTS' if child.tag=='TALENT' else 'POWERS',child),generated)

def main():
 for index,f in enumerate(sorted(CHARS.glob('*-Phasmonic.hdc'))):
  r=E.parse(f).getroot(); generated=any((x.get('ID') or '').startswith('book-') for x in r.find('CHARACTERISTICS'))
  nodes=[n for sec in r if sec.tag!='TEMPLATE' for n in sec.iter() if n.get('ID')]
  ids={n.get('ID'):str(1800000000000+index*10000+i) for i,n in enumerate(nodes)}
  for n in nodes:
   n.set('ID',ids[n.get('ID')])
   if n.get('PARENTID'):n.set('PARENTID',ids[n.get('PARENTID')])
  # Match the user's corrected -02 long-distance Teleport: no increased mass.
  if f.name.startswith('Grimknight-'):
   for n in r.find('POWERS'):
    if any(xid(m)=='MEGASCALE' for m in n.findall('MODIFIER')):
     for a in list(n.findall('ADDER')):
      if xid(a)=='INCREASEDMASS' and a.get('LEVELS')=='0':n.remove(a)
  # Use the actual one-point Skating familiarity, rather than the generic
  # SINGLEDRIVING adder whose engine minimum is two points.
  if f.name.startswith('Blueshift-'):
   n=next(n for n in r.find('SKILLS') if xid(n)=='TRANSPORT_FAMILIARITY')
   for a in list(n.findall('ADDER')):n.remove(a)
   group=E.SubElement(n,'ADDER',XMLID='RECREATIONALVEHICLES',ID=ids.get('unused',str(1800000000000+index*10000+9000)),BASECOST='0',LEVELS='0')
   E.SubElement(group,'ADDER',XMLID='SKATING',ID=str(1800000000000+index*10000+9001),BASECOST='1',LEVELS='0')
  if f.name.startswith('The-Master-'):
   sta=r.find('CHARACTERISTICS/STUN');sta.set('LEVELS',str(int(sta.get('LEVELS'))-1))
   E.SubElement(r.find('CHARACTER_INFO'),'NOTES4').text='Revision 03: Hardened Mental Defense costs 16 in Hero Designer. Purchased Stamina reduced by 1 to retain 250 points spent.'
  for sec in ['CHARACTERISTICS','SKILLS','PERKS','TALENTS','MARTIALARTS','POWERS','DISADVANTAGES']:
   for n in r.find(sec):
    if n.tag in ['LIST','MULTIPOWER','ELEMENTAL_CONTROL']:
     for child in n.findall('MODIFIER'):repair_node(child,audit.definition(RULES.find('MODIFIERS'),xid(child)),generated)
    else:repair_node(n,defn(sec,n),generated)
    # Hero Designer collapses duplicate modifiers of the same type.
    seen=set()
    for m in list(n.findall('MODIFIER')):
     if xid(m) in seen:n.remove(m)
     seen.add(xid(m))
  # One canonical embedded template prevents stale external copies overriding it.
  for t in r.findall('TEMPLATE'):r.remove(t)
  t=deepcopy(RULES);t.set('id','Phasmonic-Superheroic.hdt');r.append(t)
  r.attrib.pop('TEMPLATE',None)
  E.indent(r)
  out=f.with_name(f.stem+'-03.hdc');E.ElementTree(r).write(out,encoding='utf-16',xml_declaration=True)
  print(out.name)

if __name__=='__main__':main()
