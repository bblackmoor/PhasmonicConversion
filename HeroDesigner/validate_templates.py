"""Check Phasmonic template sources against Chapter One; does not run HeroDesigner."""

from pathlib import Path
import sys
import xml.etree.ElementTree as ET


ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = ROOT / "HeroDesigner" / "templates"
CHAPTER = ROOT / "Phasmonic Conversion" / "01 - Chapter One - Character Creation" / "01 - Chapter One - Character Creation.md"
IDS = {"STR": "STR", "DEX": "DEX", "TGH": "CON", "MND": "EGO", "PRE": "PRE", "DEF": "PD", "STA": "STUN"}


def check(condition, message):
    if not condition:
        raise ValueError(message)


def rows(text):
    return [[cell.strip() for cell in line.strip().strip("|").split("|")]
            for line in text.splitlines() if line.startswith("|")]


def chain(filename, seen=()):
    check(filename not in seen, f"Inheritance cycle: {seen + (filename,)}")
    path = TEMPLATES / filename
    check(path.is_file(), f"Missing parent template: {filename}")
    root = ET.parse(path).getroot()
    check(root.tag == "TEMPLATE", f"Invalid template root: {filename}")
    check(root.get("version") == "2.0", f"Missing or unsupported template version: {filename}; expected version=2.0")
    parent = root.get("extends", "")
    check(bool(parent), f"Missing parent declaration: {filename}")
    if parent.startswith("builtIn."):
        check(parent == "builtIn.Main.hdt", f"Unexpected built-in rules: {parent}")
        return [(filename, root)]
    check(Path(parent).name == parent, f"Parent must be a sibling filename: {parent}")
    return chain(parent, seen + (filename,)) + [(filename, root)]


def validate():
    chapter = CHAPTER.read_text(encoding="utf-8")
    characteristics = chapter.split("## Rounding", 1)[0]
    age = chapter.split("## Age\n", 1)[1].split("## Dependence", 1)[0]
    base = ET.parse(TEMPLATES / "Phasmonic-Base.hdt").getroot()
    powers_chapter = next((ROOT / "Phasmonic Conversion").glob("03*/*.md")).read_text(encoding="utf-8")
    reduction_section = powers_chapter.split("## Damage Reduction\n", 1)[1].split("## Defense\n", 1)[0]
    check("**Point Cost:** 30/60/120 Character Points for 25%/50%/75%" in reduction_section,
          "Damage Reduction chapter costs differ")
    for level, physical, mental in ((25, 30, 15), (50, 60, 30), (75, 120, 60)):
        for suffix, expected in (("NORMAL", physical), ("MENTAL", mental)):
            option_id = f"LVL{level}{suffix}"
            option = base.find(f"POWERS/DAMAGEREDUCTION/OPTION[@XMLID='{option_id}']")
            check(option is not None and option.get("BASECOST") == str(expected),
                  f"Damage Reduction price differs: {option_id}")
            for path in (ROOT / "HeroDesigner/characters").glob("*-Phasmonic.hdc"):
                saved = ET.parse(path).getroot()
                for embedded in saved.iter("DAMAGEREDUCTION"):
                    option = embedded.find(f"OPTION[@XMLID='{option_id}']")
                    check(option is not None and option.get("BASECOST") == str(expected),
                          f"Stale embedded Damage Reduction price: {path.name} {option_id}")
                for purchase in saved.findall(".//POWER[@XMLID='DAMAGEREDUCTION']"):
                    if purchase.get("OPTIONID") == option_id:
                        check(float(purchase.get("BASECOST")) == expected,
                              f"Stale saved Damage Reduction price: {path.name}")
    definitions = base.find("CHARACTERISTICS")
    check(definitions is not None, "Missing shared characteristics")
    check(base.find("MAINAPP").get("NCM_COST_MULTIPLIER") == "2", "Maxima must double costs")
    check(base.find("MAINAPP/NCM").get("BASECOST") == "20", "Optional Superheroic maxima must be worth 20 points")
    by_label = {x.get("DISPLAY"): x for x in definitions if x.tag != "REMOVE"}

    checked = 0
    for row in rows(characteristics):
        if len(row) != 5 or row[1] not in IDS:
            continue
        label = row[1]
        item = by_label.get(label)
        check(item is not None and item.tag == IDS[label], f"Wrong identifier for {label}")
        check(item.get("LVLCOST") == row[3].split("/")[0], f"Price differs from Chapter One: {label}")
        check(item.get("LVLVAL") == "1", f"Purchase must grant one point: {label}")
        check(item.get("NCM") == row[4], f"Normal maximum differs: {label}")
        check(item.get("MINVAL") == "0", f"Characteristic allows negative values: {label}")
        if label not in ("DEF", "STA"):
            check(item.get("BASE") == row[2], f"Starting value differs: {label}")
        else:
            check(item.get("BASE") == "0", f"Figured characteristic has an extra fixed base: {label}")
        checked += 1
    check(checked == 7, "Could not read all seven Chapter One characteristics")

    for row in rows(age):
        if row[0] in IDS:
            item = by_label[row[0]]
        elif row[0] in ("Running (hexes)", "Swimming (hexes)", "Leaping (hexes)"):
            item = definitions.find(row[0].split()[0].upper())
        else:
            continue
        for attribute, expected in zip(("NCM", "NCM40", "NCM60", "NCM10"), row[1:]):
            check(item.get(attribute) == expected, f"Age maximum differs: {row[0]} {attribute}")

    for tag, attributes in {
        "CON": {"PDINCREASE": "1", "PDINCREASELEVELS": "5", "STUNINCREASE": "2", "STUNINCREASELEVELS": "1"},
        "DEX": {"OCVINCREASE": "1", "OCVINCREASELEVELS": "3", "DCVINCREASE": "1", "DCVINCREASELEVELS": "3"},
        "EGO": {"PERINCREASE": "1", "PERINCREASELEVELS": "5", "ECVINCREASE": "1", "ECVINCREASELEVELS": "3"},
        "STR": {"LEAPINGINCREASE": "1", "LEAPINGINCREASELEVELS": "5"},
    }.items():
        for attribute, expected in attributes.items():
            check(definitions.find(tag).get(attribute) == expected, f"Missing derivation attribute: {tag} {attribute}")

    removed = {x.text.strip() for x in definitions.findall("REMOVE")}
    check(removed == {"BODY", "INT", "COM", "ED", "SPD", "REC", "END"}, "Obsolete characteristic removals differ")
    for name in ("Heroic", "Superheroic"):
        lineage = chain(f"Phasmonic-{name}.hdt")
        check([x[0] for x in lineage] == ["Phasmonic-Base.hdt", f"Phasmonic-{name}.hdt"], f"Wrong inheritance chain: {name}")
        wrapper = lineage[-1][1]
        overrides = wrapper.find("CHARACTERISTICS")
        check(overrides is None or len(overrides) == 0, f"Wrapper duplicates characteristic rules: {name}")
        if name == "Heroic":
            check(wrapper.find("MAINAPP").get("NCM_COST_MULTIPLIER") == "2", "Heroic maxima must double costs")
            check(wrapper.find("MAINAPP/NCM").get("BASECOST") == "0", "Heroic maxima must be worth zero points")
            expected_options = {x.get("XMLID"): x.get("BASECOST") for x in base.findall("MAINAPP/NCM/OPTION")}
            actual_options = {x.get("XMLID"): x.get("BASECOST") for x in wrapper.findall("MAINAPP/NCM/OPTION")}
            check(expected_options == actual_options, "Heroic age options diverge from shared rules")
    print("PASS: XML, inheritance, Chapter One characteristic prices, normal/age maxima, and derivation attributes.")
    print("PASS: Damage Reduction costs in Chapter Three, shared rules, embedded templates, and saved purchases.")
    print("HeroDesigner application loading and calculations remain untested.")


if __name__ == "__main__":
    try:
        validate()
    except (ValueError, ET.ParseError, OSError, IndexError) as error:
        print(f"FAIL: {error}", file=sys.stderr)
        sys.exit(1)


