"""Bounded template-backed source audit; does not run HeroDesigner.

Checks current Standard Superhero builds against the shared template: known
definitions/options, supported Defense identifiers, valid Framework capacity,
unique IDs, 250 points spent, 75 actual Disadvantages, and zero experience.
No original-source files are required; this is not a biography comparison.
"""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import json
import xml.etree.ElementTree as E

HERE=Path(__file__).resolve().parent
RULES=E.parse(HERE/'templates/Phasmonic-Base.hdt').getroot()

def check(ok,msg):
    if not ok:raise ValueError(msg)

def xid(n):return n.get('XMLID',n.tag)

def rnd(v):
    v=F(v)
    if v<0:return -rnd(-v)
    q=v.numerator//v.denominator
    return q+(v-q>F(1,2))

def definition(container, ident):
    matches=[x for x in container if xid(x)==ident]
    check(len(matches)==1,f'Expected one definition {ident}, found {len(matches)}')
    return matches[0]

def attrs(d,s):
    a=dict(d.attrib)
    opt=s.get('OPTIONID')
    if opt:
        choices=[x for x in d.findall('OPTION') if xid(x)==opt]
        # The engine saves a Sense Group using OPTIONID, without an OPTION node.
        sense_choice=opt in {'SIGHTGROUP','HEARINGGROUP','SMELLGROUP','RADIOGROUP','TOUCHGROUP','MENTALGROUP'} and xid(s) in {'FLASH','FLASHDEFENSE','DARKNESS','CLAIRSENTIENCE'}
        check(len(choices)==1 or sense_choice,f'Unknown option {xid(s)} {opt}')
        if choices:a.update(choices[0].attrib)
    choice=d.find('CHARACTERISTIC_CHOICE')
    if choice is not None:
        matches=[x for x in choice if x.get('CHARACTERISTIC')=={'MND':'EGO','TGH':'CON','DEF':'PD'}.get(s.get('CHARACTERISTIC'),s.get('CHARACTERISTIC'))]
        check(len(matches)==1,f'Unknown Skill characteristic: {xid(s)} {s.get("CHARACTERISTIC")}')
        a.update(matches[0].attrib)
    return a

def numeric(a,s):
    return F(a.get('BASECOST','0'))+F(s.get('LEVELS','0'))*F(a.get('LVLCOST','0'))/F(a.get('LVLVAL','1'))

def adder(s,d):
    a=attrs(d,s)
    total=numeric(a,s)
    for child in s.findall('ADDER'):
        total+=adder(child,definition(d,xid(child)))
    return total

def childdef(d,s,ident):
    direct=[x for x in d if xid(x)==ident]
    if direct:return direct[0]
    selected=[x for x in d.findall('OPTION') if xid(x)==s.get('OPTIONID')]
    check(len(selected)==1,'No selected child definition '+ident)
    return definition(selected[0],ident)

def moddef(s,d):
    local=[x for x in d.findall('MODIFIER') if xid(x)==xid(s)]
    return local[0] if local else definition(RULES.find('MODIFIERS'),xid(s))

def modifier(s,d):
    md=moddef(s,d)
    amount=numeric(attrs(md,s),s)
    if xid(s)=='CHARGES':
        steps=[F('-2.5'),F('-2'),F('-1.5'),F('-1.25'),F('-1'),F('-.75'),F('-.5'),F('-.25'),F(0)]
        for a in s.findall('ADDER'):
            check(xid(a)=='CONTINUING','Unreviewed Charges construction')
            dur=definition(md,xid(a))
            oa=attrs(dur,a)
            count=int(oa['LVLVAL'])
            idx=steps.index(amount)+count
            amount=steps[idx] if idx<len(steps) else F(idx-(len(steps)-1),4)
        return amount
    for a in s.findall('ADDER'):
        amount+=adder(a,childdef(md,s,xid(a)))
    return amount

def find_def(s):
    if s.tag=='SWIMMING':return definition(RULES.find('CHARACTERISTICS'),xid(s))
    section={'PD':'CHARACTERISTICS','STR':'CHARACTERISTICS','PRE':'CHARACTERISTICS','EGO':'CHARACTERISTICS','RUNNING':'CHARACTERISTICS','SKILL':'SKILLS','TALENT':'TALENTS','PERK':'PERKS','DISAD':'DISADVANTAGES'}.get(s.tag,'POWERS')
    return definition(RULES.find(section),xid(s))

def base(s,d):
    a=attrs(d,s)
    if xid(s) in {'DISCRIMINATORY','TRACKINGSENSE'}:
        selected=s.findall('ADDER')
        check(bool(selected),'Sense modifier has no selected senses')
        check(len({xid(c) for c in selected})==len(selected),'Duplicate sense selection')
        total=F(0)
        for child in selected:
            sense=definition(RULES.find('POWERS'),xid(child))
            check(sense.tag in {'SENSE','SENSEGROUP'},'Invalid selected sense')
            cost=F(d.get('GROUPCOST' if sense.tag=='SENSEGROUP' else 'SENSECOST'))
            check(F(child.get('BASECOST'))==cost,'Saved sense cost differs from template')
            total+=cost
        return total
    if s.get('FAMILIARITY')=='Yes':return F(d.get('FAMILIARITYCOST'))
    b=numeric(a,s)
    if a.get('FIXEDVALUE')=='No':
        b=F(s.get('BASECOST'))
        check(F(a.get('MINCOST','0'))<=b<=F(a.get('MAXCOST','9999')),'Variable cost outside permitted range')
    if xid(s) in {'FLASH','DARKNESS'}:
        group=s.get('OPTIONID')
        check(group in {'SIGHTGROUP','RADIOGROUP'},'Unreviewed Sense Group')
        b=F(d.get('TARGETINGCOST' if group=='SIGHTGROUP' else 'NONTARGETINGCOST'))*F(s.get('LEVELS'))
    for child in s.findall('ADDER'):
        b+=adder(child,definition(d,xid(child)))
    if xid(s)=='REPUTATION' and d.tag=='REPUTATION':
        b=max(F(1),b)*F(s.get('LEVELS'))
    return b

def power_cost(s,common=None):
    common=dict(common or {})
    common.update({xid(m):m for m in s.findall('MODIFIER')})
    if xid(s)=='COMPOUNDPOWER':
        rows=[power_cost(c,common) for c in s if c.tag in {'POWER','PD','SKILL','TALENT'}]
        return (sum(x[0] for x in rows),sum(x[1] for x in rows))
    if s.tag in {'MULTIPOWER','ELEMENTAL_CONTROL','LIST'}:
        d=RULES.find('POWERS')
        b=F(s.get('BASECOST','0'))
    else:
        d=find_def(s)
        if s.tag not in {'SKILL','TALENT'}:
            check(d.get('USESEND')=='No','END remains: '+xid(s))
            check(not any(x.get('XMLID') in {'PLUSONEPIP','PLUSONEHALFDIE','MINUSONEPIP'} for x in d.findall('ADDER')),'Fractional purchase in used power')
        b=base(s,d)
    adv=F(0);lim=F(0)
    for m in common.values():
        check(xid(m) not in {'REDUCEDEND','COSTSEND','DOESBODY','INCREASEDEND'},'Obsolete modifier')
        amount=modifier(m,d)
        if amount>0:adv+=amount
        else:lim-=amount
    active=rnd(b*(1+adv))
    return active,rnd(F(active)/(1+lim))

def simple(s,section):
    if section=='SKILLS' and any(xid(x)==xid(s) for x in RULES.find('SKILL_ENHANCERS')):
        return rnd(base(s,definition(RULES.find('SKILL_ENHANCERS'),xid(s))))
    if section=='MARTIALARTS' and s.tag=='MANEUVER':
        matches=[d for d in RULES.find('MARTIAL_ARTS') if d.get('DISPLAY')==s.get('ALIAS')]
        check(len(matches)==1,'Unknown Martial Maneuver')
        d=matches[0]
    else:
        d=definition(RULES.find('MARTIAL_ARTS' if section=='MARTIALARTS' else section),xid(s))
    result=rnd(base(s,d))
    if section=='DISADVANTAGES' and xid(s)=='VULNERABILITY':
        for m in s.findall('MODIFIER'):
            result=rnd(F(result)*(1+modifier(m,d)))
    return result

def label(s):
    if s.tag in {'POWER','PD'}:
        return (s.get('NAME') or s.get('ALIAS') or xid(s)).replace('|','/')
    return (s.get('NAME') or s.get('INPUT') or s.get('ALIAS') or xid(s)).replace('|','/')

def semantic(n):
    return n.tag,dict(n.attrib),(n.text or '').strip(),[semantic(x) for x in n]

def audit(path, enforce_budget=True):
    r=E.parse(path).getroot();name=path.stem.removesuffix('-Phasmonic')
    embedded=r.find('TEMPLATE')
    check(r.get('TEMPLATE')=='Phasmonic-Superheroic.hdt' or (embedded is not None and embedded.get('id','').endswith('Phasmonic-Superheroic.hdt')), 'Wrong template')
    entries=[x for section in r if section.tag!='TEMPLATE' for x in section.iter()]
    ids=Counter(x.get('ID') for x in entries if x.get('ID'))
    check(all(n==1 for n in ids.values()),'Duplicate IDs')
    for n in entries:
        check(not n.get('PARENTID') or n.get('PARENTID') in ids,'Dangling parent')
        check(n.get('CHARACTERISTIC') not in {'INT','PD','ED','BODY','SPD','END','REC','COM'},'Obsolete characteristic reference')
        check(xid(n) not in {'ARMOR','FORCEFIELD','RKA','HKA','ENDURANCERESERVE','ENDURANCERESERVEREC'},'Obsolete power '+xid(n))
    expected={'STR','DEX','CON','EGO','PRE','PD','STUN','RUNNING','SWIMMING','LEAPING'}
    check({n.tag for n in r.find('CHARACTERISTICS')}==expected,'Characteristic set mismatch')
    rows=[];totals={};purchase_costs={}
    for sec in ['CHARACTERISTICS','SKILLS','PERKS','TALENTS','MARTIALARTS','DISADVANTAGES']:
        total=0
        for s in r.find(sec):
            cost=simple(s,sec)
            if sec=='SKILLS' and s.get('PARENTID'):
                parent=next((x for x in r.find(sec) if x.get('ID')==s.get('PARENTID')),None)
                check(parent is not None,'Missing Skill Enhancer parent')
                enhancer=definition(RULES.find('SKILL_ENHANCERS'),xid(parent))
                allowed={x.text.strip() for x in enhancer.findall('TYPE')}
                actual=definition(RULES.find('SKILLS'),xid(s))
                check(bool(allowed & {x.text.strip() for x in actual.findall('TYPE')}),'Wrong Skill Enhancer type')
                cost=max(1,cost-int(enhancer.get('COSTSAVINGS','0')))
            purchase_costs[s.get('ID')]=cost
            rows.append((sec,label(s),'—','—',cost));total+=cost
        totals[sec]=total
    p=r.find('POWERS');byid={s.get('ID'):s for s in p}
    def commons(s):
        parent=byid.get(s.get('PARENTID'))
        if parent is None:return {}
        c=commons(parent);c.update({xid(m):m for m in parent.findall('MODIFIER')})
        return c
    total=0
    for s in p:
        if s.tag=='LIST':continue
        active,real=power_cost(s,commons(s))
        parent=byid.get(s.get('PARENTID'))
        cost=real
        if parent is not None and parent.tag=='ELEMENTAL_CONTROL':
            ec=F(parent.get('BASECOST'))
            check(active>=2*ec,'EC slot too small: '+name+' '+label(s))
            # Apply inherited/slot limitations after subtracting EC base.
            mods=commons(s);mods.update({xid(m):m for m in s.findall('MODIFIER')})
            d=find_def(s)
            limitation=sum(-modifier(m,d) for m in mods.values() if modifier(m,d)<0)
            cost=rnd((F(active)-ec)/(1+limitation))
        elif parent is not None and parent.tag=='MULTIPOWER':
            check(active<=F(parent.get('BASECOST')),'MP slot exceeds reserve: '+name+' '+label(s)+' '+str(active))
            divisor=10 if s.get('ULTRA_SLOT')=='Yes' else 5
            cost=max(1,rnd(F(real,divisor)))
        purchase_costs[s.get('ID')]=cost
        rows.append(('POWERS',label(s),active,real,cost));total+=cost
    totals['POWERS']=total
    spent=sum(v for k,v in totals.items() if k!='DISADVANTAGES')
    config=r.find('BASIC_CONFIGURATION')
    check(config.get('BASE_POINTS')=='175' and config.get('DISAD_POINTS')=='75', 'Not Standard Superheroic: '+name)
    check(config.get('EXPERIENCE')=='0', 'Experience must be zero: '+name)
    if enforce_budget:check(spent==250, f'{name}: {spent} spent instead of 250')
    if enforce_budget:check(totals['DISADVANTAGES']==75, 'Actual Disadvantages must total 75: '+name)
    categories=Counter()
    for item in r.find('DISADVANTAGES'):
        categories[xid(item)]+=simple(item,'DISADVANTAGES')
    check(all(points<=50 for points in categories.values()), 'Disadvantage category exceeds 50: '+name)
    earned=totals['DISADVANTAGES']
    limit=int(config.get('DISAD_POINTS'))
    available=int(config.get('BASE_POINTS'))+min(earned,limit)+int(config.get('EXPERIENCE','0'))
    result={'name':name,'spent':spent,'disadvantages':earned,'available':available,'remaining':available-spent,'totals':totals,'rows':rows,'purchase_costs':purchase_costs}
    print(name,spent,'spent;',available,'available;',available-spent,'remaining')
    return result

if __name__=='__main__':
    data=[audit(p) for p in sorted((HERE/'characters').glob('*-Phasmonic.hdc'))]
    manifests=[item for name in ['Rulebook-Mapping.json','HDC-Rulebook-Mapping.json'] for item in json.loads((HERE/'characters'/name).read_text())]
    expected={Path(item['file']).stem.removesuffix('-Phasmonic'):250 for item in manifests}
    check({d['name']:d['spent'] for d in data}==expected,'Reviewed totals changed; investigate before packaging')
    (HERE/'characters/Batch-Costs.json').write_text(json.dumps(data,indent=2)+'\n')
    lines=['# Batch cost audit','', 'Source-level audit using the packaged template. HeroDesigner calculations are not application-tested. Costs round at Active Points, Real Cost and Framework slot stages, exact halves down. Available points use base + earned Disadvantages up to the configured limit + experience; an unfilled Disadvantage allowance is not earned points. Every current example is a Standard Superhero: 175 base + 75 actual Disadvantages, 250 spent, 0 experience and 0 unspent points.','']
    for d in data:
        lines += ['## '+d['name'],'',f"Spent **{d['spent']}**; available **{d['available']}**; remaining **{d['remaining']}**. Disadvantages: {d['disadvantages']}.",'','| Section | Total |','| --- | ---: |']
        lines += [f'| {k} | {v} |' for k,v in d['totals'].items()]
        lines += ['','| Section | Purchase | Active | Full Real | Paid |','| --- | --- | ---: | ---: | ---: |']
        lines += [f'| {a} | {b} | {c} | {e} | {f} |' for a,b,c,e,f in d['rows']]
        lines += ['','Full Real is before the Framework discount. Compound Power Active/Real values are sums of component values. Characteristic rows show purchased changes, not free derived bases.','']
    (HERE/'characters/Batch-Costs.md').write_text('\n'.join(lines))



