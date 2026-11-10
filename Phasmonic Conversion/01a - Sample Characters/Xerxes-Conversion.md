# Xerxes: Phasmonic conversion

Converted from `source/Xerxes-Hero5e.hdc`. This preserves the uploaded Xerxes;
it is not a reconstruction of the different Xerxes Chuan in the book's sample
characters. The original file is retained unchanged for reference.

## Result

| STR | DEX | TGH | MND | PRE | Natural DEF | STA |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 18 | 18 | 23 | 23 | 23 | 5 | 46 |

OCV 6; DCV 6; MCV 8; PER 14-; base Mental Defense 5.
Defense with Versatex clothing: 19. Flight: 20 hexes per Phase.
Mental Attack: 6d6 Normal damage. Telekinetic strike: 12d6 Normal damage.
The Psionics reserve remains 60 points with five fixed slots.

| Category | Points |
| --- | ---: |
| Characteristics | 110 |
| Skills | 52 |
| Perks | 2 |
| Talents | 3 |
| Powers, including Frameworks | 144 |
| Total spent | **311** |
| Disadvantages | 100 |
| Original budget: 250 base + 100 Disadvantages | 350 |
| Unspent | **39** |

The conversion preserves capabilities rather than spending the freed points on
new abilities or forcing the character into the book's 250-point sample budget.

## Conversion decisions

- HDC `LEVELS` values are purchased increments, not final scores. For example,
  STR 8 in the source means Strength 18. Those primary increments are retained.
- Constitution maps to Toughness. Intelligence and Ego are both 23 in this source,
  so Mind is 23. The two are not added together. BODY, COM, PD, ED, SPD, REC,
  and END entries are removed. INT-based Skills reference EGO, the internal Mind
  identifier. Characteristic prices come from the Phasmonic template.
- The old STUN entry had no direct purchase. New Stamina is therefore TGH x2 = 46.
  Unified natural Defense is TGH/5 = 5 after normal rounding.
- Equal 14 PD/14 ED armor becomes +14 Defense, not +28. It is represented by the
  DEF Characteristic bought as a Power, with the existing Focus. This avoids
  relying on the built-in Armor object's separate PD/ED calculations. It adds to
  secondary Defense while the clothing is available.
- Future tech retains Elemental Control, which exists in the current rules.
  Its base drops from 20 to 14 because the converted armor has 28 Active Points.
  Base cost: 14 / 1.5 = 9. Armor slot: (28 - 14) / 1.5 = 9. Flight slot:
  (40 - 14) / 1.5 = 17. Common and slot-specific Focus do not stack; the slot's
  Focus overrides the same common Modifier, as documented in HDDocs, page 25.
- Costs END to Activate is removed. The seven relevant active-Power template
  entries now use no END; their fractional-die/pip purchase options are removed.
  Other, unreviewed catalog entries remain outside this conversion's scope.
- EGOATTACK is retained as the compatible internal identifier and displayed as
  Mental Attack. Its damage is Normal. Mental Attack, Telepathy, and Mind Control
  use the default Human class of minds. Telekinetic strike uses unified Defense.
- Instant Change remains Cosmetic Transform 2d6, limited to clothing being worn
  (-1/2), OIF (-1/2). The restriction is represented by Limited Power. The source
  Improved Results Group (+1/4) is removed because the current Transform entry
  requires a defined result and does not include that Advantage. 10 Active Points,
  5 Real Points. Reversal is another use of the Power. The original name does not
  grant a free action; it uses normal Transform timing. It creates no functional
  armor, equipment, or resources.
- Background, personality, appearance, identity, and all eight Disadvantages are
  retained. An unused Notes 5 field contains the conversion summary. The Science
  Skill spelling Nanotechnoloy is corrected to Nanotechnology.

## Complete cost audit

Costs are calculated from the converted HDC and template definitions, including
selected options and Common Modifier overrides. Active Points, Real Cost, and
fixed-slot costs are rounded separately; exact halves round down. These are
independent Phasmonic calculations, not observed HeroDesigner output.


### Characteristics (110)

| Item | Cost |
| --- | ---: |
| STR | 8 |
| DEX | 24 |
| TGH | 39 |
| MND | 26 |
| PRE | 13 |
| DEF | 0 |
| STA | 0 |
| Running | 0 |
| Swimming | 0 |
| Leaping (running horizontal) | 0 |

### Skills (52)

| Item | Cost |
| --- | ---: |
| Acting (8- Familiarity) | 1 |
| Breakfall | 3 |
| Bureaucratics | 3 |
| Computer Programming | 3 |
| Conversation | 3 |
| Criminology (8- Familiarity) | 1 |
| Deduction | 3 |
| Electronics | 3 |
| Forensic Medicine | 3 |
| Inventor | 3 |
| Paramedics | 3 |
| Persuasion | 3 |
| Anthropology | 3 |
| Biology | 3 |
| Chemistry | 3 |
| Nanotechnology | 3 |
| Physics | 3 |
| Temporal mechanics (8- Familiarity) | 1 |
| Security Systems (8- Familiarity) | 1 |
| Private detective | 3 |

### Perks (2)

| Item | Cost |
| --- | ---: |
| Nemesis Investigations | 2 |

### Talents (3)

| Item | Cost |
| --- | ---: |
| Lightning Calculator | 3 |

### Disadvantages (100)

| Item | Cost |
| --- | ---: |
| Donna (Teri Garr), the receptionist who knows his secret | 15 |
| ASGARD (Techno-fascist arms dealers) | 15 |
| Not Allowed in Las Vegas | 5 |
| Temporal Constabulary | 10 |
| Curious | 10 |
| Considers 21st century humanity to be quaint, simple creatures: dangerous, but also rather adorable | 10 |
| Cares about people and wants to help | 20 |
| Secret identity as The Man From The 31st Century | 15 |

### Powers (144)

| Item | Cost |
| --- | ---: |
| Flash Defense | 2 |
| Ground-penetrating Radar | 5 |
| Light Amplification | 2 |
| Radio | 5 |
| Psionics | 60 |
| Psionic Blast | 6 |
| Telekinesis | 6 |
| Telekinetic strike | 6 |
| Telepathy | 6 |
| Suggestion | 6 |
| Future tech | 9 |
| Versatex clothing | 9 |
| Flight ring | 17 |
| Instant Change | 5 |

## Loading and verification

Copy `Xerxes-Phasmonic.hdc`, `Phasmonic-Base.hdt`, and
`Phasmonic-Superheroic.hdt` into the same local folder. Open the character in
HeroDesigner. If the saved template reference is unresolved, choose the custom
Superheroic template manually through the Template menu.

Source checks pass: XML parsing, unique saved IDs, resolved parent links,
retained biography and Disadvantages, Skill characteristic references,
individual costs, Multipower reserve limits, and Elemental Control minima.

HeroDesigner is not installed in this execution environment. The following still
need application validation; passing source checks does not prove loader or engine
behavior:

1. The custom template and DEF Characteristic-as-Power load without losing entries.
2. Natural DEF 5, secondary DEF 19, STA 46, and all values and costs above appear.
3. The no-END/Persistent Defense and Flight remain in Elemental Control. The
   default HERO campaign rules may warn about them; HDDocs page 27 explains that
   campaign rules can permit Powers that do not normally cost END. The Phasmonic
   Framework rules allow this construction.
4. Base Mental Defense 5 is available without purchasing a separate Power. The
   Phasmonic rule is recorded here and in Notes 5; automatic engine display has
   not been established by this conversion.
5. Background Skills and ordinary Skills display the correct rolls, using
   Phasmonic Skill rounding. Familiarities remain 8-.
6. Instant Change retains a defined reversal method and both Limitations.
7. Save, close, and reopen: preserve the same Powers, parents, values, and costs.

Run from the repository root:

```sh
python3 HeroDesigner/validate_templates.py
python3 HeroDesigner/audit_xerxes.py
python3 HeroDesigner/convert_xerxes.py HeroDesigner/characters/source/Xerxes-Hero5e.hdc HeroDesigner/characters/Xerxes-Phasmonic.hdc
```

The converter is specific to this reviewed Xerxes source. It is not a general
converter for the remaining six uploaded characters.
