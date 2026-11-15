# Character counterparts

All twenty characters have matching rulebook write-ups and editable Hero Designer files. Each spends exactly 250 points: 175 base + 75 actual Disadvantages, zero experience and zero unspent points.

| Character | Hero Designer file | Rulebook entry |
| --- | --- | --- |
| Alley Gator | [Alley-Gator-Phasmonic.hdc](Alley-Gator-Phasmonic.hdc) | [Write-up](../../Phasmonic%20Conversion/01a%20-%20Sample%20Characters/01a%20-%20Sample%20Characters.md#alley-gator) |
| Avalon | [Avalon-Phasmonic.hdc](Avalon-Phasmonic.hdc) | [Write-up](../../Phasmonic%20Conversion/01a%20-%20Sample%20Characters/01a%20-%20Sample%20Characters.md#avalon) |
| Banshe | [Banshe-Phasmonic.hdc](Banshe-Phasmonic.hdc) | [Write-up](../../Phasmonic%20Conversion/01a%20-%20Sample%20Characters/01a%20-%20Sample%20Characters.md#banshe) |
| Blueshift | [Blueshift-Phasmonic.hdc](Blueshift-Phasmonic.hdc) | [Write-up](../../Phasmonic%20Conversion/01a%20-%20Sample%20Characters/01a%20-%20Sample%20Characters.md#blueshift) |
| Doctor Neutron | [Doctor-Neutron-Phasmonic.hdc](Doctor-Neutron-Phasmonic.hdc) | [Write-up](../../Phasmonic%20Conversion/01a%20-%20Sample%20Characters/01a%20-%20Sample%20Characters.md#doctor-neutron) |
| Doctor Redgrave | [Doctor-Redgrave-Phasmonic.hdc](Doctor-Redgrave-Phasmonic.hdc) | [Write-up](../../Phasmonic%20Conversion/01a%20-%20Sample%20Characters/01a%20-%20Sample%20Characters.md#doctor-redgrave) |
| Fiera | [Fiera-Phasmonic.hdc](Fiera-Phasmonic.hdc) | [Write-up](../../Phasmonic%20Conversion/01a%20-%20Sample%20Characters/01a%20-%20Sample%20Characters.md#fiera) |
| Frank Jameson | [Frank-Jameson-Phasmonic.hdc](Frank-Jameson-Phasmonic.hdc) | [Write-up](../../Phasmonic%20Conversion/01a%20-%20Sample%20Characters/01a%20-%20Sample%20Characters.md#frank-jameson) |
| Heretic | [Heretic-Phasmonic.hdc](Heretic-Phasmonic.hdc) | [Write-up](../../Phasmonic%20Conversion/01a%20-%20Sample%20Characters/01a%20-%20Sample%20Characters.md#heretic) |
| The Master | [The-Master-Phasmonic.hdc](The-Master-Phasmonic.hdc) | [Write-up](../../Phasmonic%20Conversion/01a%20-%20Sample%20Characters/01a%20-%20Sample%20Characters.md#the-master) |
| Nightfall | [Nightfall-Phasmonic.hdc](Nightfall-Phasmonic.hdc) | [Write-up](../../Phasmonic%20Conversion/01a%20-%20Sample%20Characters/01a%20-%20Sample%20Characters.md#nightfall) |
| Talon | [Talon-Phasmonic.hdc](Talon-Phasmonic.hdc) | [Write-up](../../Phasmonic%20Conversion/01a%20-%20Sample%20Characters/01a%20-%20Sample%20Characters.md#talon) |
| Xerxes Chuan | [Xerxes-Chuan-Phasmonic.hdc](Xerxes-Chuan-Phasmonic.hdc) | [Write-up](../../Phasmonic%20Conversion/01a%20-%20Sample%20Characters/01a%20-%20Sample%20Characters.md#xerxes-chuan) |
| Grimknight | [Grimknight-Phasmonic.hdc](Grimknight-Phasmonic.hdc) | [Write-up](../../Phasmonic%20Conversion/01a%20-%20Sample%20Characters/01a%20-%20Sample%20Characters.md#grimknight) |
| Manticore | [Manticore-Phasmonic.hdc](Manticore-Phasmonic.hdc) | [Write-up](../../Phasmonic%20Conversion/01a%20-%20Sample%20Characters/01a%20-%20Sample%20Characters.md#manticore) |
| Nemesis | [Nemesis-Phasmonic.hdc](Nemesis-Phasmonic.hdc) | [Write-up](../../Phasmonic%20Conversion/01a%20-%20Sample%20Characters/01a%20-%20Sample%20Characters.md#nemesis) |
| Pulse | [Pulse-Phasmonic.hdc](Pulse-Phasmonic.hdc) | [Write-up](../../Phasmonic%20Conversion/01a%20-%20Sample%20Characters/01a%20-%20Sample%20Characters.md#pulse) |
| SAT-YR9 | [SAT-YR9-Phasmonic.hdc](SAT-YR9-Phasmonic.hdc) | [Write-up](../../Phasmonic%20Conversion/01a%20-%20Sample%20Characters/01a%20-%20Sample%20Characters.md#sat-yr9) |
| Widow | [Widow-Phasmonic.hdc](Widow-Phasmonic.hdc) | [Write-up](../../Phasmonic%20Conversion/01a%20-%20Sample%20Characters/01a%20-%20Sample%20Characters.md#widow) |
| Xerxes (Psionic) | [Xerxes-Phasmonic.hdc](Xerxes-Phasmonic.hdc) | [Write-up](../../Phasmonic%20Conversion/01a%20-%20Sample%20Characters/01a%20-%20Sample%20Characters.md#xerxes-psionic) |

Xerxes Chuan is the gadget-based scientist. Xerxes (Psionic), stored in `Xerxes-Phasmonic.hdc`, retains the original psionic build. Their abilities are not merged.

Alley Gator and the original twelve rulebook builds are reproduced by `build_rulebook_characters.py`. The seven original HDC builds are written into the rulebook by `export_hdc_examples.py`. The mapping JSON files record every corresponding purchase and its cost. `audit_examples.py` checks each character's statistics and purchase costs in both formats.

Use `Phasmonic-Superheroic.hdt`, with `Phasmonic-Base.hdt` beside it. Each HDC also carries an embedded copy of the shared definitions. Open/save/reopen and displayed values still need verification in Hero Designer.

