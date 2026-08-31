---
created: 2026-08-31
modified: 2026-08-31
---

# CHAPTER FOUR: EQUIPMENT AND ENVIRONMENT

This chapter converts the standard equipment, environmental, object, vehicle, base, automaton, animal, and ordinary NPC rules. Rules not changed here remain as written in Appendix 1.

# General Conversion Rules

Use these rules whenever a standard table or description has not been reproduced below.

- Replace **BODY rolled** for an attack or hazard with the effect's fixed **Damage Class (DC)**. Do not roll the dice or count BODY.
- Replace an object's, wall's, vehicle's, base's, or structural automaton's **BODY score** with **Durability** at the same numerical value.
- Replace damage to a living target's BODY or STUN with **Stamina damage**. Use Normal Damage for nonlethal effects and Killing Damage for effects that can make the target begin dying.
- Replace an HKA with a Hand-to-Hand Attack bought as Killing Damage. Replace an RKA with an Energy Blast bought as Killing Damage.
- Ignore END costs and all REC, END, SPD, resistant-defense, Physical-versus-Energy Defense, and STUN Multiplier rules unless a Phasmonic rule specifically restores one.

## Converting Standard Killing Damage Dice

The standard system bought 1d6 of Killing Damage for 15 Active Points. Phasmonic buys 1d6 of either damage type for 5 Active Points. To preserve Active Points and Damage Classes, convert standard Killing Damage as follows:

| Standard Killing Damage | Phasmonic Killing Damage | DC |
| ---: | ---: | ---: |
| 1 point | 1d6 | 1 |
| 1d6-1 or ½d6 | 2d6 | 2 |
| 1d6 | 3d6 | 3 |
| 1d6+1 | 4d6 | 4 |
| 1½d6 | 5d6 | 5 |
| 2d6 | 6d6 | 6 |
| 2d6+1 | 7d6 | 7 |
| 2½d6 | 8d6 | 8 |
| 3d6 | 9d6 | 9 |

For larger attacks, calculate the standard attack's DCs: each full d6 supplies 3 DCs, a trailing +1 supplies 1 DC, a half die supplies 2 DCs, and a trailing -1 subtracts 1 DC. The Phasmonic attack rolls that many d6 of Killing Damage. Standard Normal Damage dice do not change.

# Weapons And Armor

## Reading The Standard Weapon Tables

Use the standard hand-to-hand weapon, muscle-powered ranged weapon, firearm, explosive, and vehicle weapon tables with these changes:

- Keep OCV, Range Modifier, Shots, STR Minimum, Length, mass, Areas Of Effect, Charges, and weapon notes.
- Delete the STUNx column and any Increased or Reduced STUN Multiplier notation.
- An entry marked **N** keeps its listed number of dice and inflicts Normal Damage.
- Every other ordinary weapon-damage entry is Killing Damage and is converted with the table above. An explicit **K** confirms Killing Damage.
- An entry marked **E** describes an energy special effect only. Unified Defense applies unless the attack has AVLD, NND, or another specific defense rule.
- Hand-to-hand weapons are built from Hand-to-Hand Attack; ranged weapons are built from Energy Blast. Either Power may be bought as Normal or Killing Damage.
- An old reference to an attack's BODY, such as for penetrating a barrier, uses the weapon's DC.

The listed Active and Real Costs normally remain unchanged because this conversion preserves the attack's Active Points. Recalculate a weapon only if its construction includes a removed modifier such as Does BODY or a STUN Multiplier modifier.

## Strength Minimum And Added Damage

STR Minimum remains a weapon-handling requirement. For every full 5 points by which a wielder's Strength is below the minimum, they suffer -1 OCV and -1 DC with the weapon. Do not charge extra Stamina or END.

Each full 5 Strength adds 1 DC to an appropriate hand-to-hand attack. For a weapon taken directly from a standard table with STR Minimum, only Strength above that minimum adds damage, as specified by the table's Adding Damage notes. Apply the normal doubling limit: Strength, Martial Maneuvers, Combat Skill Levels, movement, and similar bonuses combined cannot add more DCs than the weapon's base DCs unless a rule specifically says otherwise. Muscle-powered ranged weapons use their own standard Strength rules, expressed in DC rather than standard Killing dice.

## Explosives And Poisons

Standard Normal Damage explosives keep their listed dice. Convert Killing Damage explosives by DC. Their explosion, falloff, Charges, Range, and Activation rules remain unchanged.

A damaging poison normally inflicts Killing Damage with NND or AVLD. Define the defense when the poison is built, usually an appropriate immunity, Life Support, antidote, or sealed protection. A poison intended to incapacitate without killing inflicts Normal Damage or uses Drain. Delete Does BODY. Convert the listed dice of a standard Killing poison by DC.

## Armor

Armor supplies unified Defense. There is no resistant distinction and no separate protection against physical and energy attacks. Armor limited to one special effect is bought as Limited Defense.

| Fantasy Armor | Defense |
| --- | ---: |
| Cloth | 1 |
| Leather | 2 |
| Boiled Leather | 3 |
| Brigandine | 4 |
| Scale | 5 |
| Chain | 6 |
| Plate and Chain | 7 |
| Full Plate | 8 |

| Modern Or Science-Fiction Armor | Defense |
| --- | ---: |
| Soft Body Armor | 6 |
| Hard Body Armor | 9 |
| Advanced Body Armor | 11 |
| Advanced Polymers | 12 |
| Plasteel | 15 |

Light Reflect and Full Reflect add +3 and +6 Defense respectively, but only against energy special effects. Treat that protection as Limited Defense. Coverage Activation Rolls, Mass, Real Armor, Focus, and the standard armor weight table remain unchanged. Real Armor loses 1 Defense for every two weeks without required maintenance.

Shields add their standard DCV bonus against frontal attacks. Their mass, STR Minimum, cost, and Block interaction remain unchanged.

# Falling And Collisions

## Falling

On Earth, a falling character gains 5 inches of downward velocity per Segment, to a maximum of 30 inches per Segment.

- For a fall of 10 inches or less, the impact has 1 DC per inch fallen.
- For a fall of 11 inches or more, the impact has 1 DC per inch of current falling velocity.
- A normal landing surface makes the impact Killing Damage because a serious fall can kill. A soft surface, controlled short fall, or cinematic campaign may make it Normal Damage. Spikes, blades, lava, and similar surfaces may add DCs or Advantages.

A successful Breakfall Roll halves the impact DC, rounded in the character's favor. Success by half or more avoids all damage. The standard Breakfall penalty of -1 per 2 inches fallen remains.

A catcher subtracts 1 DC from the fall for every full 5 Strength. Roll any remaining damage against both characters. The catcher must also satisfy the standard positioning and Strength requirements.

Grabbing a projecting object removes DCs equal to the object's Defense plus its current Durability, to a maximum of the fall's DC. If the full amount is used, the object breaks. Each inch of vertical Leaping subtracts 1 DC. Other methods that reduce actual velocity reduce the fall's DC by the same amount.

## Dropped Objects

A dropped object uses the same distance or velocity calculation as a falling character. The maximum DC it can inflict equals its Defense plus its current Durability. If the calculated impact equals or exceeds that limit, use the limit and break the object. The GM may treat a soft, broad object as Normal Damage and a dense, sharp, or very heavy object as Killing Damage.

## Collisions

For a sideswipe or glancing collision, use the standard Move By calculation. For a full collision, use the standard Move Through calculation. Express the result in DCs:

> **Collision DC = full STR/5 + velocity/3**, with the same rounding used by the maneuver.

Use only the vehicle's Strength from its base and Size, not extra lifting Strength. A sideswipe or controlled low-speed collision normally inflicts Normal Damage. A head-on, crushing, sharp, or high-speed collision normally inflicts Killing Damage.

The struck target takes the full collision DC. The striking vehicle suffers structural damage from one-third of that DC for a sideswipe or one-half for a full collision, rounded in its favor. Resolve that reduced DC against the vehicle's Defense and Durability. Occupants roll the same reduced number of damage dice against Stamina; effective seatbelts, airbags, crash couches, or similar restraints halve those dice again.

# Breathing, Drowning, And Exposure

## Holding Breath And Drowning

A character can safely hold their breath for a number of Turns equal to their current Toughness. A Turn is six Segments, or about twelve seconds. The character cannot take a Recovery while not breathing. Each Phase spent on strenuous activity counts as two Segments against the safe duration.

After the safe duration expires, the character loses 1 Stamina at the end of each of their Phases. This loss bypasses Defense. It is Normal Damage while the character has positive Stamina. Once the character is at 0 Stamina or less, further loss is Killing Damage and uses the normal Death And Dying rules.

The same procedure covers drowning, choking, smoke displacement, vacuum, and other lack of breathable air. Self-Contained Breathing prevents it. Extended Breathing moves the safe duration one step down the standard Time Chart for each point purchased.

## Dehydration And Starvation

After 24 hours without water, a character takes 1d6 Normal Damage that bypasses Defense every six hours. Each Temperature Level above the comfort range adds 1d6. Stamina lost to dehydration cannot be Recovered until the character drinks enough water and rests. If the character is already at 0 Stamina or less, further dehydration damage is Killing Damage.

After two to three days without food, a character takes 1d6 Normal Damage that bypasses Defense each day and suffers -1 Strength, Dexterity, and Toughness. Repeat both effects each day. The penalties are temporary Adjustment effects and recover after adequate food and rest at a rate set by the GM. Stamina lost to starvation cannot be Recovered until the character eats. Further starvation damage at 0 Stamina or less is Killing Damage.

## Temperature

Use the standard Temperature Levels and rules for determining the ambient level. Comfortable conditions are Level 0. At the end of each 20 minutes spent outside the comfort range, make a Toughness Roll at a penalty equal to the absolute Temperature Level.

On a failure, lose Stamina equal to the absolute Temperature Level; this bypasses Defense. The loss is Killing Damage if the roll fails by 5 or more, or if the character is already at 0 Stamina or less. Frostbite, heatstroke, sunburn, and lasting injury may also be represented by Transform, Drain, or a Physical Limitation when dramatically appropriate.

Appropriate clothing, shelter, and equipment shift the effective Temperature Level toward 0 as described in the standard rules. Life Support for Safe Environment protects against the selected extremes.

## Pressure, Weather, And Visibility

Darkness, fog, precipitation, and wind retain their standard Perception, OCV, DCV, movement, and Knockback effects. All ordinary Perception Rolls are Mind-based in Phasmonic.

Low oxygen and vacuum use the holding-breath rules. Severe low or high pressure may additionally inflict Killing Damage that bypasses ordinary Defense unless the character has a sealed pressure suit, Force Field, or appropriate Life Support. Decompression sickness is normally a Toughness Drain or delayed Killing Damage. Magnetic fields and other unusual environments keep their standard special effects, translated to Phasmonic Characteristics.

# Fire, Electricity, Chemicals, Poison, And Radiation

## General Hazard Rule

Decide whether a hazard acts once, once per Segment, once per Phase, or over a longer interval. Unless a particular hazard says otherwise, a hazard that acts once per Phase does so at the beginning of each exposed character's regular Phase. State how the hazard ends and what defense applies. A hazard capable of killing uses Killing Damage; a merely exhausting or incapacitating hazard uses Normal Damage. Damage over time is rolled separately at each interval.

## Chemicals

Direct contact with a caustic chemical inflicts Killing Damage each Segment until removed or neutralized. It bypasses ordinary Defense; chemical-proof covering, a sealed Force Field, or another defense that prevents contact protects completely. The GM may add Penetrating.

| Chemical | Killing Damage Per Segment |
| --- | ---: |
| Diluted, weak | ½d6 |
| Concentrated, weak | 1d6 |
| Diluted, strong | 2d6 |
| Concentrated, strong | 4d6 |

Add 1-2d6 for a much larger quantity and at least 2d6 for immersion. Fumes normally inflict 2d6 Normal Damage with NND; appropriate Life Support is the defense. Chemical scarring or disfigurement is a Transform affecting appearance or Presence, not lost COM.

## Electricity

In this table, all unmarked entries inflict Normal Damage. Entries marked K inflict Killing Damage. The old STUN-only entries become Normal Damage. Well-grounded standard Killing dice have already been converted to Phasmonic dice.

| Source | Insulated | Poorly Grounded | Well Grounded |
| --- | ---: | ---: | ---: |
| Household current | 1d6 | 2d6 | 3d6 K |
| Heavy household current | 3d6 | 5d6 | 6d6 K |
| Light industrial current | 5d6 | 8d6 | 9d6 K |
| Heavy industrial current | 7d6 | 11d6 | 12d6 K |
| High-tension line | 9d6 | 14d6 | 15d6 K |
| Automobile spark plug | 2d6 | 5d6 | 6d6 K |
| Lightning bolt | 5d6 | 10d6 | 12d6 K or more |

Alternating current tends to throw a victim away. To deliberately retain a grip, make a Mind Roll at -1 for every 5 Stamina lost after Defense. Direct current tends to lock the victim's grip; pulling away requires the same roll. Continued contact inflicts damage every Segment. Insulating equipment may reduce grounding or count as the defined defense for an AVLD or NND electrical effect.

## Fire And Heat

The following table preserves the standard Active Points by converting old Killing dice to Phasmonic DCs. Heat damage is Killing Damage. Smoke damage is Normal Damage with NND; Self-Contained Breathing is the defense, and a useful improvised filter subtracts 1d6.

| Source | Heat Damage | Other Damage |
| --- | ---: | --- |
| Torch | 1-3d6 K | +2d6 Normal from impact |
| Lantern or flaming oil | 1-4d6 K | — |
| Wood or house fire | 1-6d6 K | 0-2d6 smoke |
| Oil or chemical fire | 1-9d6 K | 0-3d6 smoke |
| Electric burner or heater | 2-3d6 K | — |
| Superheated steam | 6-9d6 K | 10d6 Normal in the blast |
| Boiling oil or tar | 6-12d6 K | May be Sticky |
| Molten metal | 12d6 K | 14d6 Normal from the mass |
| Blast furnace | 18d6 K | 12d6 Normal inside the furnace |
| Rocket exhaust | 18-24d6 K | 18d6 Normal from thrust |
| Acetylene torch | 6d6 K, Armor Piercing | — |
| Oxy-hydrogen torch | 8d6 K, Armor Piercing | — |
| Laser torch | 10d6 K, Armor Piercing | — |
| Plasma torch | 12d6 K, Armor Piercing | — |

A character takes the heat and smoke of each occupied hex at the interval the GM sets, normally each Segment for direct exposure. Ordinary armor applies to heat unless the fire is built as AVLD, NND, or Penetrating. Appropriate Life Support protects against ambient heat and smoke, but not against a Power merely defined with a fire or radiation special effect.

## Poison

Ingested, inhaled, injected, and contact poisons define their own delivery condition and defense. Damaging poison is usually Killing Damage with NND or AVLD; nonlethal poison is Normal Damage or Drain. Roll once per listed interval until the duration ends or treatment succeeds. Appropriate immunity, Life Support, antidote, or medical treatment may be the defense. Convert old RKA poison dice with the Killing Damage conversion table and delete Does BODY.

## Radiation

Radiation exposure is usually best handled as a delayed plot effect. When immediate rules are needed, radiation burns inflict Killing Damage with NND; appropriate Life Support or shielding is the defense. A standard ½d6 NND Killing radiation burn becomes 2d6 Killing Damage. Radiation sickness may Drain Toughness, Strength, or maximum Stamina with a long recovery interval. Scarring is Transform. Do not Drain CON, BODY, STUN, or COM.

# Objects And Walls

## Durability

**Durability** is the structural capacity of an unliving object. It has a current and a normal maximum value. It is not Stamina, is not a Characteristic, and never makes a Characteristic or Recovery Roll.

When using a standard object, wall, equipment, vehicle, or base table, relabel BODY as maximum Durability without changing the number. This is a capacity score, not BODY damage left over from the old rules.

To damage a structure:

1. Determine the attack's fixed DC. Do not roll damage or count BODY.
2. Subtract the object's Defense from the DC, to a minimum of 0.
3. Subtract the remainder from current Durability.

Normal and Killing Damage affect structures identically unless the special effect is clearly unsuitable or especially effective. A small bullet may fail against a massive earthen bank; a cutting torch may be more effective against a metal lock than against stone.

At 0 Durability, the object is broken, breached, or nonfunctional. At negative maximum Durability, it is destroyed beyond ordinary repair. Damage between those points represents worsening destruction but does not create a second structural track.

## Object And Wall Tables

Use the standard Object Table with its **BODY** column relabeled **Durability**. Use the Object BODY Table's **Unliving** or **Complex** column as Durability; living creatures instead use Stamina. Use the Materials Defense Table unchanged, except that its defense is unified Defense.

The standard Wall BODY Table becomes a **Wall Durability Table**. Its values are Durability per human-sized section. Each point of structural damage beyond the section's current Durability increases the hole one step on the standard hole-size progression. A wall's Defense comes from its material and thickness as usual.

## Damaged Devices

When a complex device has lost Durability but remains above 0, roll for malfunction when it is used:

| Fraction Of Maximum Durability Lost | Functions On |
| --- | ---: |
| Less than one-quarter | 14- |
| One-quarter through one-half | 11- |
| More than one-half | 8- |

The GM may substitute a specific damaged subsystem for the roll. A successful appropriate Skill Roll after one hour of work restores 1 Durability if proper tools and parts are available. Each additional point normally requires another hour and another roll. Without a suitable workshop, repairs cannot restore more than half the object's maximum Durability. An object at negative maximum Durability must be rebuilt rather than repaired.

## Objects As Weapons

An improvised weapon can contribute no more DCs than its Defense plus current Durability. If it contributes DCs equal to that limit, or the wielder attempts to exceed the limit, it inflicts damage at the limit and then breaks. An object's own falling or collision damage uses the same cap.

# Vehicles And Bases

## Vehicle Characteristics

A vehicle has Size, Strength, Dexterity, Durability, Defense, and one or more Movement Powers. It has no SPD, REC, END, STUN, or BODY.

| Characteristic | Starting Value | Cost |
| --- | ---: | ---: |
| Size | 1 hex or less | Standard Vehicle Size Table |
| STR | 10 | 1 point per +1 |
| DEX | 10 | 3 points per +1 |
| Durability | 10 | 1 point per +1 |
| Defense | 2 | 2 points per +1 |

Use the standard Vehicle Size Table with BODY relabeled Durability. Its Strength, mass, DCV, Knockback, dimensions, and Size costs remain unchanged.

A controlled vehicle may move once per Segment when its driver uses the required Phase or Half Phase. Use the lower of the driver's Dexterity and the vehicle's Dexterity for vehicle maneuvers. An autonomous vehicle uses its controller's or computer's Dexterity. An uncontrolled vehicle continues at its current velocity and heading when physically appropriate.

Vehicle Powers do not cost END. Fuel, ammunition, Charges, maintenance, and power-plant failures remain valid story and equipment limits.

## Vehicle Damage

Apply structural attacks to vehicle Durability. Each time an attack removes at least 1 Durability, roll 1d6 on the damage table. Reroll or choose another result if the vehicle lacks the affected system.

| 1d6 | Additional Effect |
| ---: | --- |
| 1 | Lose one step of Noncombat Movement multiplier |
| 2 | Lose 5 inches of one Combat Movement mode |
| 3 | Disable the vehicle's largest Power or weapon |
| 4 | Lose 10 STR |
| 5 | Lose 5 DEX |
| 6 | Damaged controls: -2 to Combat Driving or Piloting and vehicle OCV/DCV |

Lost Characteristics and systems remain impaired until repaired. At 0 Durability the vehicle is disabled and cannot operate safely. At negative maximum Durability it is destroyed. Explosion is a possible special effect, not an automatic additional rule.

## Bases

A base has Size, Durability, and Defense. It has no SPD, REC, END, STUN, or BODY.

| Characteristic | Starting Value | Cost |
| --- | ---: | ---: |
| Size | 8 hexes | Standard Base Size Table |
| Durability | 2 per structural section | 1 point per +1 |
| Defense | 2 | 2 points per +1 |

Durability applies separately to each wall, roof, ceiling, floor, door, or other structural section; it is not one pool depleted by damage anywhere in the base. Defense protects each covered section. Partial Coverage applies normally to improved Defense or Durability in a smaller area.

Base Powers and equipment do not cost END. Labs grant their standard Skill bonuses, but INT-based Skills are Mind-based. Cells use Defense and Durability. Sensors, computers, personnel, grounds, locations, and the standard outfitting rules otherwise remain unchanged.

# Automatons

An automaton may be built in either of two ways.

## Character Automaton

A character automaton has the seven Phasmonic Characteristics and uses Defense and Stamina normally. This is appropriate for robots, undead, artificial people, and other beings that can be worn down, knocked unconscious, or repaired like living characters. Buy appropriate Life Support and limitations for the form.

Cannot Be Stunned remains a 15-point Automaton Power. Does Not Bleed has no effect because Phasmonic has no general bleeding rule and costs 0. No Hit Locations is used only if the campaign retains optional Hit Locations.

An unintelligent automaton normally has Mind 0, cannot make Mind-based rolls, and follows its programs. Whether Mental Powers can affect it depends on whether the effect can target machine, undead, or other appropriate minds. Sentient automatons buy Mind normally and do not receive blanket immunity merely for being artificial.

## Structural Automaton

A Structural Automaton has Defense and Durability instead of Stamina and uses the object damage rules. This replaces Takes No STUN. It otherwise retains the seven-characteristic chassis, but its starting maximum Durability equals the maximum Stamina it would derive from Toughness. Additional Durability costs 1 Character Point per +1, like additional Stamina; it never receives both tracks.

- **45 points:** each time the automaton loses at least 1 Durability, it also loses one system chosen by the GM: its largest Power, a sense, a movement mode, 10 Strength, or 5 Dexterity.
- **60 points:** the automaton loses no systems from structural damage until it reaches 0 Durability.

At 0 Durability it is disabled. At negative maximum Durability it is destroyed. It cannot take Recoveries; it regains Durability only through repair. It cannot be Stunned, rendered unconscious, drowned, poisoned, or affected by hazards that require living physiology, but it remains vulnerable to suitable electrical, chemical, radiation, heat, and pressure effects.

# Animals And Standard NPCs

## Converting Existing Stat Blocks

For a quick conversion of a standard stock character or animal, use the following values. Round fractions in the subject's favor.

| Phasmonic Value | Standard Source |
| --- | --- |
| STR | STR |
| DEX | DEX |
| TGH | Average of CON and BODY |
| MND | Average of INT and EGO |
| PRE | PRE |
| Defense | Average of PD and ED |
| Stamina | STUN |

Remove COM, SPD, REC, and END. Recalculate OCV, DCV, MCV, rolls, and Character Point costs from the Phasmonic values. Convert Powers, Skills, Talents, and Disadvantages using Chapters One through Three. This quick method preserves an old supporting cast member's approximate role; important characters should be rebuilt.

## Standard Normal NPCs

| NPC | STR | DEX | TGH | MND | PRE | DEF | STA | Notes |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| Noteworthy Normal | 10 | 10 | 10 | 10 | 10 | 2 | 20 | Three ordinary 11- Knowledge or Professional Skills and one Familiarity |
| Skilled Normal | 13 | 11 | 12 | 10 | 10 | 4 | 24 | Profession and hobby Skills plus 8 points of Familiarities, Skills, Weapon Familiarities, or Skill Levels |
| Competent Normal | 13 | 14 | 12 | 12 | 13 | 5 | 25 | One 5-point Skill Level, profession and hobby Skills, two Characteristic-based Skills at +1, and 12 further points of Skills or Talents |

All have one Phase each Segment. Their Perception and knowledge rolls are Mind-based, physical-resistance rolls are Toughness-based, and any Mental Power rolls are Mind-based.

## Example Animals

| Animal | STR | DEX | TGH | MND | PRE | DEF | STA | Movement |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| American black bear | 23 | 15 | 15 | 7 | 20 | 7 | 33 | Running 6, Leaping 1 |
| Lion | 23 | 18 | 17 | 7 | 20 | 8 | 36 | Running 7, Leaping 5 |
| Light warhorse | 25 | 18 | 18 | 7 | 16 | 6 | 39 | Running 12, Leaping 5 |

The bear's bite is a 3d6 base Killing Hand-to-Hand Attack, 6d6 with Strength. Its claws are a 4d6 base Killing Hand-to-Hand Attack, 8d6 with Strength, with Reduced Penetration.

The lion's bite is a 5d6 base Killing Hand-to-Hand Attack, 9d6 with Strength. Its claws are a 4d6 base Killing Hand-to-Hand Attack, 8d6 with Strength, with Reduced Penetration.

The horse's bite is a 1d6 base Killing Hand-to-Hand Attack, 2d6 with Strength. Its kick is a +3d6 Normal Hand-to-Hand Attack, 6d6 with Strength. Retain the animals' standard senses, movement, Skills, Talents, Physical Limitations, and behavioral Disadvantages after applying the normal Phasmonic terminology changes. Recalculate their point totals if costs matter.
