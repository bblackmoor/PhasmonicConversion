---
created: 2026-06-07T20:40:06-04:00
modified: 2026-08-29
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

For example, DEX 10 gives OCV and DCV 3, while DEX 11 gives OCV and DCV 4. TGH 12 gives DEF 2, while TGH 13 gives DEF 3. STA normally requires no rounding because it equals twice TGH.

## Characteristic Rolls

A Characteristic Roll succeeds when the character rolls the target number or less on 3d6. Calculate the target number as:

> **Characteristic Roll = 9 + (Characteristic/5)**

Apply the standard rounding rule. Toughness Rolls use TGH, Mind Rolls use MND, and Presence Rolls use PRE. STR Rolls and DEX Rolls continue to use the same formula with STR and DEX.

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

A character's base Defense equals TGH/5. Add any Defense purchased directly to this value.

A character's base maximum Stamina equals TGH x2. Add any Stamina purchased directly to this value. A character normally begins with current STA equal to maximum STA.

## Mental Defense

A character's base Mental Defense equals MND/5. Apply the standard rounding rule. Additional Mental Defense costs 1 Character Point per +1.

Permanent changes to MND recalculate base Mental Defense. Temporary changes to MND do not change Mental Defense.

## Normal Characteristic Maxima

When a campaign uses Normal Characteristic Maxima, the limits are STR 20, DEX 20, TGH 20, MND 20, PRE 20, DEF 8, and STA 50. A character may exceed a Normal Characteristic Maximum, but each point above the maximum costs twice its normal price.

Normal Characteristic Maxima generally do not apply in Superheroic campaigns unless the GM decides otherwise.

## Permanent And Temporary Changes

Permanent changes to TGH recalculate the character's base Defense and base maximum Stamina. Defense and Stamina purchased directly are then added to those base values. When a permanent TGH change alters maximum STA, current STA changes by the same amount but cannot exceed the new maximum.

Temporary changes to TGH from Aid, Drain, Suppress, Absorption, Transfer, or another Adjustment Power affect TGH Rolls and the threshold for becoming Stunned. They do not change Defense or maximum Stamina.

### Adjusting Stamina Directly

STA costs 1 Character Point per point for Adjustment Powers.

- **Aid STA** increases current and maximum STA by the amount of the Aid. When the Aid fades, maximum STA returns toward normal; current STA is reduced only if it exceeds the new maximum.
- **Drain STA** and **Suppress STA** reduce current and maximum STA by the amount of the effect. Adjusted maximum STA cannot fall below 0. When the points return, add them back to both current and maximum STA, without raising current STA above its restored maximum.
- These rules also apply to the corresponding portions of Transfer and other temporary Adjustment Powers.

A character reduced to 0 STA or less by an Adjustment Power becomes unconscious but is stable. Adjustment Powers do not cause dying or death. The death threshold always uses the character's normal, unadjusted maximum STA.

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

The standard system Skills remain available at their standard costs and use their standard descriptions except where this section revises them.

## Characteristic-Based Skills And Perception

Use the seven Phasmonic Characteristics for all Skill and Perception Rolls:

| Standard reference | Phasmonic rule |
| --- | --- |
| INT-based Skill or INT Roll | MND-based Skill or Mind Roll |
| EGO-based Skill or EGO Roll | MND-based Skill or Mind Roll |
| CON Roll | Toughness Roll |
| PER Roll | 9 + MND/5 |
| COM as a complementary Characteristic | PRE |

All standard Intellect Skills are MND-based. A Background Skill upgraded from its base roll to a Characteristic Roll is ordinarily MND-based unless another surviving Characteristic is clearly more appropriate. The standard cost structures remain unchanged: a Characteristic-based Skill costs 3 Character Points for its base roll, and +1 to the roll costs 2 Character Points unless the Skill states otherwise.

An MND-based Skill Roll, Mind Roll, and PER Roll all begin at 9 + MND/5, but they are separate rolls and receive only their own applicable modifiers. A bonus to PER does not improve MND-based Skills or Mental Power rolls.

## Mental Powers And EGO-Based Rolls

Mental Attack Rolls use MCV against MCV as described under Combat Values. A Mental Power or related rule that calls for an INT Roll or EGO Roll uses a Mind Roll. A Power Skill used with a Mental Power is normally MND-based.

Roll a Mental Power's effect dice normally. Damage Class replaces BODY only when the standard rule uses BODY rolled as a fixed measure of force or magnitude; it does not replace an ordinary effect total or an opposed Mind Roll.

## Toughness Rolls

Every standard CON Roll becomes a Toughness Roll. This includes rolls to resist illness, poison, fatigue, metabolic stress, or physical shock. The target number is 9 + TGH/5. If a rule separately refers to BODY, convert that reference according to its function: Durability for objects, Damage Class for attack magnitude, or Stamina for injury.

## Combat Skill Levels And Damage

Combat Skill Levels retain their standard costs and uses with OCV and DCV. Two applicable Combat Skill Levels may instead add +1 DC, which adds +1d6 to either Normal or Killing Damage under the Phasmonic Damage Class rules. A single Combat Skill Level cannot add a half DC. There is no separate choice between adding BODY damage and adding STUN damage.

## Paramedics

Paramedics is MND-based. Its standard BODY-based stabilization, healing, and accidental-injury clauses are replaced by [[../02 - Chapter Two - Combat And Adventuring/02 - Chapter Two - Combat And Adventuring#Assistance And Medical Care|Assistance And Medical Care]] in Chapter Two. A successful Paramedics Roll provides the bonus described there; it does not directly restore Stamina. Treat a standard reference to repairing BODY on an object, vehicle, or device as repairing the same amount of Durability.

# Talents

The standard system Talents remain available at their standard costs except where revised or removed below.

## Talent Conversions

| Talent | Status | Phasmonic rule |
| --- | --- | --- |
| Ambidexterity | Retained | Reduces the off-hand OCV or Skill Roll penalty. It never grants an extra attack or Phase. |
| Combat Sense | Revised | Its base roll is 9 + MND/5. Its cost remains 15 Character Points, with +1 to the roll per +1 Character Point. |
| Danger Sense | Revised | Uses the character's MND-based PER Roll. Its costs and other options are unchanged. |
| Eidetic Memory | Revised | Its functional build is +5 to Mind Rolls only to recall memorized or perceived information. Its cost remains 5 Character Points. |
| Lightning Reflexes | Removed | Phasmonic uses side-based action order rather than effective DEX to determine ordinary order within a Phase. |
| Lightsleep | Revised | Uses the character's MND-based Hearing PER Roll; concealing that the character has awakened requires a Mind Roll. |
| Resistance | Revised | Each point adds +1 to Mind Rolls to resist interrogation or questioning. It does not use the removed optional BODY-wound rules. |
| Universal Translator | Revised | Uses a Mind Roll. Its cost remains 20 Character Points, with +1 to the roll per +1 Character Point. |

Talents not listed in this table are Retained, subject to the general characteristic and damage conversions in this chapter.

## Combat Luck

**Status:** Revised  
**Cost:** 6 Character Points per +3 Defense

Combat Luck adds +3 unified Defense. This Defense is Hardened and combines with other applicable Defense.

Combat Luck does not apply while the character is asleep, unconscious, Stunned, deliberately accepts an attack, or knowingly performs an Action that injures them. If the character is Surprised, the GM may require a PER Roll to notice the attack in time. Combat Luck may be purchased more than once with the GM's permission.

## Simulate Death

**Status:** Revised  
**Cost:** 3 Character Points; +1 to the activation roll per +1 Character Point

Preparing to enter the trance takes 5 minutes. The character chooses its duration or waking condition, then makes a Mind Roll. Reduce the roll by -1 for each step up the Time Chart when entering the trance more quickly.

While simulating death, the character's Nonpersistent Powers turn off. The character cannot act, make PER Rolls, or perceive their surroundings, and gains no Life Support unless purchased separately. Only the chosen duration or waking condition ends the trance. Detecting it requires a Paramedics Roll at -5 or a normal Forensic Medicine Roll given sufficient time.

On an ordinary failed Mind Roll, the character does not enter the trance. If the roll fails badly or is an 18, the character enters an uncontrolled trance and must make a Toughness Roll. On a success, the trance lasts 1d6 hours longer than intended. On a failure, reduce current STA to 0 if it is higher and resolve [[../02 - Chapter Two - Combat And Adventuring/02 - Chapter Two - Combat And Adventuring#Death And Dying|Death And Dying]] as though Killing Damage had reduced the character to 0 STA. Immediate medical care may stabilize the character normally.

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

Normal and Killing Damage use the same dice and Defense. Their difference is what happens at 0 STA: Normal Damage causes unconsciousness but not dying, while Killing Damage can cause dying or death. Damage Class measures an attack or effect; it is not a second damage track.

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
| Running | 10″ | 8″ | 6″ | 6″ |
| Swimming | 5″ | 4″ | 3″ | 3″ |
| Leaping | 5″ | 3″ | 2″ | 2″ |

The standard 20-point Normal Characteristic Maxima Disadvantage otherwise remains unchanged.

## Dependence

**Status:** Revised

At each deprivation interval, a Dependence that inflicts damage rolls its listed dice as Normal Damage directly against Stamina; Defense does not apply. Once the character is at 0 STA or less, later deprivation intervals inflict Killing Damage instead, so continued deprivation can cause dying or death. The character cannot Recover Stamina lost to the Dependence until obtaining the required substance. When the substance is obtained, that Stamina ordinarily returns immediately, though the GM may require normal Recovery or medical care when appropriate to the special effect.

The Loss Of Power and Incompetence options retain their standard values. Weakness applies -3 per interval to STR, DEX, TGH, MND, PRE, DEF, and both current and maximum STA as temporary adjustments; it uses the normal rules for temporary Characteristic changes. Addiction uses Mind Rolls to resist cravings and to buy off the Disadvantage. The standard frequency, effect, and time values remain unchanged.

## Enraged And Berserk

**Status:** Revised

Use the standard circumstance, activation, recovery, and Berserk values. Test the listed chance in each Phase in which the triggering circumstance applies. An Enraged character cannot use defensive maneuvers or assign Combat Skill Levels to DCV and ordinarily uses their familiar attack at full strength. A Berserk character cannot distinguish friend from foe and must assign all applicable Combat Skill Levels to OCV or damage.

The character may attempt the listed recovery roll after the provoking target is defeated or unavailable, when another character tries to calm them, or when another circumstance could reasonably end the frenzy. The removed END rules do not provide a recovery attempt. If the character has made no recovery attempt during the Turn, they receive one free attempt at the end of the Turn instead of in Post-Segment 12.

## Psychological Limitation

**Status:** Revised

Every standard EGO Roll to resist or temporarily overcome a Psychological Limitation becomes a Mind Roll. Its frequency, intensity, and Character Point values are unchanged.

## Susceptibility

**Status:** Revised

On exposure and at each listed interval, roll the Susceptibility dice as Normal Damage directly against Stamina; Defense does not apply. The character cannot Recover Stamina lost to the Susceptibility while exposure continues. Once the character is at 0 STA or less, later occurrences inflict Killing Damage instead and can cause dying or death.

A Susceptibility bought twice may inflict Killing Damage from the first exposure. This replaces the option to inflict both BODY and STUN. For a non-damaging effect, each listed 1d6 may still be replaced with 10 Active Points of an appropriate attack with the GM's permission. The standard condition, frequency, and dice values remain unchanged.

## Vulnerability

**Status:** Revised

Vulnerability multiplies the attack's rolled Stamina damage by 1½ or 2 before applying Defense. There are no separate BODY and STUN Vulnerabilities, and a character cannot buy both against the same attack form. When converting a character that has both, retain one multiplier and recalculate the Disadvantage points. The attack remains Normal or Killing Damage as originally defined.

Vulnerability does not alter the attack's DC, Knockback, or Active Points. Against a non-damaging attack, multiply the rolled effect total instead. The standard commonness and multiplier values remain unchanged.
