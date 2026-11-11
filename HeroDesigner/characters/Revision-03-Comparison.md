# Hero Designer original / -02 / -03 comparison

Reviewed all 19 original Phasmonic HDC files against the corresponding files saved by the user in Hero Designer. Originals and `-02.hdc` files are retained unchanged. The corrected comparison copies use `-03.hdc`.

## Findings

No complete characteristic, skill, perk, talent, martial maneuver, power, or Disadvantage entry disappeared: every original/-02 pair has the same number of purchases in each section. Character backgrounds and nonempty information fields were also preserved. However, retained XML does not mean retained working mechanics. The originals contained several serialization errors, and Hero Designer faithfully saved the resulting incomplete or defaulted purchases:

- Generated Adders omitted `SELECTED="YES"`. Their descriptions survived, but many Disadvantage options and Life Support benefits became unselected and contributed no cost/effect. Eleven generated characters consequently had zero earned Disadvantages in their saved versions; Banshe retained only his 10-point Unluck. Widow retained only her 15-point Hunted. The other six converted characters retained 75. (There are 12 rulebook-generated characters in total, including Banshe.)
- Generated IDs such as `book-Doctor-Neutron-12` are not numeric longs. Hero Designer replaces them on load, while text `PARENTID` links cannot reconnect. This lost the intended Multipower slot relationships and some Skill Enhancer relationships. Revision 03 uses numeric IDs and matching numeric parent IDs.
- Several generated fixed-cost abilities saved `BASECOST="0.0"`, overriding their template costs. Desolidification, HRRP, Eidetic Memory and other purchases could therefore load with zero base cost. These values now come from the selected template definition.
- Banshe, Doctor Neutron and Talon had broad Combat Skill Levels default to the single-attack option. The intended broad option is restored. The embedded data in the saved files also included duplicate/stale base templates, including a 4-point broad level alongside the current 5-point definition. Revision 03 embeds one complete current rules template.
- Doctor Neutron, Frank Jameson and Talon had duplicate Hardened modifiers on Combat Luck. Hero Designer drops the duplicate. Revision 03 retains one Hardened modifier, matching the intended description.
- Grimknight originally had a zero-level Increased Mass placeholder on his long-range Teleport despite a note explicitly saying no increased mass. The saved -02 file correctly omitted it. Revision 03 preserves that correction; leaving the placeholder would be promoted to a paid Increased Mass level by the engine.
- Blueshift’s generic Single Driving familiarity was labeled Skating but cost 2 in the engine. It is replaced by the actual 1-point Skating familiarity.
- The Master’s Hardened Mental Defense costs 16 in the engine, rather than the previous estimated 15. Revision 03 reduces purchased Stamina by 1, preserving all abilities and balancing the build at 250. This is the only deliberate numerical characteristic change. His embedded rulebook notes from the original are retained for comparison; the revision is called out in Notes 4.

The Disadvantages themselves were already character-specific: enemies and obligations, identities, personal principles and weaknesses. They have been restored as functioning selections rather than replaced with generic filler.

## Point reconciliation

The -02 columns below are recalculations by the repository’s HERO Designer 6 build 20260405 with its supplied embedded data. An external template or later edits can change what an existing installation displays. Revision 03 uses one canonical embedded template. All final copies have base 175, earned/allowed Disadvantages 75, experience 0, and balance 0.

| Character | -02 spent | -02 earned Disads | -03 spent | -03 earned Disads | -03 balance |
| --- | ---: | ---: | ---: | ---: | ---: |
| Avalon | 203 | 0 | 250 | 75 | 0 |
| Banshe | 236 | 10 | 250 | 75 | 0 |
| Blueshift | 236 | 0 | 250 | 75 | 0 |
| Doctor Neutron | 383 | 0 | 250 | 75 | 0 |
| Doctor Redgrave | 218 | 0 | 250 | 75 | 0 |
| Fiera | 247 | 0 | 250 | 75 | 0 |
| Frank Jameson | 246 | 0 | 250 | 75 | 0 |
| Grimknight | 250 | 75 | 250 | 75 | 0 |
| Heretic | 384 | 0 | 250 | 75 | 0 |
| Manticore | 250 | 75 | 250 | 75 | 0 |
| Nemesis | 250 | 75 | 250 | 75 | 0 |
| Nightfall | 330 | 0 | 250 | 75 | 0 |
| Pulse | 250 | 75 | 250 | 75 | 0 |
| SAT-YR9 | 250 | 75 | 250 | 75 | 0 |
| Talon | 304 | 0 | 250 | 75 | 0 |
| The Master | 215 | 0 | 250 | 75 | 0 |
| Widow | 250 | 15 | 250 | 75 | 0 |
| Xerxes Chuan | 343 | 0 | 250 | 75 | 0 |
| Xerxes | 250 | 75 | 250 | 75 | 0 |

## Validation

All 19 revisions were loaded through Hero Designer’s own headless model, serialized with its own `getSaveXML()` implementation, reopened, and compared. Cost, active cost, levels, IDs, parent links, fixed/variable slots, displayed purchase descriptions and purchase notes remained the same (allowing the harmless Knowledge Skill/KS abbreviation). All 19 passed with 250 spent, 175 base, 75 earned Disadvantages, zero experience and zero balance. Portable template identifiers were then substituted and every final delivered file was loaded and checked again. The final comparison copies use UTF-8 XML to avoid doubling their size; all 19 were loaded once more after that encoding change.

No simulated Python cost calculation is used as proof of these totals. The older Python cost audit missed the serialization issues and disagrees with some class-specific Hero Designer calculations; its earlier 250-point claims were insufficient. The application engine is the authority for this revision’s displayed totals. Interactive Windows UI inspection remains for the user’s comparison.

## Reproduce

From `HeroDesigner`, with Java available:

```sh
python repair_roundtrip_characters.py
java -Djava.awt.headless=true -Xmx1g -cp HD6.jar RoundTripAudit.java characters/*-03.hdc
```

The repair script writes only the revision-03 copies. RoundTripAudit refuses unbalanced builds and saves only after purchase snapshots match. No original or -02 file is overwritten. For a read-only final check:

```sh
java -Djava.awt.headless=true -Xmx1g -cp HD6.jar RoundTripAudit.java --verify-only characters/*-03.hdc
```
