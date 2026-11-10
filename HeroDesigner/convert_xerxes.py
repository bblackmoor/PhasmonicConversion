# Historical migration utility. Current Standard Superhero examples are maintained
# in characters/ and validated by audit_examples.py; this utility must not replace them.
"""Convert the supplied fifth-edition Xerxes, preserving the uploaded character.

This is a reviewed, character-specific conversion, not a general HDC converter.
HeroDesigner must still load and round-trip the output before application validation.
"""

from copy import deepcopy
from pathlib import Path
import argparse
import xml.etree.ElementTree as ET


def convert(source, destination):
    tree = ET.parse(source)
    root = tree.getroot()
    if root.find("CHARACTER_INFO").get("CHARACTER_NAME") != "Xerxes":
        raise ValueError("This conversion applies only to the uploaded Xerxes")
    chars = root.find("CHARACTERISTICS")
    expected = {"STR": 8, "DEX": 8, "CON": 13, "INT": 13, "EGO": 13, "PRE": 13}
    for tag, levels in expected.items():
        if int(chars.find(tag).get("LEVELS")) != levels:
            raise ValueError(f"Source {tag} differs from the reviewed version")
    root.set("TEMPLATE", "Phasmonic-Superheroic.hdt")
    # LEVELS is purchased change from the template's base, not the total score.
    defense = deepcopy(chars.find("PD"))
    defense.tag = "DEF"
    defense.set("XMLID", "DEF")
    defense.set("ALIAS", "DEF")
    defense.set("POSITION", "10")
    for item in list(chars):
        if item.tag in {"BODY", "INT", "COM", "PD", "ED", "SPD", "REC", "END"}:
            chars.remove(item)
    chars.insert(5, defense)
    for tag, label, position in [("CON", "TGH", 3), ("EGO", "MND", 4), ("PRE", "PRE", 5),
                                  ("STUN", "STA", 11), ("RUNNING", "Running", 12),
                                  ("SWIMMING", "Swimming", 13),
                                  ("LEAPING", "Leaping (running horizontal)", 14)]:
        chars.find(tag).set("ALIAS", label)
        chars.find(tag).set("POSITION", str(position))
    for item in root.iter():
        if item.get("CHARACTERISTIC") == "INT":
            item.set("CHARACTERISTIC", "EGO")
        if item.get("INPUT") == "Nanotechnoloy":
            item.set("INPUT", "Nanotechnology")

    powers = root.find("POWERS")
    ec = powers.find("ELEMENTAL_CONTROL")
    ec.set("BASECOST", "14.0")
    ec.find("NOTES").text = ("Phasmonic: 14-point base. Every slot has at least 28 Active Points. "
                            "The common OIF is counted once per slot; a slot's Focus overrides it.")
    armor = next(x for x in powers if x.get("XMLID") == "ARMOR")
    armor.tag = "DEF"
    armor.set("XMLID", "DEF")
    armor.set("ALIAS", "Defense")
    armor.set("LEVELS", "14")
    armor.set("AFFECTS_PRIMARY", "No")
    armor.set("AFFECTS_TOTAL", "Yes")
    for key in ("PDLEVELS", "EDLEVELS"):
        armor.attrib.pop(key, None)
    for modifier in list(armor.findall("MODIFIER")):
        if modifier.get("XMLID") == "COSTSEND":
            armor.remove(modifier)
    armor.find("NOTES").text = ("+14 unified Defense, Persistent, OIF (-1/2). "
                               "28 Active Points; 9-point Elemental Control slot after subtracting the 14-point base. "
                               "Adds to secondary Defense: 5 base +14 = 19. No END cost.")
    for item in powers:
        xid = item.get("XMLID")
        if xid == "EGOATTACK":
            item.set("ALIAS", "Mental Attack")
            item.set("INPUT", "Human")
            item.find("NOTES").text = "6d6 Normal Stamina damage, MCV vs MCV, resisted by Mental Defense. 60 Active Points."
        elif xid == "ENERGYBLAST":
            item.set("INPUT", "Normal")
            item.find("NOTES").text = "12d6 Normal Damage; target's unified Defense applies. 60 Active Points."
        elif xid in ("MINDCONTROL", "TELEPATHY"):
            item.set("INPUT", "Human")
        elif xid == "TRANSFORM":
            item.set("INPUT", "clothing being worn into another outfit")
            item.find("ADDER").set("OPTION_ALIAS", "another use of this Power")
            for modifier in list(item.findall("MODIFIER")):
                if modifier.get("XMLID") == "IMPROVEDTARGETGROUP":
                    item.remove(modifier)
                elif modifier.get("XMLID") == "LIMITEDTARGET":
                    modifier.set("XMLID", "LIMITEDPOWER")
                    modifier.set("ALIAS", "Limited Power")
                    modifier.set("OPTION", "3")
                    modifier.set("OPTIONID", "3")
                    modifier.set("OPTION_ALIAS", "Only clothing being worn")
                    modifier.set("COMMENTS", "Only clothing being worn")
            item.find("NOTES").text = ("Cosmetic Transform 2d6, "
                                       "Limited Power: only clothing worn (-1/2), OIF (-1/2). "
                                       "Reversal: reconfigure the clothing with this Power. "
                                       "Changes appearance only; creates no armor or other functional equipment. "
                                       "Uses the normal Transform action despite the original name Instant Change. "
                                       "10 Active Points; 5 Real Points. The source Improved Results Group modifier "
                                       "is not part of the current Phasmonic Transform construction.")

    # Original text and all Disadvantages remain intact. Only an unused notes field is populated.
    notes = root.find("CHARACTER_INFO/NOTES5")
    notes.text = ("PHASMONIC CONVERSION: source HDC, not the different Chapter One sample. "
                  "STR 18, DEX 18, TGH 23, MND 23, PRE 23; natural DEF 5, STA 46; "
                  "OCV/DCV 6, MCV 8, PER 14-, base Mental Defense 5. "
                  "Defense with Versatex clothing 19. Starting Flight 20 hexes/Phase. "
                  "Characteristics 110 + Skills 52 + Perks 2 + Talents 3 + Powers 144 = 311. "
                  "Disadvantages 100; original budget 250+100=350, leaving 39 unspent. "
                  "Costs independently audited; HeroDesigner loading and calculations are not yet application-tested. "
                  "Keep this file with Phasmonic-Base.hdt and Phasmonic-Superheroic.hdt; "
                  "select the custom Superheroic template manually if its saved reference is unresolved. "
                  "HeroDesigner may warn about no-END/Persistent powers in Elemental Control under default HERO rules; "
                  "Phasmonic permits the construction. See Xerxes-Conversion.md for the complete audit.")
    ET.indent(tree, space="  ")
    destination.parent.mkdir(parents=True, exist_ok=True)
    tree.write(destination, encoding="UTF-8", xml_declaration=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    arguments = parser.parse_args()
    if arguments.destination.resolve() == (Path(__file__).resolve().parent / 'characters/Xerxes-Phasmonic.hdc').resolve():
        parser.error('Choose a legacy output path; the current 250-point example must not be overwritten by the historical migration.')
    convert(arguments.source, arguments.destination)

