---
created: 2026-06-07T20:40:06-04:00
modified: 2026-08-31
---

# CHAPTER ONE: CHARACTER CREATION

# Characteristics

Characters have five primary characteristics and two figured characteristics. These characteristics may each be increased at a fixed cost.

| Characteristic | Abbreviation | Starting Value | Cost | Normal Maximum |
| --- | --- | ---: | ---: | ---: |
| Strength | STR | 10 | 1 point per +1 | 20 |
| Dexterity | DEX | 10 | 3 points per +1 | 20 |
| Toughness | TGH | 10 | 3 points per +1 | 20 |
| Mind | MND | 10 | 2 points per +1 | 20 |
| Presence | PRE | 10 | 1 point per +1 | 20 |
| Defense | DEF | TGH/5 | 2 points per +1 | 8 |
| Stamina | STA | TGH x2 | 1 point per +1 | 50 |

## Rounding

Round calculated values to the nearest whole number. An exact half rounds in the character's favor. Round only after completing the calculation.

For example, Dexterity 10 gives OCV and DCV 3, while Dexterity 11 gives OCV and DCV 4. Toughness 12 gives Defense 2, while Toughness 13 gives Defense 3. Stamina normally requires no rounding because it equals twice Toughness.

## Characteristic Rolls

A Characteristic Roll succeeds when the character rolls the target number or less on 3d6. Calculate the target number as:

> **Characteristic Roll = 9 + (Characteristic/5)**

Apply the standard rounding rule. Toughness Rolls use Toughness, Mind Rolls use Mind, and Presence Rolls use Presence. Strength Rolls and Dexterity Rolls continue to use the same formula with Strength and Dexterity.

| Characteristic | Roll |
| --- | --- |
| Toughness Roll | 9 + TGH/5 |
| Mind Roll | 9 + MND/5 |
| Presence Roll | 9 + PRE/5 |

## Combat Values

Calculate both Offensive Combat Value and Defensive Combat Value from Dexterity:

> **OCV = DEX/3**  
> **DCV = DEX/3**

Calculate Mental Combat Value from Mind:

> **MCV = MND/3**

Apply the standard rounding rule. Physical Attack Rolls use the attacker's OCV against the target's DCV. Mental Attack Rolls use the attacker's MCV against the target's MCV. The target number for either is 11 + attacker's Combat Value - target's Combat Value.

## Perception Rolls

Perception Rolls are based on Mind:

> **PER Roll = 9 + MND/5**

Apply the standard rounding rule. Sense-specific modifiers, Enhanced Perception, and situational modifiers apply normally.

## Defense And Stamina

A character's base Defense equals Toughness/5. Add any Defense purchased directly to this value.

A character's base maximum Stamina equals Toughness x2. Add any Stamina purchased directly to this value. A character normally begins with current Stamina equal to maximum Stamina.

## Mental Defense

A character's base Mental Defense equals Mind/5. Apply the standard rounding rule. Additional Mental Defense costs 1 Character Point per +1.

Permanent changes to Mind recalculate base Mental Defense. Temporary changes to Mind do not change Mental Defense.

## Normal Characteristic Maxima

When a campaign uses Normal Characteristic Maxima, the limits are Strength 20, Dexterity 20, Toughness 20, Mind 20, Presence 20, Defense 8, and Stamina 50. A character may exceed a Normal Characteristic Maximum, but each point above the maximum costs twice its normal price.

Normal Characteristic Maxima generally do not apply in Superheroic campaigns unless the GM decides otherwise.

## Permanent And Temporary Changes

Permanent changes to Toughness recalculate the character's base Defense and base maximum Stamina. Defense and Stamina purchased directly are then added to those base values. When a permanent Toughness change alters maximum Stamina, current Stamina changes by the same amount but cannot exceed the new maximum.

Temporary changes to Toughness from Aid, Drain, Suppress, Absorption, Transfer, or another Adjustment Power affect Toughness Rolls and the threshold for becoming Stunned. They do not change Defense or maximum Stamina.

### Adjusting Stamina Directly

Stamina costs 1 Character Point per point for Adjustment Powers.

- **Aid STA** increases current and maximum Stamina by the amount of the Aid. When the Aid fades, maximum Stamina returns toward normal; current Stamina is reduced only if it exceeds the new maximum.
- **Drain STA** and **Suppress STA** reduce current and maximum Stamina by the amount of the effect. Adjusted maximum Stamina cannot fall below 0. When the points return, add them back to both current and maximum Stamina, without raising current Stamina above its restored maximum.
- These rules also apply to the corresponding portions of Transfer and other temporary Adjustment Powers.

A character reduced to 0 Stamina or less by an Adjustment Power becomes unconscious but is stable. Adjustment Powers do not cause dying or death. The death threshold always uses the character's normal, unadjusted maximum Stamina.

## Changes

The fourteen standard characteristics have been reduced to seven.

- **Speed**, **Recovery**, and **Endurance** have been removed.<br><br>

- **Constitution**, together with the living-durability role of **Body**, becomes **Toughness** (TGH).
- **Intelligence** and **Ego** are combined into **Mind** (MND).
- **Presence** and **Comeliness** are combined into **Presence** (PRE).
- Injury formerly tracked through **Body** and **Stun** is tracked through **Stamina** (STA).
- **Body** rolled on attacks becomes **Damage Class** (DC), while an object's listed **Body** becomes **Durability**.
- **Physical Defense** and **Energy Defense** are combined into **Defense** (DEF).<br><br>

- **Strength** (STR) and **Dexterity** (DEX) are unchanged.

For changes to Powers, see [[03 - Chapter Three - Powers|Chapter Three: Powers]].

# Skills

Skills use the rules in this section. A Skill Roll succeeds on 3d6 if the total is equal to or less than the modified target number. Routine tasks performed without pressure do not normally require a roll. A roll is appropriate when the task is difficult, dangerous, opposed, time-sensitive, or dramatically important. Unless a description says otherwise, using a Skill is a Half Phase Action.

## Skill Rolls And Costs

Characteristic-based Skills use one of three rolls:

| Skill type | Base roll | Base cost | +1 to roll |
| --- | ---: | ---: | ---: |
| Agility | 9 + DEX/5 | 3 | 2 |
| Intellect | 9 + MND/5 | 3 | 2 |
| Interaction | 9 + PRE/5 | 3 | 2 |

Apply the standard Phasmonic rounding rule. A Background Skill normally costs 2 Character Points for an 11- roll, +1 Character Point to base it on Mind, and +1 Character Point for each +1 to the roll. The individual Skill description overrides these defaults.

A Familiarity costs 1 Character Point and provides an 8- roll with a Characteristic-based, Knowledge, Professional, or Science Skill. Familiarity cannot benefit from Skill Levels, though situational modifiers still apply. If the character later buys the full Skill, the Familiarity's point counts toward the cost.

A Mind-based Skill Roll, Mind Roll, PER Roll, and Mental Power roll may have the same starting number, but they are separate rolls. A bonus to one does not improve the others unless it expressly says so. All standard INT-based Skills are Mind-based. A Background Skill based on a Characteristic is ordinarily Mind-based unless another surviving Characteristic is clearly more appropriate. A COM-based complementary roll becomes a Presence Roll, and every CON Roll becomes a Toughness Roll.

| Characteristic value | Base roll | General proficiency |
| --- | ---: | --- |
| 2 or less | 9- | Poor |
| 3-7 | 10- | Novice |
| 8-12 | 11- | Competent professional |
| 13-17 | 12- | Skilled |
| 18-22 | 13- | Expert |
| 23-27 | 14- | Master |
| 28-32 | 15- | Exceptional master |
| 33-37 | 16- | Among the world's best |
| 38-42 | 17- | Historic ability |
| 43-47 | 18- | Legendary ability |
| 48-52 | 19- | Superhuman mastery |
| 53-57 | 20- | Incomparable mastery |

Continue the progression by one point of roll for every additional five Characteristic points.

## Opposed And Complementary Skills

In an opposed contest, the acting character rolls first. If they fail, the opposing character usually succeeds without a roll. If they succeed, record the amount by which they made the roll. The opposing character must possess the relevant Skill and succeed by at least the same amount. Stealth, Concealment, Shadowing, and similar Skills may be opposed by PER rather than by the same Skill.

For a Complementary Skill, roll the supporting Skill first. Success grants +1 to the primary roll, plus another +1 for every full two additional points by which the supporting roll succeeds. A failed Complementary roll normally provides no modifier; the GM may impose a penalty when the failure actively makes the task worse. Another character may assist by making a suitable Complementary roll.

After a failed Skill Roll, the character ordinarily cannot repeat exactly the same attempt until circumstances improve enough to provide at least +1, such as better tools, assistance, new information, or more time.

## Time And Skill Modifiers

Taking one step more time than the minimum grants +1 to the roll per step. Performing the task one step faster imposes -3 per step. The GM may limit the bonus when extra time cannot materially improve the task.

| Time Chart step | Duration |
| ---: | --- |
| 1 | 1 Segment or Phase (about 2 seconds) |
| 2 | 1 Turn (6 Segments; about 12 seconds) |
| 3 | 1 minute |
| 4 | 5 minutes |
| 5 | 20 minutes |
| 6 | 1 hour |
| 7 | 6 hours |
| 8 | 1 day |
| 9 | 1 week |
| 10 | 1 month |
| 11 | 1 season (3 months) |
| 12 | 1 year |
| 13 | 5 years |
| 14 | 25 years |
| 15 | 1 century |

| Modifier | Circumstance |
| ---: | --- |
| +3 to +5 | Routine |
| +1 to +3 | Easy; excellent conditions; good equipment; extensive relevant knowledge; especially effective roleplaying |
| -1 to -3 | Difficult; combat conditions for a noncombat Skill |
| -3 to -5 | Extremely difficult |
| -5 or more | Sheer folly |
| -1 to -5 | Poor conditions; poor or missing equipment; extremely unfamiliar subject |

## Skill Summary

In the Cost column, `3/2` means 3 Character Points for the base roll and 2 Character Points for each +1. An asterisk marks a Background Skill that may be based on Mind for +1 Character Point.

| Skill | Type | Base roll | Cost |
| --- | --- | ---: | ---: |
| Acrobatics | Agility | 9 + DEX/5 | 3/2 |
| Acting | Interaction | 9 + PRE/5 | 3/2 |
| Analyze | Intellect | 9 + MND/5 | 3/2 |
| Animal Handler | Interaction | 9 + PRE/5 | 2/2 |
| Autofire Skills | Combat | — | 5 each |
| Breakfall | Agility | 9 + DEX/5 | 3/2 |
| Bribery | Interaction | 9 + PRE/5 | 3/2 |
| Bugging | Intellect | 9 + MND/5 | 3/2 |
| Bureaucratics | Interaction | 9 + PRE/5 | 3/2 |
| Climbing | Agility | 9 + DEX/5 | 3/2 |
| Combat Driving | Agility | 9 + DEX/5 | 3/2 |
| Combat Piloting | Agility | 9 + DEX/5 | 3/2 |
| Combat Skill Levels | Combat | — | 2-10 per level |
| Computer Programming | Intellect | 9 + MND/5 | 3/2 |
| Concealment | Intellect | 9 + MND/5 | 3/2 |
| Contortionist | Agility | 9 + DEX/5 | 3/2 |
| Conversation | Interaction | 9 + PRE/5 | 3/2 |
| Cramming | Intellect | — | 5 |
| Criminology | Intellect | 9 + MND/5 | 3/2 |
| Cryptography | Intellect | 9 + MND/5 | 3/2 |
| Deduction | Intellect | 9 + MND/5 | 3/2 |
| Defense Maneuver | Combat | — | 3-10 |
| Demolitions | Intellect | 9 + MND/5 | 3/2 |
| Disguise | Intellect | 9 + MND/5 | 3/2 |
| Electronics | Intellect | 9 + MND/5 | 3/2 |
| Fast Draw | Agility | 9 + DEX/5 | 3/2 |
| Forensic Medicine | Intellect | 9 + MND/5 | 3/2 |
| Forgery | Intellect | 9 + MND/5 | 2/2 |
| Gambling | Intellect | 9 + MND/5 | 2/2 |
| High Society | Interaction | 9 + PRE/5 | 3/2 |
| Interrogation | Interaction | 9 + PRE/5 | 3/2 |
| Inventor | Intellect | 9 + MND/5 | 3/2 |
| Knowledge Skill | Background | 11- or 9 + MND/5 | 2/1* |
| Language | Background | — | 1-5 |
| Lipreading | Intellect | 9 + MND/5 | 3/2 |
| Lockpicking | Agility | 9 + DEX/5 | 3/2 |
| Martial Arts | Combat | — | 3-5 per maneuver |
| Mechanics | Intellect | 9 + MND/5 | 3/2 |
| Mimicry | Intellect | 9 + MND/5 | 3/2 |
| Navigation | Intellect | 9 + MND/5 | 2/2 |
| Oratory | Interaction | 9 + PRE/5 | 3/2 |
| Paramedics | Intellect | 9 + MND/5 | 3/2 |
| Penalty Skill Levels | Combat | — | 1½-3 per level |
| Persuasion | Interaction | 9 + PRE/5 | 3/2 |
| Power | Varies | 9 + chosen Characteristic/5 | 3/2 |
| Professional Skill | Background | 11- or 9 + MND/5 | 2/1* |
| Rapid Attack | Combat | — | 5 per form |
| Riding | Agility | 9 + DEX/5 | 3/2 |
| Science Skill | Background | 11- or 9 + MND/5 | 2/1* |
| Security Systems | Intellect | 9 + MND/5 | 3/2 |
| Seduction | Interaction | 9 + PRE/5 | 3/2 |
| Shadowing | Intellect | 9 + MND/5 | 3/2 |
| Skill Levels | Special | — | 2-10 per level |
| Sleight Of Hand | Agility | 9 + DEX/5 | 3/2 |
| Stealth | Agility | 9 + DEX/5 | 3/2 |
| Streetwise | Interaction | 9 + PRE/5 | 3/2 |
| Survival | Intellect | 9 + MND/5 | 2/2 |
| Systems Operation | Intellect | 9 + MND/5 | 3/2 |
| Tactics | Intellect | 9 + MND/5 | 3/2 |
| Teamwork | Agility | 9 + DEX/5 | 3/2 |
| Tracking | Intellect | 9 + MND/5 | 3/2 |
| Trading | Interaction | 9 + PRE/5 | 3/2 |
| Transport Familiarity | Background | — | 1 or 2 |
| Two-Weapon Fighting | Combat | — | 10 per form |
| Ventriloquism | Intellect | 9 + MND/5 | 3/2 |
| Weapon Familiarity | Combat | — | 1 or 2 |
| Weaponsmith | Intellect | 9 + MND/5 | 2/2 |

## Skill Descriptions

### Acrobatics

Balances, tumbles, swings, and performs difficult physical maneuvers. Acrobatics may stand the character up as a Zero Phase Action, cross narrow or unstable surfaces, or reduce penalties for unusual movement. Failure usually means lost time, falling, or ending Prone; spectacular failure may cause damage.

### Acting

Portrays emotions, identities, and behavior convincingly. Acting commonly opposes a PER Roll, Conversation, or a relevant Knowledge Skill. Disguise changes appearance; Acting sustains the mannerisms and performance.

### Analyze

Examines one defined class of phenomena, such as combat techniques, magic, or technology, to learn detailed information. Each class is a separate purchase. Analyze does not automatically provide the equipment or other Skills needed to test the subject.

### Animal Handler

Calms, trains, commands, and cares for one category of animals. The first category costs 2 Character Points and each additional category costs 1; +1 with all categories costs 2. An unfamiliar, frightened, injured, or hostile animal imposes penalties. Sapient beings are not animals for this Skill merely because of their appearance.

### Autofire Skills

Each Autofire Skill costs 5 Character Points. Using one is a Full Phase Action and halves DCV; combining several does not halve DCV repeatedly.

| Skill | Effect |
| --- | --- |
| Accurate Sprayfire | Replaces the normal penalty for firing through multiple hexes with a flat -1 OCV. |
| Concentrated Sprayfire | Permits multiple shots at selected targets during sprayfire; -1 OCV in addition to other modifiers. |
| Rapid Autofire | Permits an Autofire attack as each attack in Rapid Fire; every burst uses the same number of shots. |
| Skipover Sprayfire | Permits sprayfire into selected nonadjacent hexes without expending shots on the intervening hexes. |

### Breakfall

Lands safely, rolls with impacts, and avoids being knocked Prone. A successful roll can reduce falling distance for damage, preserve footing after Knockback or a Throw, or safely perform a controlled fall. The GM sets penalties for distance, poor surfaces, Encumbrance, and lack of preparation.

### Bribery

Determines whether a person can be bribed and what inducement is effective. Bribery does not create corruption where none exists and cannot substitute for obtaining the money, favor, leverage, or access offered.

### Bugging

Selects, plants, detects, and removes covert listening or tracking devices. It covers effective placement and counter-surveillance, while Electronics builds or repairs the device and Systems Operation runs complex monitoring equipment.

### Bureaucratics

Navigates organizations, forms, rules, and officials. Success locates the proper office, accelerates a request, avoids procedural traps, or identifies a useful regulation; it does not grant legal authority the character lacks.

### Climbing

Climbs difficult surfaces. Routine ladders and similar surfaces require no roll. Poor handholds, speed, combat, weather, Encumbrance, or carrying another person impose penalties. Failure may mean no progress or a fall.

### Combat Driving And Combat Piloting

Combat Driving governs difficult maneuvers with ground and water vehicles; Combat Piloting governs aircraft and spacecraft. Routine operation requires only the appropriate Transport Familiarity. Use the lower of the operator's Dexterity and the vehicle's Dexterity when Chapter Four calls for a vehicle maneuver roll.

### Combat Skill Levels

Combat Skill Levels apply to the attacks or combat group chosen when purchased. Reassign applicable levels as a Zero Phase Action, normally no more than once per Phase.

| Cost per +1 | Application |
| ---: | --- |
| 2 | One specific attack or maneuver; OCV only |
| 3 | Any three closely related attacks or maneuvers; OCV or DCV |
| 5 | A broad group of attacks, or all hand-to-hand or all ranged combat; OCV or DCV |
| 8 | All combat; OCV or DCV |
| 10 | Overall Level; may also be used as a noncombat Skill Level |

Two applicable levels may add +1 DC instead of +1 OCV or DCV. Under Phasmonic, +1 DC adds +1d6 to either Normal or Killing Damage. A level cannot add half a DC, and there is no separate BODY or STUN option.

### Computer Programming

Writes, modifies, secures, and defeats software. It does not provide authorization, hardware access, or information that the computer does not contain. Opposed intrusion uses Computer Programming versus Computer Programming, modified by system quality and access.

### Concealment

Hides objects or discovers hidden objects through careful search. Concealment normally opposes Concealment or PER. The available space, size of the object, time spent, and familiarity with the location modify the roll.

### Contortionist

Escapes restraints, fits through narrow openings, and performs feats of flexibility. It does not allow passage through an opening smaller than the body could physically traverse or automatically defeat an Entangle; the GM may allow it as a Complementary Skill when the special effect is appropriate.

### Conversation

Draws information from someone through natural discussion without making the purpose obvious. Conversation normally opposes Conversation, a Mind Roll, or a relevant Skill; it does not compel disclosure and works best when the subject has some reason to talk.

### Cramming

For 5 Character Points, the character may spend several hours acquiring temporary Familiarity with one noncombat Skill appropriate to study. The temporary 8- roll lasts until the character uses Cramming again or enough time passes that the material is forgotten. Cramming cannot grant a Power, Talent, Combat Skill, or hands-on knowledge that cannot reasonably be studied.

### Criminology

Collects and interprets physical evidence, reconstructs crimes, and applies investigative procedure. Equipment, laboratory access, time, and chain-of-custody requirements may be necessary. Forensic Medicine handles medical evidence.

### Cryptography

Creates and breaks codes and ciphers. Success and required time depend on the method, sample size, computing tools, and whether the character has a key or known plaintext. Language or Computer Programming may be Complementary.

### Deduction

Draws useful conclusions from known facts. Deduction can point out connections or missing information, but does not manufacture clues and should not replace investigation or player reasoning.

### Defense Maneuver

The levels must be purchased in order. Activating levels I-III is a Half Phase Action; level IV makes activation a Zero Phase Action.

| Total cost | Benefit |
| ---: | --- |
| 3 | I: no attacker counts as attacking from behind. |
| 5 | II: also removes Multiple Attacker bonuses from attackers the character can perceive. |
| 8 | III: removes Multiple Attacker bonuses from all attackers, perceived or not. |
| 10 | IV: functions continuously; Combat Skill Levels assigned to DCV are Persistent for this purpose. |

### Demolitions

Builds, places, identifies, disarms, and safely handles explosives. The roll accounts for timing, shaped charges, blast direction, safety, and available materials. Damage is purchased or taken from the equipment table; the Skill does not create explosive power from nothing. A severe failure may detonate the device or leave a hidden fault.

### Disguise

Changes apparent identity through clothing, cosmetics, prosthetics, and manner. Disguise opposes PER, Criminology, or a relevant familiarity with the person portrayed. Acting is Complementary for behavior and voice; Mimicry is needed for an exact voice.

### Electronics

Builds, diagnoses, modifies, and repairs electronic devices. Computer Programming controls software and Mechanics handles primarily mechanical systems. Appropriate tools, parts, plans, and time modify the roll.

### Fast Draw

Readies a weapon or accessible item as a Zero Phase Action on a successful roll. Failure means the character must spend the normal time to ready it; a severe failure may drop it. Fast Draw is bought by category when materially different techniques are involved.

### Forensic Medicine

Determines cause and time of death, identifies injury and disease, and analyzes medical evidence. It can detect Simulate Death with an unmodified roll given sufficient examination time. It does not provide emergency treatment; that is Paramedics.

### Forgery

Creates or detects false documents, money, art, credentials, or other items. One broad category costs 2 Character Points; a narrow subcategory costs 1; +1 with all purchased categories costs 2. Forgery normally opposes Forgery or a suitable PER Roll, with equipment, specimens, and time as major modifiers.

### Gambling

Knows games of chance, evaluates odds, detects cheating, and cheats. One broad category costs 2 Character Points or a narrow subcategory costs 1; +1 with all categories costs 2. Opposed play uses Gambling versus Gambling; chance still matters when no character can control the outcome.

### High Society

Knows elite customs, etiquette, notable people, and institutions. Success avoids social errors, gains proper introductions, or recognizes rank and fashion; it does not itself persuade or deceive.

### Interrogation

Extracts information through sustained questioning, pressure, deception, or intimidation. Oppose it with a Mind Roll, Resistance, or an appropriate Skill. Interrogation does not guarantee truth; the GM should distinguish breaking resistance from verifying the answer.

### Inventor

Designs new devices, processes, or applications. The character also needs the Skills required to understand and build the invention, such as Electronics, Mechanics, Weaponsmith, or a Science Skill. Difficulty depends on novelty and Active Points; time, facilities, and research are essential.

### Knowledge Skill

Represents factual knowledge of a subject. Common forms include Area Knowledge, City Knowledge, Cultural Knowledge, and general Knowledge Skills. A narrow subject costs 2 Character Points for 11-; +1 bases it on Mind; each +1 thereafter costs 1. The GM determines what facts are routine, obscure, or unavailable.

### Language

Each Language is purchased separately. Related languages may grant Familiarity or a bonus at the GM's discretion.

| Points | Fluency |
| ---: | --- |
| 1 | Basic conversation |
| 2 | Fluent conversation |
| 3 | Completely fluent, with an accent |
| 4 | Idiomatic; may imitate regional or native usage with a successful Mind Roll |
| 5 | Native fluency; literacy included when normal for the setting |

Literacy may be free, universal, restricted, or a separate 1-point purchase according to the campaign. Linguist reduces the cost of each Language by 1, to a minimum of 1 point; a 1-point Language bought with Linguist provides fluent conversation.

### Lipreading

Understands speech by observing visible mouth movements. Distance, angle, lighting, facial covering, unfamiliar language, and rapid or indistinct speech modify the roll. Lipreading provides only what can actually be seen and requires the character to know the language.

### Lockpicking

Opens mechanical locks and similar devices without the proper key. Electronic systems ordinarily require Security Systems. Tools, lock quality, time, and attempts to avoid evidence of tampering modify the roll.

### Martial Arts

Martial Arts is a group of purchased maneuvers, not a Skill Roll. A character must spend at least 10 Character Points on maneuvers. Maneuvers do not cost END.

| Maneuver | Cost | Phase | OCV | DCV | Effect |
| --- | ---: | :---: | :---: | :---: | --- |
| Choke Hold | 4 | ½ | -2 | +0 | Grab one limb; 2d6 Normal NND; target cannot speak |
| Defensive Strike | 5 | ½ | +1 | +3 | Strength Strike |
| Killing Strike | 4 | ½ | -2 | +0 | 2d6 base Killing Strike; Strength adds normally |
| Legsweep | 3 | ½ | +2 | -1 | Strength Strike +1 DC; target falls |
| Martial Block | 4 | ½ | +2 | +2 | Block; may Abort |
| Martial Disarm | 4 | ½ | -1 | +1 | Disarm with +10 Strength for the opposed roll |
| Martial Dodge | 4 | ½ | — | +5 | Dodge against all attacks; may Abort |
| Martial Escape | 4 | Varies | +0 | +0 | +15 Strength for escaping a Grab |
| Martial Grab | 3 | ½ | -1 | -1 | Grab two limbs; +10 Strength for holding on |
| Martial Strike | 4 | ½ | +0 | +2 | Strength Strike +2 DC |
| Martial Throw | 3 | ½ | +0 | +1 | Strength plus velocity damage; target falls |
| Nerve Strike | 4 | ½ | -1 | +1 | 2d6 Normal NND |
| Offensive Strike | 5 | ½ | -2 | +1 | Strength Strike +4 DC |
| Sacrifice Throw | 3 | ½ | +2 | +1 | Strength Strike; attacker and target fall |
| +1 Damage Class | 4 | — | — | — | Adds +1 DC to all purchased Martial Maneuvers |
| Weapon Element | 1 | — | — | — | Permits the style with one Weapon Familiarity category |

Choke Hold's defined defenses are rigid neck protection, a suitable Force Field, or Self-Contained Breathing. Nerve Strike's defined defenses are rigid protection over vulnerable areas, a suitable Force Field, or Lack Of Weakness. Once a Choke Hold has rendered a target unconscious, continued application inflicts 1 Killing Stamina damage per Phase without Defense. Extra Damage Classes increase the Choke Hold's NND dice rather than its holding Strength.

When used with a weapon, substitute the weapon's damage for Strength and add the maneuver's listed DCs. A Killing Strike inflicts Killing Damage. Each purchased Damage Class adds +1d6 under Phasmonic. The combined bonus from Strength, maneuvers, Combat Skill Levels, velocity, and similar sources remains subject to the normal doubling limit.

### Mechanics

Builds, diagnoses, modifies, and repairs mechanical devices and machinery. Electronics governs primarily electronic systems. Proper tools, parts, plans, and time modify the roll.

### Mimicry

Imitates voices and other reproducible sounds. It normally opposes a Hearing PER Roll or familiarity with the original. Mimicry reproduces sound; Acting supplies convincing word choice and behavior, while Languages supply comprehension.

### Navigation

Finds position, plans routes, and avoids becoming lost in one environment category. The first category costs 2 Character Points and each additional category costs 1; +1 with all categories costs 2. Common categories include land, marine, air, and space. Maps, instruments, weather, unfamiliar terrain, and available landmarks modify the roll.

### Oratory

Influences a group through a prepared or public address. Oratory changes mood and opinion but does not grant direct control. Audience attitude, size, shared language, preparation, and competing speakers modify the roll.

### Paramedics

Provides emergency diagnosis, first aid, and stabilization. It is Mind-based. A successful roll provides the benefit described under [[../02 - Chapter Two - Combat And Adventuring/02 - Chapter Two - Combat And Adventuring#Assistance And Medical Care|Assistance And Medical Care]]; it does not directly restore Stamina. Treat a standard reference to repairing BODY on an object, vehicle, or device as repairing the same amount of Durability.

### Penalty Skill Levels

Penalty Skill Levels offset one specified kind of negative OCV modifier, such as Range or Hit Location penalties. They cannot raise OCV above its unpenalized value, add damage, increase DCV, cancel an unfamiliar-weapon penalty, or cancel a maneuver's inherent OCV penalty.

| Cost per +1 | Application |
| ---: | --- |
| 1½ | One specified penalty with one attack |
| 2 | One specified penalty with three related attacks or a tight group |
| 3 | One specified penalty with all attacks |

### Persuasion

Convinces another person through argument, appeal, or negotiation. Persuasion normally opposes a Mind Roll or Persuasion. It cannot make a target accept an obviously ruinous proposition without extraordinary leverage and does not replace Mind Control.

### Power

Controls or improvises with a defined Power or coherent special effect. Choose the governing Characteristic when purchased: Mind for Mental Powers and intellectual control, Dexterity for precise physical manipulation, Presence for force of personality, or another Characteristic approved by the GM. Power Skill cannot exceed the Power's purchased capabilities, permanently alter its build, or waive required Advantages.

### Professional Skill

Represents practical competence in an occupation, craft, or routine activity. It costs 2 Character Points for 11-, +1 to base it on Mind or another appropriate Characteristic, and +1 for each +1 thereafter. Professional Skill includes ordinary tools and procedures but not separate specialized Skills the job genuinely requires.

### Rapid Attack

Costs 5 Character Points separately for hand-to-hand or ranged combat. It allows Sweep for hand-to-hand attacks or Rapid Fire and Autofire Skills for ranged attacks to be performed as a Half Phase Action. It does not remove the maneuvers' attack or defense modifiers.

### Riding

Controls a living mount during combat or difficult maneuvers. Routine riding requires the appropriate Transport Familiarity. Riding includes Familiarity with one 1-point class of mount and covers ordinary care of familiar mounts.

### Science Skill

Represents formal knowledge of one science. It costs 2 Character Points for 11-, +1 to base it on Mind, and +1 for each +1 thereafter. Science explains and analyzes; Inventor designs new applications, and practical construction may require Electronics, Mechanics, or another Skill.

### Security Systems

Installs, operates, detects, bypasses, and repairs alarms, locks, traps, and access-control systems. Lockpicking governs ordinary mechanical locks, Electronics repairs components, and Computer Programming attacks software. A system may require several Skills.

### Seduction

Uses personal appeal to create attraction, trust, or intimacy. Seduction normally opposes a Mind Roll or Seduction and cannot compel conduct contrary to the target's fundamental preferences or consent. Acting, Conversation, and an appropriate Presence Roll may be Complementary.

### Shadowing

Follows or observes a subject without being noticed and detects or loses a tail. It normally opposes Shadowing or PER. Crowds, terrain, traffic, familiarity with the area, and abrupt changes of transport modify the roll. Bugging is required for covert electronic surveillance.

### Skill Levels

Skill Levels add +1 to one eligible roll at a time and may be reassigned as a Zero Phase Action, normally no more than once per Phase.

| Cost | Application |
| ---: | --- |
| 2 | One Skill or Characteristic Roll |
| 3 | Any three related Skills |
| 5 | One broad group of similar Skills |
| 8 | All noncombat Skills |
| 10 | Overall Level: any Skill, Characteristic, PER, Contact, or other approved roll; may function as a Combat Skill Level |

### Sleight Of Hand

Performs palming, picking pockets, covert exchanges, and similar manual deception. It normally opposes PER or Sleight Of Hand. Object size, clothing, attention, contact, and preparation modify the roll.

### Stealth

Moves or remains unnoticed. Stealth normally opposes PER. Cover, lighting, sound, movement rate, Encumbrance, senses used, and observers' alertness modify the roll. Invisibility prevents perception by selected Senses; Stealth avoids notice through skill.

### Streetwise

Finds people, goods, rumors, and unwritten rules in criminal or informal communities. Success establishes a useful approach or contact but does not automatically purchase contraband, guarantee cooperation, or replace a Contact.

### Survival

Finds food, water, shelter, and safe routes; predicts ordinary environmental dangers; and remains functional in one environment group. A broad environment costs 2 Character Points or a narrow subenvironment costs 1; +1 with all known environments costs 2. Survival does not negate Chapter Four hazards, but may avoid exposure or provide useful bonuses.

### Systems Operation

Operates complex communications, sensor, electronic-warfare, or remote-control systems. It does not build or repair the hardware. Each unfamiliar or unusually sophisticated system may impose a penalty or require an appropriate Familiarity.

### Tactics

Plans and evaluates combat, recognizes formations and likely intentions, and coordinates use of terrain and resources. Success supplies useful information or a situational advantage determined by the GM; it does not grant extra Actions or override side-based action order.

### Teamwork

Coordinates attacks with allies. Each participant rolls Teamwork as required by the combat rules; a character's Skill improves only their own ability to coordinate. Teamwork does not require a separate purchase for each partner.

### Tracking

Follows and interprets physical trails and conceals one's own. Tracking normally opposes Tracking when the quarry deliberately hides the trail. Terrain, weather, age of the trail, group size, and pace modify the roll.

### Trading

Negotiates price and terms. Use an opposed Trading roll, or oppose it with a Mind Roll when the other party lacks Trading. The degree of success determines the quality of the bargain; the Skill does not create goods or money.

### Transport Familiarity

One point grants routine operation of a narrow class of vehicle or mount; 2 points buys a category marked as purchasable as a group. It also grants an 8- roll for difficult operation. Combat maneuvering requires Combat Driving, Combat Piloting, or Riding.

| Group-purchasable categories | Separately purchased examples |
| --- | --- |
| Riding Animals | Camels, equines, flying beasts, huge beasts, swimming beasts |
| Common Motorized Ground Vehicles | Small vehicles, large vehicles |
| Science-Fiction And Space Vehicles | Early spacecraft, spaceplanes, grav vehicles, personal, commercial, industrial, military craft, mobile stations |
| Mecha | Anthropomorphic, beast-shaped, hybrid or transforming mecha |
| Must be purchased separately | Bicycles, carts, chariots, motorcycles, construction vehicles, military vehicles, trains, aircraft, helicopters, cold-weather vehicles, boats, ships, submarines, parachuting, SCUBA, skiing, skating, surfing, and similar specialist vehicles |

### Two-Weapon Fighting

Buy hand-to-hand and ranged versions separately for 10 Character Points each. The Skill permits Sweep or Rapid Fire with two one-handed weapons, removes the off-hand penalty, removes the first -2 OCV multiple-attack penalty, and replaces halved DCV with -2 DCV. Further attacks take the normal cumulative penalty. It remains a Full Phase Action unless the character also has the applicable Rapid Attack. Strength adds normally to both eligible hand-to-hand attacks. Two-Weapon Fighting grants attacks, not additional Phases.

### Ventriloquism

Makes the character's voice appear to originate elsewhere and conceals lip movement. It opposes Hearing PER and suffers -1 for every 1 inch between the character and the apparent source. Mimicry is required to reproduce another person's voice.

### Weapon Familiarity

One point covers a narrow weapon category; 2 points covers a purchasable broad group. Without the required Familiarity, the character suffers -3 OCV. Familiarity removes only that penalty, not a weapon's inherent modifiers. Everyone has Familiarity with Unarmed Combat, Clubs, Fist-Loads, and Thrown Rocks.

| Broad group (2 points where allowed) | Included or separately purchased categories |
| --- | --- |
| Common Melee Weapons | Axes/maces/hammers/picks, blades, clubs, fist-loads, polearms/spears, two-handed weapons |
| Uncommon Melee Weapons | Flails, garrote, lances, nets, staffs, whips, and campaign-specific weapons; buy separately |
| Common Martial Arts Weapons | Chain/rope weapons, karate weapons, staffs, rings, fans, and style-specific groups |
| Common Missile Weapons | Bows, crossbows, javelins, thrown knives/axes/darts, thrown rocks |
| Uncommon Missile Weapons | Atlatls, blowguns, boomerangs, slings, specialty thrown weapons; buy separately |
| Siege Engines | Ballistae, catapults, onagers, trebuchets, and similar engines |
| Early Firearms | Muzzleloaders, matchlocks, wheellocks, flintlocks, early percussion arms |
| Small Arms | Assault rifles/LMGs, handguns, rifles, shotguns, submachine guns, thrown grenades |
| Uncommon Modern Weapons | Flamethrowers, grenade launchers, heavy machine guns, shoulder-fired weapons; buy separately |
| Emplaced Weapons | Anti-aircraft and anti-tank guns, artillery, howitzers, mortars, recoilless guns |
| Vehicle Weapons | Buy separately for each vehicle or sufficiently similar weapon system |

### Weaponsmith

Builds, identifies, maintains, modifies, and repairs one weapon category. The first category costs 2 Character Points and each additional category costs 1; +1 with all categories costs 2. Demolitions is required for explosives and Inventor for genuinely new designs.

| Category | Examples |
| --- | --- |
| Muscle-powered hand-to-hand | Swords, knives, axes, maces, polearms, clubs |
| Muscle-powered ranged | Bows, crossbows, javelins, throwing blades |
| Firearms | Pistols, rifles, shotguns, machine guns |
| Missiles And Rockets | Guided missiles, rockets, launchers |
| Chemical | Tear gas, nerve agents |
| Biological | Bacteriological and virological agents |
| Incendiary | Flamethrowers, napalm, thermite, phosphorus |
| Energy | Lasers, blasters, magnetic weapons, tasers |

## Skill Enhancers

Each Skill Enhancer costs 3 Character Points, may be purchased once, and reduces the cost of each affected ability by 1 Character Point, to a minimum of 1. A Background Skill reduced to 1 point still receives an 11- roll.

| Skill Enhancer | Affects |
| --- | --- |
| Jack Of All Trades | Professional Skills |
| Linguist | Languages; a 1-point Language provides fluent conversation |
| Scholar | General Knowledge Skills, excluding Area, City, and Cultural Knowledge |
| Scientist | Science Skills |
| Traveler | Area, City, and Cultural Knowledge learned through experience |
| Well-Connected | Contacts and Favors; two Favors may be bought for 1 point |

# Talents

## Talent Summary

| Talent | Status | Cost | Effect |
| --- | --- | ---: | --- |
| Absolute Range Sense | Retained | 3 | Accurately gauges distance |
| Absolute Time Sense | Retained | 3 | Accurately gauges elapsed time |
| Ambidexterity | Retained | 3/6/9 | Reduces the off-hand penalty to -2/-1/0 |
| Bump Of Direction | Retained | 3 | Always knows direction and vertical orientation |
| Combat Luck | Revised | 6+ | +3 Hardened Defense per purchase |
| Combat Sense | Revised | 15/1 | Locates adjacent hand-to-hand opponents without a Targeting Sense |
| Danger Sense | Revised | 15+ | Warns of danger using a Mind-based PER Roll |
| Double Jointed | Retained | 4 | +1 to +3 to suitable Contortionist or Breakfall rolls |
| Eidetic Memory | Revised | 5 | Exact recall of deliberately memorized sensory information |
| Environmental Movement | Retained | 1-4 | Cancels specified environmental penalties |
| Lightning Calculator | Retained | 3 | Performs mathematical calculations rapidly |
| Lightning Reflexes | Removed | — | Ordinary action order does not use effective Dexterity |
| Lightsleep | Revised | 3 | Makes an unpenalized Hearing PER Roll to awaken |
| Perfect Pitch | Retained | 3 | Identifies exact pitch and grants +1 to music-related rolls |
| Resistance | Revised | 1+ | +1 per point to resist interrogation or questioning |
| Simulate Death | Revised | 3/1 | Enters a deathlike trance |
| Speed Reading | Retained | 4+ | Reads ten times as fast; each +2 points multiplies speed by another ten |
| Universal Translator | Revised | 20/1 | Interprets unfamiliar communication with a Mind Roll |

## Talent Descriptions

### Absolute Range Sense

The character can determine the distance to any object within Line Of Sight without tools or a roll. This does not cancel Range Modifiers.

### Absolute Time Sense

The character accurately knows elapsed time without external references or a roll.

### Ambidexterity

The normal off-hand penalty is -3 OCV or -3 to a Skill Roll. Ambidexterity reduces it to -2 for 3 Character Points, -1 for 6, or 0 for 9. It never grants another attack or Phase.

### Bump Of Direction

The character always knows direction and whether they are above or below the local ground level. It does not reveal the route through a maze, though it normally grants at least +2 to suitable Navigation Rolls.

### Combat Luck

**Cost:** 6 Character Points per +3 Defense

Each purchase adds +3 unified Defense. This Defense is Hardened and combines with other applicable Defense. Combat Luck does not apply while the character is asleep, unconscious, Stunned, deliberately accepts an attack, or knowingly takes an Action that injures them. If Surprised, the GM may require a PER Roll to notice the attack in time.

### Combat Sense

**Cost:** 15 Character Points for 9 + MND/5; +1 to the roll per +1 Character Point; +2 Character Points to function as a Sense

A successful roll lets the character locate and fight opponents in their own or an adjacent hex without the OCV or DCV penalty for lacking a Targeting Sense. Roll each Phase as a Half Phase Action unless bought as a Sense. It does not work at range or extend through Reach or Stretching. A failed roll leaves the ordinary perception penalties in place.

### Danger Sense

Danger Sense uses the character's Mind-based PER Roll. The basic 15-point form requires a Half Phase Action and warns of danger to the character in combat. A successful roll prevents Surprise and permits full DCV; success by half identifies the danger well enough to attack it at full OCV when otherwise possible. Danger Sense is not part of an ordinary Sense Group.

| Cost | Improvement |
| ---: | --- |
| +2 | Functions continuously as a Sense |
| +1 | +1 to the Danger Sense roll |
| +5 | Detects dangers out of combat |
| +10 | Detects any danger, even one imperceptible to ordinary Senses |
| +5 | Covers anyone in the immediate vicinity |
| +10 | Covers anyone in the general area, such as a city |
| +15 | Covers any approved area, ordinarily no larger than a planet |
| -5 | Intuitional: no precise identification on a half roll; limited to the immediate vicinity and cannot detect any danger |

### Double Jointed

Provides +1 to +3 to Contortionist and, when appropriate, Breakfall Rolls. The GM sets the bonus according to whether unusual flexibility materially helps.

### Eidetic Memory

The character precisely recalls sensory information deliberately studied or memorized. It applies to all Senses unless Limited. It does not grant Skills, prevent ordinary forgetting of information not memorized, or turn reading about a practical task into full proficiency. Its functional build is +5 to Mind Rolls only to recall memorized or perceived information.

### Environmental Movement

Buy this separately for each environment. It removes specified OCV, DCV, movement, Damage Class, and Skill penalties caused solely by that environment; it does not prevent direct environmental damage or remove a condition that physically makes an Action impossible.

| Example | Cost |
| --- | ---: |
| Icewalking or Supreme Balance | 1-3 |
| Aquatic Movement | 3 |
| No penalties from intoxication | 3 |
| Zero-gravity training | 4 |

### Lightning Calculator

The character performs correct mathematical operations at extraordinary speed, provided the inputs are accurate. A four-digit multiplication takes a Full Phase; a complex orbital calculation may take a Turn or longer.

### Lightning Reflexes

**Status:** Removed

Phasmonic does not use effective Dexterity to determine ordinary action order. Existing Lightning Reflexes should be refunded. A narrow benefit such as faster Fast Draw should instead be bought as a Skill bonus or another GM-approved ability that does not grant an extra or earlier Phase.

### Lightsleep

The character makes an ordinary Mind-based Hearing PER Roll to awaken instead of taking the usual -6 sleeping penalty. Stealth opposes this roll normally. A successful Mind Roll conceals that the character has awakened.

### Perfect Pitch

The character identifies the exact pitch of a musical tone without a roll and receives +1 to music-related Skill Rolls when pitch recognition helps.

### Resistance

Each Character Point adds +1 to Mind Rolls to resist interrogation or questioning, or imposes -1 on a polygraph operator trying to detect deception. Resistance does not protect against Mental Powers, does not modify Pushing, and does not use the removed BODY-wound rules.

### Simulate Death

**Cost:** 3 Character Points; +1 to the activation roll per +1 Character Point

Preparing to enter the trance takes 5 minutes. The character chooses its duration or waking condition, then makes a Mind Roll. Reduce the roll by -1 for each step up the Time Chart when entering more quickly.

While simulating death, the character's Nonpersistent Powers turn off. The character cannot act, make PER Rolls, or perceive their surroundings, and gains no Life Support unless purchased separately. Only the chosen duration or waking condition ends the trance. The character's metabolic rate falls to one-tenth normal. A Paramedics Roll at -5 or a normal Forensic Medicine Roll given sufficient time detects the trance.

On an ordinary failure, the character does not enter the trance. If the roll fails badly or is an 18, the character enters an uncontrolled trance and makes a Toughness Roll. Success extends the trance by 1d6 hours. Failure reduces current Stamina to 0 if it is higher and resolves [[../02 - Chapter Two - Combat And Adventuring/02 - Chapter Two - Combat And Adventuring#Death And Dying|Death And Dying]] as though Killing Damage had reduced the character to 0 Stamina.

### Speed Reading

For 4 Character Points the character reads ten times as quickly. Each additional 2 points multiplies reading speed by another ten. Speed Reading does not improve comprehension and combines with Eidetic Memory only for information the character can actually perceive and understand.

### Universal Translator

**Cost:** 20 Character Points for a Mind Roll; +1 to the roll per +1 Character Point

On a successful Mind Roll, the character understands an unfamiliar deliberate communication and can make a crude response if physically capable. Apply -1 to -3 for radically unfamiliar forms and +1 to +3 for forms related to known languages. Extra time provides normal Skill bonuses.

Universal Translator does not decode encryption, provide cultural context, read emotions or lies, interpret mathematics as language, communicate with nonsapient animals, or grant permanent knowledge of the language. The character must roll for each communication and retains an obvious accent. Limitations may restrict it to a family of languages, planet, culture, or medium.

# Disadvantages

The standard system Disadvantages remain available at their standard values except where this section revises them.

## General Disadvantage Conversions

| Standard distinction | Phasmonic conversion |
| --- | --- |
| STUN damage | Normal Damage to Stamina unless the revised entry says otherwise |
| BODY damage intended to cause serious injury or death | Killing Damage to Stamina |
| BODY rolled as attack force or magnitude | Damage Class |
| BODY belonging to an object, barrier, vehicle, or device | Durability |
| Separate BODY and STUN choices or purchases | One Stamina effect; do not buy the distinction twice |
| INT or EGO Roll | Mind Roll |
| CON Roll | Toughness Roll |

Normal and Killing Damage use the same dice and Defense. Their difference is what happens at 0 Stamina: Normal Damage causes unconsciousness but not dying, while Killing Damage can cause dying or death. Damage Class measures an attack or effect; it is not a second damage track.

## Age

**Status:** Revised

Age remains available only when Normal Characteristic Maxima apply. Its values remain 5 Character Points for Age 40+, 10 for Age 60+, and 15 for Age 10 or younger. Replace the standard maxima table with this one:

| Characteristic | Normal | Age 40+ | Age 60+ | Age 10- |
| --- | ---: | ---: | ---: | ---: |
| STR | 20 | 15 | 10 | 5 |
| DEX | 20 | 20 | 20 | 12 |
| TGH | 20 | 15 | 10 | 8 |
| MND | 20 | 25 | 30 | 12 |
| PRE | 20 | 25 | 30 | 8 |
| DEF | 8 | 6 | 4 | 3 |
| STA | 50 | 40 | 30 | 15 |
| Running | 10" | 8" | 6" | 6" |
| Swimming | 5" | 4" | 3" | 3" |
| Leaping | 5" | 3" | 2" | 2" |

The standard 20-point Normal Characteristic Maxima Disadvantage otherwise remains unchanged.

## Dependence

**Status:** Revised

At each deprivation interval, a Dependence that inflicts damage rolls its listed dice as Normal Damage directly against Stamina; Defense does not apply. Once the character is at 0 Stamina or less, later deprivation intervals inflict Killing Damage instead, so continued deprivation can cause dying or death. The character cannot Recover Stamina lost to the Dependence until obtaining the required substance. When the substance is obtained, that Stamina ordinarily returns immediately, though the GM may require normal Recovery or medical care when appropriate to the special effect.

The Loss Of Power and Incompetence options retain their standard values. Weakness applies -3 per interval to Strength, Dexterity, Toughness, Mind, Presence, Defense, and both current and maximum Stamina as temporary adjustments; it uses the normal rules for temporary Characteristic changes. Addiction uses Mind Rolls to resist cravings and to buy off the Disadvantage. The standard frequency, effect, and time values remain unchanged.

## Enraged And Berserk

**Status:** Revised

Use the standard circumstance, activation, recovery, and Berserk values. Test the listed chance in each Phase in which the triggering circumstance applies. An Enraged character cannot use defensive maneuvers or assign Combat Skill Levels to DCV and ordinarily uses their familiar attack at full strength. A Berserk character cannot distinguish friend from foe and must assign all applicable Combat Skill Levels to OCV or damage.

The character may attempt the listed recovery roll after the provoking target is defeated or unavailable, when another character tries to calm them, or when another circumstance could reasonably end the frenzy. If the character has made no recovery attempt during the Turn, they receive one free attempt at the end of the Turn.

## Psychological Limitation

**Status:** Revised

Every standard EGO Roll to resist or temporarily overcome a Psychological Limitation becomes a Mind Roll. Its frequency, intensity, and Character Point values are unchanged.

## Susceptibility

**Status:** Revised

On exposure and at each listed interval, roll the Susceptibility dice as Normal Damage directly against Stamina; Defense does not apply. The character cannot Recover Stamina lost to the Susceptibility while exposure continues. Once the character is at 0 Stamina or less, later occurrences inflict Killing Damage instead and can cause dying or death.

A Susceptibility bought twice may inflict Killing Damage from the first exposure. This replaces the option to inflict both BODY and STUN. For a non-damaging effect, each listed 1d6 may still be replaced with 10 Active Points of an appropriate attack with the GM's permission. The standard condition, frequency, and dice values remain unchanged.

## Vulnerability

**Status:** Revised

Vulnerability multiplies the attack's rolled Stamina damage by 1½ or 2 before applying Defense. There are no separate BODY and STUN Vulnerabilities, and a character cannot buy both against the same attack form. When converting a character that has both, retain one multiplier and recalculate the Disadvantage points. The attack remains Normal or Killing Damage as originally defined.

Vulnerability does not alter the attack's DC, Knockback, or Active Points. Against a non-damaging attack, multiply the rolled effect total instead. The standard commonness and multiplier values remain unchanged.

Against a structure, multiply the attack's fixed DC before applying structural Defense.
