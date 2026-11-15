# Standard Superhero examples

All current examples spend exactly **250 Character Points**: **175 Base Points + 75 actual Disadvantage Points**. Experience earned, spent and unspent: **0**. Unspent Character Points: **0**. No Disadvantage category exceeds 50 points.

All twenty examples now appear in both the rulebook and Hero Designer. [Counterparts.md](Counterparts.md) links each pair. The two Xerxes builds remain distinct: gadget-based Xerxes Chuan and Xerxes (Psionic).

## Hero Designer characteristics

Values below include free characteristic bases and purchased characteristics, before Powers or equipment. DEF is unified Defense, stored internally as PD.

| Character | STR | DEX | TGH | MND | PRE | DEF | STA | Spent | Disadvantages | Experience | Unspent |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Alley Gator | 50 | 18 | 25 | 18 | 20 | 20 | 60 | 250 | 75 | 0 | 0 |
| Avalon | 13 | 20 | 15 | 15 | 18 | 8 | 43 | 250 | 75 | 0 | 0 |
| Banshe | 13 | 20 | 18 | 13 | 15 | 6 | 43 | 250 | 75 | 0 | 0 |
| Blueshift | 18 | 26 | 18 | 18 | 15 | 8 | 40 | 250 | 75 | 0 | 0 |
| Doctor Neutron | 15 | 18 | 15 | 20 | 18 | 7 | 40 | 250 | 75 | 0 | 0 |
| Doctor Redgrave | 15 | 18 | 18 | 23 | 15 | 6 | 36 | 250 | 75 | 0 | 0 |
| Fiera | 13 | 18 | 18 | 13 | 15 | 6 | 45 | 250 | 75 | 0 | 0 |
| Frank Jameson | 18 | 18 | 18 | 18 | 18 | 8 | 39 | 250 | 75 | 0 | 0 |
| Heretic | 18 | 20 | 18 | 15 | 15 | 6 | 44 | 250 | 75 | 0 | 0 |
| The Master | 13 | 18 | 18 | 25 | 15 | 6 | 35 | 250 | 75 | 0 | 0 |
| Nightfall | 10 | 15 | 15 | 18 | 15 | 5 | 35 | 250 | 75 | 0 | 0 |
| Talon | 13 | 23 | 18 | 18 | 15 | 10 | 40 | 250 | 75 | 0 | 0 |
| Xerxes Chuan | 15 | 18 | 15 | 25 | 18 | 6 | 35 | 250 | 75 | 0 | 0 |
| Grimknight | 50 | 18 | 15 | 13 | 15 | 7 | 35 | 250 | 75 | 0 | 0 |
| Manticore | 13 | 18 | 15 | 18 | 17 | 3 | 30 | 250 | 75 | 0 | 0 |
| Nemesis | 12 | 18 | 15 | 18 | 13 | 3 | 30 | 250 | 75 | 0 | 0 |
| Pulse | 13 | 18 | 18 | 15 | 15 | 7 | 37 | 250 | 75 | 0 | 0 |
| SAT-YR9 | 25 | 20 | 19 | 18 | 15 | 5 | 39 | 250 | 75 | 0 | 0 |
| Widow | 35 | 18 | 18 | 15 | 15 | 4 | 36 | 250 | 75 | 0 | 0 |
| Xerxes (Psionic) | 13 | 18 | 15 | 20 | 15 | 3 | 31 | 250 | 75 | 0 | 0 |

## Build changes

### Grimknight

Strength 50; reduced Toughness, Mind and Presence; 25% Damage Reduction; 40-point mantle reserve with shorter travel modes; Power Defense 5. Retains his investigation skills, mantle, equipment and two fixed destinations. Overconfidence and Summerland duties remain background traits without Disadvantage credit.

### Manticore

Reduced primary Characteristics while retaining the 60-point weapon reserve, +20 armor Defense and 20-hex Flight. Queen Bansheera and CEO duties no longer award Disadvantage Points.

### Nemesis

Combat Luck reduced to +9 Hardened Defense; one Overall Skill Level; reduced primary Characteristics. His mental reserve and powers remain. Las Vegas restrictions and the not-a-hero attitude no longer award Disadvantage Points.

### Pulse

Toughness 18, Mind 15, Presence 15; Electrostatic Sphere +13 Defense. Retains her 60-point electrical reserve and +20 electricity-only Defense. Cynicism, resentment of authority and the criminal record remain background traits without Disadvantage credit.

### SAT-YR9

Strength 25, Dexterity 20, Toughness 19 and three Extra HTH Damage Classes. Killing Strike reaches 10d6 Killing including Strength. The unknown enemy and nonhuman physiology no longer award Disadvantage Points; Cannot Swim remains explicit.

### Widow

Strength 35, Dexterity/Toughness 18, Mind/Presence 15; armor +12; 50-point reserve; reduced movement, Entangle and Telekinesis; six supporting Skills become Familiarities. A fixed Augmented Strike slot provides +6d6 Normal Damage, reaching the 12d6 doubling cap with Strength. Added 75 points of playable Disadvantages consistent with her forensic-scientist/hero role: two Common/Strong psychological limitations, two Frequent/Major social limitations, and a more-powerful criminal organization hunting her at 8-.

### Xerxes

Reduced primary Characteristics; 50-point psionic reserve with reduced slots; Flight 18 hexes; Anthropology 11-; +1 purchased Stamina. Retains Versatex clothing +14 Defense. Donna and the patronizing attitude toward modern humanity remain background traits without Disadvantage credit.

## Defense compatibility

Application-saved files had lost the invented DEF Characteristic and its Power purchases. These are restored using Hero Designer's built-in PD identifier, displayed as DEF. Shared and embedded definitions now agree; Toughness supplies Defense, and Strength does not. ED is still removed. Actual open/save/reopen behavior remains to be verified in Hero Designer.

## Validation

Run `python3 HeroDesigner/audit_examples.py` to check all twenty characters in both formats. Run `python3 HeroDesigner/audit_batch.py` to regenerate the itemized HDC cost report. All source checks pass; application loading and calculation checks remain pending.

