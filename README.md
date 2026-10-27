# THE PHASMONIC CONVERSION

THE PHASMONIC CONVERSION (pronounced *faz-MON-ik*) is a set of house rules for the fifth edition of the world's greatest superhero roleplaying game.

The conversion reduces bookkeeping while retaining point construction, Skills, combat maneuvers, Powers, Advantages, Limitations, and compatibility with existing material. The active chapters reproduce the rules needed for ordinary play.

Active chapters cover character creation, combat and adventuring, Powers, equipment and the environment, and changing the system.

> [!conversion]- Source-System Note
> Appendix B preserves the unchanged source text for reference. Its genre and gamemastering chapters remain available as optional advice, not as separate Phasmonic chapters; translate any mechanics or examples in them through the active rules.

# Characteristics

Characters have five primary characteristics and two figured characteristics.

| Characteristic | Abbreviation | Starting Value | Cost | Normal Maximum |
| --- | --- | ---: | ---: | ---: |
| Strength | STR | 10 | 1 point per +1 | 20 |
| Dexterity | DEX | 10 | 3 points per +1 | 20 |
| Toughness | TGH | 10 | 3 points per +1 | 20 |
| Mind | MND | 10 | 2 points per +1 | 20 |
| Presence | PRE | 10 | 1 point per +1 | 20 |
| Defense | DEF | TGH/5 | 2 points per +1 | 8 |
| Stamina | STA | TGH x2 | 1 point per +1 | 50 |

> [!conversion]- Source-System Note
> The fourteen standard characteristics are converted as follows:
>
> - Constitution and the living-durability role of Body become Toughness.
> - Intelligence and Ego become Mind.
> - Presence is retained; appearance-related effects use appropriate abilities or Disadvantages.
> - Injury formerly tracked through Body and Stun is tracked through Stamina.
> - BODY rolled on attacks becomes the attack's fixed Damage Class.
> - An object's BODY score becomes Durability.
> - Physical Defense, Energy Defense, and resistant defenses become unified Defense.
> - Strength and Dexterity are unchanged.
> - Speed, Recovery, and Endurance are removed.

# Combat

Every character has one Phase in each Segment. Each Segment lasts roughly two seconds, six Segments compose a Turn, and five Turns make one minute.

At the beginning of combat, the side that initiated the conflict acts first. If neither side clearly initiated, the players' side acts first. A side that is Surprised acts second. The sequence established in the first Segment is repeated in every subsequent Segment.

Each side uses or forfeits all its characters' Phases before the next side acts. The players decide the order of player characters, and the GM decides the order of NPCs. If more than two independent sides participate, the GM establishes their order at the beginning of combat. Held Actions, Aborts, and other interrupts occur whenever their rules allow.

# Damage

Every damaging attack inflicts either Normal Damage or Killing Damage. Both use the same dice, point costs, and Defense.

Roll the damage dice and add the face values. Subtract the target's Defense, to a minimum of 0, and subtract the remaining damage from Stamina. Round final Stamina damage up after multipliers or reductions.

Each 1d6 of damage supplies 1 Damage Class and normally costs 5 Character Points before modifiers. Advantages and Limitations change point cost, not DC. All dice pools and Damage Classes use whole numbers; discard fractional dice and DCs. Less than one full die contributes no die.

> [!conversion]- Source-System Note
> Damage Class replaces BODY rolled when a standard rule uses BODY as a fixed measure of force, penetration, or structural effect.

Normal Damage is nonlethal: it can reduce positive Stamina to 0, but cannot reduce Stamina below 0 or further reduce Stamina already at 0 or less. It does not cause or stop dying. Killing Damage may cause a character reduced to 0 Stamina or less to begin dying.

If one effect causes a character to lose more Stamina than their current Toughness after Defense, the character is Stunned. Recovering from being Stunned uses the character's next regular Phase but does not restore Stamina.

# Recovery, Unconsciousness, And Death

A Recovery Roll is a Toughness Roll. Success restores 1 Stamina and stabilizes a dying character. A conscious character may spend a Full Phase taking a Recovery. An unconscious character makes a Recovery Roll automatically at the end of each Turn. No Recovery Rolls are available while unable to breathe; appropriate Life Support satisfies this requirement.

A character reduced to 0 Stamina by Normal Damage is unconscious and stable. Normal Damage does not stabilize an already dying character.

A character reduced to 0 Stamina or less by Killing Damage is unconscious. Unless the damage kills them instantly, they make a Toughness Roll. Failure means they are dying; success means they are stable. A dying character loses 1 Stamina at the end of each Turn before making a Recovery Roll.

A character dies when their Stamina reaches negative maximum Stamina or lower, using their normal, unadjusted maximum Stamina.

# Powers

Powers do not cost END to activate or maintain. Defense costs 2 Character Points per +1. Ranged and hand-to-hand attacks may each be bought as either Normal or Killing Damage.

The Power catalog supplies complete entries and explains the Power Modifiers.

> [!conversion]- Source-System Note
> Armor and Force Field are folded into Defense. Damage Resistance is removed because Defense protects against both Normal and Killing Damage. Mental Attack replaces Ego Attack. The catalog identifies retained, revised, folded, removed, and new Powers.

# Equipment, Objects, And The Environment

Chapter Four includes the integrated Equipment Guide: fantasy, martial arts, modern, and science fiction catalogs, together with weapons, armor, falling, collisions, drowning, exposure, environmental hazards, objects, walls, vehicles, bases, automatons, animals, and standard NPCs.

Unliving structures use Defense and Durability. Subtract Defense from an attack's fixed Damage Class and subtract any remainder from Durability. At 0 Durability, the object is broken or nonfunctional. At negative maximum Durability, it is destroyed beyond ordinary repair.

# Files

- [HeroDesigner support](HeroDesigner/README.md) documents the shared Phasmonic rules template, campaign variants, validation, and remaining conversion work.
- [Review follow-up](REVIEW_NOTES.md) records pending source-comparison work outside the rules chapters.
- `Phasmonic Conversion/` contains the current conversion rules.
- `Phasmonic Conversion/000 - Table Of Contents/` contains the complete table of contents, including individual Skills, Talents, combat maneuvers, and Powers.
- `Phasmonic Conversion/Appendix A - Phasmonic Character Sheet/` contains a printable, system-specific character record.
- `Phasmonic Conversion/Appendix B - Hero System 5e/` contains the unchanged standard reference text. Its original terminology remains intact.


