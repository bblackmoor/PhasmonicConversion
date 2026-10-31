# Seven-character Phasmonic test set

These are conversions of the uploaded characters, not replacements with similarly named book samples. The package contains Grimknight, Manticore, Nemesis, Pulse, SAT-YR9, Widow, and the previously converted Xerxes. All use `Phasmonic-Superheroic.hdt` and the shared `Phasmonic-Base.hdt`.

## Installation and testing

Extract the ZIP completely to one folder. Keep the seven HDC files and three HDT files together. Open each `*-Phasmonic.hdc`. If HeroDesigner cannot resolve the saved template name, select the supplied custom `Phasmonic-Superheroic.hdt` manually. Keep `Phasmonic-Base.hdt` beside it. The Heroic wrapper is included for later campaign testing; these characters use Superheroic.

This is an application test package. XML parsing, identity and biography preservation, object IDs, parent links, template-backed item costs, and Framework capacity checks pass. HeroDesigner loading, inherited definitions, hard-coded calculations, displayed totals, and save/reopen have not been executed here. The general rules catalog and bundled HERO export sheets are not fully converted. Do not use a standard HERO export as an authoritative Phasmonic sheet or use its Speed Chart; Phasmonic has six fixed Phases.

For each character, check the template loads, compare the following totals and values, then save a new copy, close it, and reopen it. Report missing-definition warnings, discrepancies, and the HeroDesigner build. Do not overwrite the supplied test copy during the first test.

| Character | Spent | Earned budget | Unspent |
| --- | ---: | ---: | ---: |
| Grimknight | 354 | 400 | 46 |
| Manticore | 295 | 350 | 55 |
| Nemesis | 303 | 350 | 47 |
| Pulse | 277 | 350 | 73 |
| SAT-YR9 | 232 | 245 | 13 |
| Widow | 327 | 250 | -77 |
| Xerxes | 311 | 350 | 39 |

Budget means original base points plus actual earned Disadvantages, capped by the original allowance, plus original experience. Grimknight retains 50 experience points. SAT-YR9 has 95 Disadvantage Points against a 100-point allowance, so has 245 earned points, not 250. Widow's original Disadvantages section is empty: the character spends 327 against 250 earned points. The configured 100-point allowance could accommodate the deficit, but no Disadvantages have been invented to fill it. Abilities and original configuration are retained even where the result is over budget. See `Batch-Costs.md` for every item and `Batch-Costs.json` for the same audit data.

| Character | STR | DEX | TGH | MND | PRE | Natural DEF | STA | OCV/DCV | MCV | Base Mental Defense |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Grimknight | 60 | 18 | 23 | 18 | 23 | 5 | 46 | 6 | 6 | 4 |
| Manticore | 18 | 23 | 18 | 23 | 23 | 4 | 36 | 8 | 8 | 5 |
| Nemesis | 13 | 18 | 18 | 23 | 18 | 4 | 36 | 6 | 8 | 5 |
| Pulse | 13 | 18 | 23 | 18 | 18 | 8 | 47 | 6 | 6 | 4 |
| SAT-YR9 | 20 | 18 | 18 | 18 | 15 | 5 | 37 | 6 | 6 | 4 |
| Widow | 40 | 23 | 23 | 18 | 18 | 5 | 46 | 8 | 6 | 4 |
| Xerxes | 18 | 18 | 23 | 23 | 23 | 5 | 46 | 6 | 8 | 5 |

Natural DEF includes purchased primary Defense, before equipment and Combat Luck. Combat Skill Levels and Overall Levels are not included in OCV/DCV/MCV. Nemesis and Pulse each purchase another +5 Mental Defense. In particular, verify that HeroDesigner supplies free Mind/5 Mental Defense even for a character without a separate Mental Defense purchase; that engine behavior remains an open test.

## Shared conversion decisions

- Mind is the higher of the source INT and EGO scores. This is a conversion choice to retain the stronger existing mental capability, not a new character-creation rule. Mind-based Skills use EGO as HeroDesigner's compatibility identifier. Where intelligence was higher than willpower, the merged Mind also increases mental resistance; the new point cost is charged.
- STR, DEX, CON/Toughness, PRE, purchased STUN/Stamina, and movement purchases are retained. BODY, INT, COM, PD, ED, SPD, REC, and END are removed. Natural Defense becomes Toughness/5 plus the higher original PD/ED *purchase*, not their sum. Stamina becomes Toughness times two plus the original STUN purchase. Obsolete figured values are not preserved as free purchases.
- Equal PD/ED Armor becomes the same number of unified Defense, at 2 points per +1. Existing Focus and other relevant Limitations remain. Pulse's electricity-only protection remains electricity-only. Force Field becomes Defense with Nonpersistent (-1/4).
- END cost and Reduced END/Costs END modifiers disappear. Charges double to the equivalent current table count. No supply has been added where the original ability was ordinarily resource-free in Phasmonic.
- All original biography fields, identity metadata, Disadvantages, base-point settings and experience are retained. A conversion note is appended to NOTES5, preserving existing text. Clothing Transform remains cosmetic and has a defined reversal.
- The two Combat Luck purchases use the supported custom Defense characteristic in the Powers list, preserving the original talent's object ID, level count and 6-point-per-purchase cost. Hardened and the full conditional restrictions are recorded. This avoids the standard talent's hard-coded bonuses to removed PD/ED. HeroDesigner may include this conditional Defense in its headline total; subtract it whenever Combat Luck does not apply. These are catalog representations of the listed Talent, not permission to buy discounted variants of it.

## Grimknight

Natural Defense 5 plus Armor 13 gives 18 Defense. The separate Physical and Energy 50% Damage Reduction purchases become one unified 50% purchase, applied once after applicable Defense. It retains OIF and the exception for ferrous material; it is not two sequential reductions. Under Phasmonic's unified rule it also reduces eligible mental/NND/AVLD Stamina damage after their applicable defenses, a scope change from the split source purchases.

The main Multipower keeps its 75-point reserve, five Teleportation modes, and Desolidification. Removing Reduced END lowers the basic 25-hex teleport's Active Points; the modes with carried mass, position shift, safe blind travel, barrier penetration, and MegaScale retain their non-END features. Distances use hexes. The source `1 inch = 10,000 km` MegaScale label is interpreted as `1 hex = 10,000 km`.

The 12-point mundane-equipment Multipower retains Camera, First Aid Kit, Flashlight, Mini-SCUBA, Radio, and Smoke Grenade. The Camera's source odd Telescopic increment becomes one complete +2 increment for 1 point. First Aid Kit is activated 1d6 Stamina Healing with 32 Charges. Mini-SCUBA has 8 five-minute Continuing Charges; smoke has 12 one-minute Continuing Charges. Both require their normal common ending conditions; Mini-SCUBA ends if its breathing apparatus is removed, smoke ends if dispersed by strong wind. Their final Charges modifiers are 0.

## Manticore

The Jet Wing END Reserve and its reserve Recovery are removed: Phasmonic's ordinary Powers have no END expenditure. No new fuel restriction is invented. The Jet Wing remains an OAF and its applicable powers still depend on that Focus. Existing rocket Charges remain: 8 five-minute fire-suppression foam Charges and 32 restraining-foam Charges. Fire-suppression foam ends if washed away or dispersed; its Continuing modifier is 0.

Armor becomes +20 unified Defense. The armor/wing Elemental Control base falls from 29 to 20, because both Defense and Flight now have 40 Active Points. Life Support retains its shared-use option and protections. All three slots meet the 40-point minimum. The jet-wing attack Multipower retains its 60-point reserve and all five slots. Defense with armor is 24.

## Nemesis

Brain Aneurysm becomes 3d6 Killing Energy Blast, NND (no brain or vascular system), Fully Invisible. Does BODY is removed; the chosen Killing Damage type supplies the lethal effect. The retained concept needs the GM's ordinary approval for Killing NND. Active Points are 45.

Telekinetic Knife's source 1d6+1 HKA has four source Damage Classes. It becomes 4d6 Killing Hand-to-Hand Attack (20 base points), Fully Invisible (40 Active Points). STR 13 adds two whole dice, subject to the normal modified-attack damage rules; do not use the HERO Killing dice formatter. Both attacks fit the retained 60-point Multipower.

Six Combat Luck purchases grant +18 Hardened conditional Defense for 36 points, giving natural Defense 4 + Combat Luck 18 = 22 when applicable. Without it, Defense is 4. Base Mental Defense 5 plus purchased 5 gives 10.

## Pulse

Electrostatic Sphere supplies +15 Nonpersistent Defense, giving 23 with natural Defense. Electricity-only protection supplies another +20, giving 43 against electricity while the Sphere is active. These protections retain their different conditions.

All Electrokinesis slots, including the compound Lightning Bolt (10d6 Energy Blast plus 2-die Sight Flash), fit the retained 60-point reserve. Sight Flash lasts 2 Segments before Flash Defense; do not roll BODY. The electricity-only TK restriction, No Range constructions, NND defense, and underwater restriction remain. Survival is converted from the source's urban category to the single 3-point Mind-based Skill. Reputation remains a beneficial 1-level Reputation, with the 1-point minimum applied.

## SAT-YR9

Android Body's Elemental Control base falls from 5 to 4: Ultrasonic Perception with a 360-degree arc has 8 Active Points. All five slots now qualify. Healing remains activated 2d6 Stamina Healing, Self Only. The source did not buy Regeneration, so no automatic healing is added.

Killing Strike uses a base of 2d6 plus two Extra Damage Classes, giving a base 4d6. STR 20 adds four dice for 8d6 Killing, within the doubled-base maximum. The saved maneuver uses normal d6 formatting with an explicit Killing label. One Combat Luck purchase adds +3 Hardened conditional Defense: natural 5 + Armor 5 + Combat Luck 3 = 13 when applicable, or 10 without Combat Luck.

Running 9, horizontal Leaping 5 and Swimming 0 are retained. The explicit source Cannot Swim Disadvantage establishes the existing character-specific exception to the usual 1-hex minimum; this does not change the general movement rule.

## Widow

Armor becomes +20 unified Defense, for 25 total. The 60-point Multipower retains cosmetic clothing change, 6-die Entangle (fixed 6 Durability and 6 Defense), Gliding 30, Swinging 30, and TK Strength 40. The clothing change affects appearance only and reverses by another use. Focus restrictions and the focused Computer Programming Skill remain. The missing Disadvantages are reported above; no abilities were removed to force the character into a lower budget.

## Xerxes

The original conversion is included unchanged at 311 points, and its existing independent audit still passes with this updated template. See `Xerxes-Conversion.md` for its individual decisions and item costs.

## Template scope and remaining application checks

Used Power definitions have no END cost and no fractional-die/pip purchase options. Healing and Entangle descriptions, Survival's unified purchase, the used sense adders, and Killing Strike are updated. The Charges options used by these characters follow the current table. Other catalog entries, Boostable/Recoverable Charges, unusual Clips constructions and engine-specific negative price steps still need review; these files do not establish that the entire HeroDesigner catalog is converted.

Test custom Defense accumulation, conditional Combat Luck, free Mental Defense, whole-die Killing formatting, Sense Group adders, Continuing Charges, Compound Power costs, Framework inherited modifiers, and round-trip saves. Some HERO-specific validation warnings may persist for Persistent/resource-free powers in Elemental Control; the current Phasmonic Framework rules permit them. The cost report, rather than an unmodified HERO text description, supplies the expected Phasmonic result.
