"""Independent source audit of the converted Xerxes; not the HeroDesigner engine."""

from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import xml.etree.ElementTree as ET


HERE = Path(__file__).resolve().parent


def require(condition, message):
    if not condition:
        raise ValueError(message)


def rounding(value):
    """Positive point costs: nearest integer, exact half down, at every stage."""
    value = F(value)
    require(value >= 0, "This bounded audit does not support negative point costs")
    integer = value.numerator // value.denominator
    return integer + (value - integer > F(1, 2))


def identifier(node):
    return node.get("XMLID", node.tag)


def find_definition(container, xid):
    item = next((x for x in container if identifier(x) == xid), None)
    require(item is not None, f"Missing template definition: {xid}")
    return item


def values(definition, saved):
    attributes = dict(definition.attrib)
    option = saved.get("OPTIONID")
    if option:
        if identifier(definition) == "FLASHDEFENSE" and option == "SIGHTGROUP":
            # HeroDesigner stores the protected Sense Group as OPTIONID; it is not a cost option.
            return attributes
        choice = next((x for x in definition.findall("OPTION") if x.get("XMLID") == option), None)
        require(choice is not None, f"Unknown option: {identifier(definition)} / {option}")
        attributes.update(choice.attrib)
    return attributes


def adder_cost(saved, definition):
    attrs = values(definition, saved)
    return F(attrs.get("BASECOST", "0")) + F(saved.get("LEVELS", "0")) * F(attrs.get("LVLCOST", "0")) / F(attrs.get("LVLVAL", "1"))


def audit():
    rules = ET.parse(HERE / "templates/Phasmonic-Base.hdt").getroot()
    original = ET.parse(HERE / "characters/source/Xerxes-Hero5e.hdc").getroot()
    character = ET.parse(HERE / "characters/Xerxes-Phasmonic.hdc").getroot()
    require(character.get("TEMPLATE") == "Phasmonic-Superheroic.hdt", "Wrong character template")
    require(character.find("CHARACTER_INFO").attrib == original.find("CHARACTER_INFO").attrib, "Identity metadata changed")
    ids = Counter(x.get("ID") for x in character.iter() if x.get("ID"))
    require(all(n == 1 for n in ids.values()), "Duplicate saved object IDs")
    for node in character.iter():
        require(not node.get("PARENTID") or node.get("PARENTID") in ids, "Dangling parent reference")
        require(node.get("CHARACTERISTIC") not in {"INT", "BODY", "COM", "PD", "ED", "SPD", "REC", "END"}, "Obsolete characteristic reference")
    for field in original.find("CHARACTER_INFO"):
        if field.tag != "NOTES5":
            other = character.find("CHARACTER_INFO/" + field.tag)
            require(ET.tostring(field) == ET.tostring(other), f"Biography field changed: {field.tag}")
    for section in ("SKILLS", "PERKS", "TALENTS", "POWERS"):
        require(len(character.find(section)) == len(original.find(section)), f"An ability was lost or added: {section}")
    require(ET.tostring(original.find("DISADVANTAGES")) == ET.tostring(character.find("DISADVANTAGES")), "Original Disadvantages changed")
    require(ET.tostring(original.find("BASIC_CONFIGURATION")) == ET.tostring(character.find("BASIC_CONFIGURATION")), "Original point budget changed")

    sections = {}
    chars = rules.find("CHARACTERISTICS")
    char_rows = []
    for saved in character.find("CHARACTERISTICS"):
        definition = find_definition(chars, identifier(saved))
        cost = rounding(F(saved.get("LEVELS")) * F(definition.get("LVLCOST")) / F(definition.get("LVLVAL")))
        char_rows.append((saved.get("ALIAS"), cost))
    sections["Characteristics"] = char_rows

    for section in ("SKILLS", "PERKS", "TALENTS", "DISADVANTAGES"):
        results = []
        for saved in character.find(section):
            definition = find_definition(rules.find(section), identifier(saved))
            if saved.get("FAMILIARITY") == "Yes":
                cost = F(definition.get("FAMILIARITYCOST"))
            elif saved.tag == "SKILL":
                choice = next((x for x in definition.findall("CHARACTERISTIC_CHOICE/ITEM") if x.get("CHARACTERISTIC") == saved.get("CHARACTERISTIC")), None)
                require(choice is not None, f"Skill has no matching characteristic choice: {identifier(saved)}")
                cost = F(choice.get("BASECOST")) + F(saved.get("LEVELS")) * F(choice.get("LVLCOST")) / F(choice.get("LVLVAL"))
            else:
                cost = F(definition.get("BASECOST", "0")) + F(saved.get("LEVELS")) * F(definition.get("LVLCOST", "0")) / F(definition.get("LVLVAL", "1"))
            for adder in saved.findall("ADDER"):
                cost += adder_cost(adder, find_definition(definition, identifier(adder)))
            label = saved.get("INPUT") or saved.get("NAME") or saved.get("ALIAS")
            if saved.tag == "SKILL" and saved.get("FAMILIARITY") == "Yes":
                label += " (8- Familiarity)"
            results.append((label, rounding(cost)))
        sections[section.title()] = results

    powers = character.find("POWERS")
    by_id = {x.get("ID"): x for x in powers}
    power_rows = []
    for saved in powers:
        if saved.tag == "LIST":
            continue
        parent = by_id.get(saved.get("PARENTID"))
        if saved.tag in {"ELEMENTAL_CONTROL", "MULTIPOWER"}:
            base = F(saved.get("BASECOST"))
        else:
            container = chars if identifier(saved) == "DEF" else rules.find("POWERS")
            definition = find_definition(container, identifier(saved))
            require(definition.get("USESEND") == "No", f"Power still costs END: {identifier(saved)}")
            require(not any(x.get("XMLID") in {"PLUSONEHALFDIE", "PLUSONEPIP", "MINUSONEPIP"} for x in definition.iter("ADDER")), "Fractional-die option remains in a used Power")
            attrs = values(definition, saved)
            base = F(attrs.get("BASECOST", "0")) + F(saved.get("LEVELS")) * F(attrs.get("LVLCOST", "0")) / F(attrs.get("LVLVAL", "1"))
            for adder in saved.findall("ADDER"):
                base += adder_cost(adder, find_definition(definition, identifier(adder)))
        # Manual p.25: a slot modifier replaces the same Common Modifier, rather than stacking.
        modifiers = {identifier(x): x for x in (parent.findall("MODIFIER") if parent is not None else [])}
        modifiers.update({identifier(x): x for x in saved.findall("MODIFIER")})
        advantage = F(0)
        limitation = F(0)
        for modifier in modifiers.values():
            require(identifier(modifier) not in {"COSTSEND", "REDUCEDEND", "IMPROVEDTARGETGROUP"}, "Obsolete modifier retained")
            amount = adder_cost(modifier, find_definition(rules.find("MODIFIERS"), identifier(modifier)))
            require(amount == F(modifier.get("BASECOST")), "Saved modifier value disagrees with the template")
            if amount >= 0:
                advantage += amount
            else:
                limitation -= amount
        active = rounding(base * (1 + advantage))
        chargeable = active
        if parent is not None and parent.tag == "ELEMENTAL_CONTROL":
            ec_base = F(parent.get("BASECOST"))
            require(active >= 2 * ec_base, "Elemental Control slot is below twice the base")
            chargeable -= ec_base
        real = rounding(F(chargeable) / (1 + limitation))
        if parent is not None and parent.tag == "MULTIPOWER":
            require(active <= F(parent.get("BASECOST")), "Multipower slot exceeds reserve")
            require(saved.get("ULTRA_SLOT") == "Yes", "Expected a fixed Multipower slot")
            real = max(1, rounding(F(real, 10)))
        label = saved.get("NAME") or saved.get("ALIAS")
        power_rows.append((label, real))
    sections["Powers"] = power_rows
    totals = {name: sum(cost for _, cost in entries) for name, entries in sections.items()}
    require(totals == {"Characteristics": 110, "Skills": 52, "Perks": 2, "Talents": 3, "Disadvantages": 100, "Powers": 144}, f"Cost audit differs: {totals}")
    print("PASS: biography, budget, object IDs, parent links, characteristic references, template-backed costs, and Framework limits.")
    for name, entries in sections.items():
        print(f"\n{name}: {totals[name]}")
        for label, cost in entries:
            print(f"  {cost:3}  {label}")
    print("\nTOTAL SPENT 311; DISADVANTAGES 100; AVAILABLE 350; UNSPENT 39.")
    print("HeroDesigner application loading, displayed totals, and round-trip saving remain untested.")


if __name__ == "__main__":
    audit()
