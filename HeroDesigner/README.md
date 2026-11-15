# Phasmonic Hero Designer support

The current examples are Standard Superheroes: **175 Base Points + 75 actual
Disadvantage Points = 250 spent Character Points**, with **0 experience** and
**0 unspent points**. All twenty characters now have both a rulebook write-up and an editable HDC
file. The gadget-based Xerxes Chuan and Xerxes (Psionic) remain distinct builds.
[Counterparts.md](characters/Counterparts.md) links every HDC file to its matching
rulebook heading.

## Installation

Keep these three files together in your templates directory:

- `Phasmonic-Base.hdt`: shared rules, extending the built-in fifth-edition Main template.
- `Phasmonic-Heroic.hdt`: Heroic campaign overrides.
- `Phasmonic-Superheroic.hdt`: Superheroic entry point for these examples.

Keep HDC files in your characters directory. Choose the custom Superheroic template
when opening an example if Hero Designer cannot resolve its saved template path.
The embedded shared definitions have also been updated. See the rules' Appendix B
for the full installation instructions. The `.hdt.bak` file is an older reference
copy, not an active template; the `.hde` files are reference export formats.

## Template loading

All three active templates declare `version="2.0"`. A **Version 1 Template
Detected** warning requires checking the selected files and their parent
templates; changing enabled sources does not correct a format warning.
The supplied preferences now point the character template directory to this
GitHub checkout's `HeroDesigner/templates` directory instead of the older
Dropbox copy. Verify that directory in **File → Preferences → System** on your
own installation. Select the Heroic or Superheroic template from the updated
directory using **Current Character → Change Current Template →
Custom/Non-Standard Rules → Choose File**.

## Enabled sources

The supplied `appPrefs.xml` enables both **Hero System Fifth Edition Rule Book**
and **The Phasmonic Conversion** for all characters opened in that Hero Designer
installation. Source selections are application-wide, not individual character
purchases. Existing installations should enable both sources in their source
selection settings.

The Heroic and Superheroic templates inherit Phasmonic-Base, which extends
`builtIn.Main.hdt` (fifth edition). Template inheritance supplies definitions;
the enabled-source filter separately controls which catalog entries appear.
Keep both sources enabled to show the inherited fifth-edition entries and all
Phasmonic-tagged entries. Refresh existing characters' templates when applying
updated definitions.

## Skill option sources

The shared template tags these published options as both **The Phasmonic Conversion**
and **Hero System Fifth Edition Rule Book**. The latter keeps them visible when
only the standard fifth-edition source is enabled; no supplement needs enabling:

| Option | Cost per level | Rules |
| --- | ---: | --- |
| Combat Skill Levels: a broadly defined category of attacks | 5 | Chapter One |
| Mental Combat Levels: all Mental Combat | 5 | Chapter One |
| Movement Skill Levels: one movement mode | 2 | Chapter Four |
| Movement Skill Levels: all movement modes | 3 | Chapter Four |

The Heroic and Superheroic templates inherit these options from the shared base.
Refresh an existing character's template to apply the corrected source tags to
its saved definitions. Enabling all of **The Ultimate Skill** or **Fantasy Hero**
also exposes options outside the published Phasmonic rules; it is not required
for these four options.

## Characteristics and defenses

| Internal identifier | Display | Starting value | Cost per +1 |
| --- | --- | --- | ---: |
| STR | STR | 10 | 1 |
| DEX | DEX | 10 | 3 |
| CON | TGH | 10 | 3 |
| EGO | MND | 10 | 2 |
| PRE | PRE | 10 | 1 |
| PD | DEF | TGH/5 | 2 |
| STUN | STA | TGH x2 | 1 |

Unified Defense uses Hero Designer's built-in **PD** identifier, displayed as
**DEF**. It protects against physical and energy attacks, Normal and Killing
Damage. ED remains removed. The old invented `DEF` identifier disappeared from
application-saved characters, including Defense purchases made as Powers. The
current examples restore those purchases using PD. Toughness provides base
Defense; Strength does not. Conditional Defense must still be subtracted when
its condition does not apply.

Unified physical/energy Damage Reduction costs **30/60/120** for 25%/50%/75%.
Mental Damage Reduction remains separate at 15/30/60. Grimknight now purchases
25% unified reduction, with his existing OIF and ferrous-material exception,
for 30 Active Points and 17 Real Points.

## Current examples and validation

[Standard-Superheroes.md](characters/Standard-Superheroes.md) records the current
characteristics and rebalancing decisions. [Batch-Costs.md](characters/Batch-Costs.md)
itemizes every saved purchase; its JSON companion supplies the same audit data.

Run from the repository root:

```sh
python3 HeroDesigner/audit_examples.py
python3 HeroDesigner/audit_batch.py
python3 HeroDesigner/audit_xerxes.py
```

The checks cover all twenty characters in both formats, each corresponding
purchase and characteristic value, characteristic purchase arithmetic,
actual Disadvantage values and category limits in the HDCs, known definitions and
options, object references, Framework capacity, Damage Reduction costs, embedded
Defense definitions, and the 175/75/250/0/0 budget. Historical source uploads are
not needed. These are source checks, not the Hero Designer calculation engine.

Application validation still needs to confirm all twenty files open, display 250
spent/250 available and 0 experience/unspent, retain DEF and Defense Powers, and
preserve those values after save/reopen. At TGH 15, verify natural DEF 3 and STA 30
before purchases; at STR 50/TGH 15, DEF must still derive from TGH. A wrapper alone
must resolve the shared base. Conditional Combat Luck and Force Field behavior also
requires application verification.

The Skills, Talents, Powers, Modifiers, and Disadvantages catalog remains a work
in progress; these checks cover the definitions used by the current examples.
Whole-die options, resource-free Powers, and other engine behavior outside that
scope still need a full conversion review.

## Rebuilding the counterparts

```sh
python3 HeroDesigner/build_rulebook_characters.py
python3 HeroDesigner/export_hdc_examples.py
python3 HeroDesigner/audit_examples.py
python3 HeroDesigner/audit_batch.py
```

The first script reads Alley Gator and the twelve original rulebook builds and creates their HDC
counterparts, including native Skill Enhancer lists and Framework references. It
checks every individual purchase against its printed cost. The second reads the
seven original HDC builds and replaces only their delimited sections in the
sample chapter. The mapping JSON files let the audit compare both directions.
Shared and embedded templates must remain synchronized when catalog rules change.
The new files include the full published descriptions and special procedures in
character notes. No cost-only placeholder Powers or Skills are used.

## Historical tools

`convert_batch.py` and `convert_xerxes.py` document the earlier character-specific
migration from uploaded HERO files. They do not reproduce the rebalanced current
examples, and their original source uploads are not included in this repository.
The batch tool writes to `characters/legacy-conversions/`; the Xerxes tool rejects
the current example as its destination. Do not substitute those historical outputs
for the current examples. `update_batch_template.py` records bounded catalog edits
that are already incorporated into the shared template.

