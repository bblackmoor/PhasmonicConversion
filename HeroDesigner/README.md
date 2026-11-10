# Phasmonic HeroDesigner support

This is a work in progress. The first pass establishes shared template inheritance
and aligns characteristic definitions with Chapter One. The Skills, Talents,
Powers, Modifiers, and Disadvantages catalog still needs a full conversion review.

## Installation

Keep these three files together in the same directory:

- `templates/Phasmonic-Base.hdt`: shared characteristics and existing rules catalog;
  extends HeroDesigner's built-in fifth-edition `Main.hdt`.
- `templates/Phasmonic-Heroic.hdt`: Heroic campaign overrides, including its existing
  Normal Characteristic Maxima/age selector and equipment modifiers.
- `templates/Phasmonic-Superheroic.hdt`: Superheroic entry point using shared rules.

Normal Characteristic Maxima explicitly double costs above the selected limits.
They are worth 0 points in the Heroic variant and 20 points when taken in the
Superheroic variant. The shared base supplies the Superheroic definition; the
Heroic wrapper overrides its value.

In HeroDesigner, create a character using a custom rules template and select the
Heroic or Superheroic file. The wrappers reference `Phasmonic-Base.hdt` by filename;
check inheritance resolution in the installed HeroDesigner version. Do not delete
the base file when copying a wrapper elsewhere. Back up existing characters before
switching their rules template.

The `.hdt.bak` file is an older reference copy, not an active template. The `.hde`
files are reference export formats, not completed Phasmonic character sheets.

Unified physical/energy Damage Reduction costs 30/60/120 points for 25%/50%/75%.
Both campaign wrappers inherit these costs from the shared base. Mental Damage
Reduction remains a separate purchase at 15/30/60 points. Grimknight's saved
purchase and embedded template use the corrected unified costs: his 50% Mantle
Of Arawn has 60 Active Points and costs 34 points after its existing -3/4
Limitations. His other purchases and budget are unchanged.

## Characteristic mapping

Keep the existing HeroDesigner identifiers for compatibility with saved characters
and export tags. A future export sheet must translate the displayed labels.

| HeroDesigner identifier | Phasmonic characteristic | Starting value | Cost per +1 |
| --- | --- | --- | ---: |
| STR | Strength (STR) | 10 | 1 |
| DEX | Dexterity (DEX) | 10 | 3 |
| CON | Toughness (TGH) | 10 | 3 |
| EGO | Mind (MND) | 10 | 2 |
| PRE | Presence (PRE) | 10 | 1 |
| DEF | Defense (DEF) | TGH/5 | 2 |
| STUN | Stamina (STA) | TGH x2 | 1 |

Characteristic minimum values are zero. Existing Toughness-to-Defense,
Toughness-to-Stamina, Dexterity-to-combat-value, Mind-to-Perception, and
Mind-to-mental-combat-value attributes are retained. The age-10 Mind maximum is
12, matching Chapter One. Leaping is labeled as running horizontal distance.

## Validation

Run the source checks from the repository root:

```sh
python3 HeroDesigner/validate_templates.py
```

The script checks XML, the local inheritance graph, maxima configuration, characteristic prices and
normal/age maxima against the current Chapter One tables, removed characteristics,
and retained derivation attributes. It does not execute HeroDesigner's loader,
inheritance merger, or calculation engine. Application testing is still pending.
It also checks Damage Reduction costs against Chapter Three and checks embedded
templates and saved purchases for obsolete prices.

The full character audits currently cannot complete from this checkout: the
retained `characters/source/` inputs are absent, and the application-saved
Grimknight uses an embedded template rather than the root `TEMPLATE` attribute
expected by `audit_batch.py`. These are separate from the Damage Reduction
price checks above.

The supplied `HDDocs.pdf`, Character Templates chapter (printed pages 44-51),
documents the extension hierarchy, level cost/value attributes, figured
characteristic increase attributes, and maxima configuration used here.

Use new characters without other purchases for these application checks:

| Check | Expected result |
| --- | --- |
| Default character in each variant | Five primaries at 10; DEF 2; STA 20; OCV/DCV/MCV 3; PER 11- |
| Permanent TGH 12, then TGH 13 | DEF 2, then 3; STA 24, then 26; TGH costs 6, then 9 |
| Buy +3 STA at TGH 10 | STA 23 for 3 points |
| Buy +1 DEF at TGH 10 | DEF 3 for 2 points |
| DEX 11 | OCV/DCV 4; DEX costs 3 points |
| MND 13 | MCV 4; PER 12-; MND costs 6 points |
| STR 15 | Running horizontal Leaping 3 hexes; STR costs 5 points |
| Negative primary characteristic | Cannot buy below zero |
| Heroic, normal maxima enabled | STR 21 costs 12 points; STA 51 at TGH 10 costs 32 points |
| Superheroic, maxima disabled | STR 21 costs 11 points; STA 51 at TGH 10 costs 31 points |
| Heroic age 10 or younger | Mind maximum is 12 before increased costs apply |
| Save, close, and reopen each character | Same template, values, and point totals; no missing-parent error |

Also check selling back figured characteristics; free base Mental Defense from
MND/5; Characteristic Roll versus Skill Roll rounding; and temporary versus
permanent changes to Toughness and Mind. Those require engine verification.
Do not treat a matching XML attribute as evidence that these calculations work.

## Remaining work

The original converted character is [Xerxes](characters/Xerxes-Phasmonic.hdc),
preserving the uploaded character rather than the book's different sample.
[Its conversion audit](characters/Xerxes-Conversion.md) lists every cost,
conversion decision, installation instructions, and outstanding application checks.
Run `python3 HeroDesigner/audit_xerxes.py` for its independent source audit.
`convert_xerxes.py` reproduces this specific conversion from the retained source.

The Mental Attack, Energy Blast, Telekinesis, Flight, Telepathy, Mind Control,
and Transform template entries now use no END and offer whole dice only.
Mental Attack retains its EGOATTACK identifier for compatibility. Other catalog
entries and broader engine behavior still need review.

- Run the application checks above and record the HeroDesigner build and results.
- Complete removal of fractional-die and pip options throughout the unused catalog.
- Convert Lightning Reflexes and review the remaining Healing/Regeneration options.
- Review all Skills, Talents, Powers, Modifiers, and Disadvantages against the
  active chapters; shared inheritance does not complete their conversion.
- Create sample `.hdc` characters through HeroDesigner for regression checks.
- Build a Phasmonic HTML export sheet using Appendix A as its content guide.

## Seven-character test batch

All seven uploaded characters now have Phasmonic HDC files in `characters/`.
Read [Batch-Conversion.md](characters/Batch-Conversion.md) for installation,
expected characteristic values, conversion choices and application checks.
[Batch-Costs.md](characters/Batch-Costs.md) itemizes all seven characters.

`convert_batch.py` reproduces Grimknight, Manticore, Nemesis, Pulse, SAT-YR9,
and Widow from their retained sources. `audit_batch.py` validates their identity,
biography, Disadvantages, configuration, object references, used definitions,
individual costs and Framework limits. It also rechecks Xerxes. It does not run
HeroDesigner or prove that its hard-coded routines support the conversion.

```sh
python3 HeroDesigner/convert_batch.py
python3 HeroDesigner/audit_batch.py
python3 HeroDesigner/validate_templates.py
```

The batch updates the template support these characters use, including Healing,
fixed Entangle values, whole-die Hand-to-Hand Attack, unified Survival, used
Charges counts, sense adders and Killing Strike. Combat Luck in the saved files
is represented as conditional Hardened custom Defense to avoid additions to
removed PD/ED. `update_batch_template.py` records the bounded catalog edits;
the checked-in template already includes them. The whole catalog remains a work
in progress, and application loading, totals and round-trip saving still need
testing. Widow has no source Disadvantages and remains 77 points over her earned
budget; no new Disadvantages or power reductions have been invented.


