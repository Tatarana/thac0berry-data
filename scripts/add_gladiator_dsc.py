#!/usr/bin/env python3
"""Dark Sun: a classe Gladiator (Dark Sun Campaign Setting, Revised) como regra e kits jogáveis.

Fonte: as páginas "Gladiator (DSC)" e "Gladiator Abilities (CGH)" no dump da wiki AD&D 2e
(`../thac0berry-data-mining/dumps/adnd2e_pages_current.xml`). O texto da regra segue a página
do DSC; a tabela de progressão, os dados de vida, o THAC0 e os saves não estão na página:
o grupo Warrior vale (decisão do usuário em 2026-12-06: "Pode implementar").

Decisões:
- uma regra `dsc_ch02_gladiator` (livro DSC, capítulo "Character Classes");
- os 7 kits de Gladiator do CGH deixam de ser escondidos: `allowedClasses: ["Gladiator"]`,
  sem `playable: false`, `hiddenReason` e `note`.

Rodar de novo não muda nada.

Uso:  python scripts/add_gladiator_dsc.py [--dry-run]
"""
import json
import os
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
RULES = os.path.join(ROOT, "data", "rules.json")
KITS = os.path.join(ROOT, "data", "kits.json")

CONTENT = """**Ability Requirements:** Strength 13, Dexterity 12, Constitution 15
**Prime Requisite:** Strength
**Races Allowed:** All

Gladiators are slaves of the city-states or merchant houses, specially trained to participate in brutal physical contests for the enjoyment of the masses. Disciplined in many diverse forms of hand-to-hand combat and skilled in the use of dozens of different weapons, gladiators are among the most dangerous warriors on Athas.

A gladiator character gains levels as per the Paladin/Ranger experience table in the Player's Handbook (Table 14). If he has a Strength score (his prime requisite) of 16 or more, he gains a 10% bonus to the experience points he earns.

Gladiators can be of any alignment. They can use most magical items (including potions, protection scrolls, and most rings) and all forms of enchanted armor, weapons, and shields. Gladiators abide by all warrior restrictions that apply to magical items.

### Gladiator Abilities

* A gladiator is automatically proficient in all weapons. He never receives a nonproficiency penalty for using a weapon, not even one he has never used before.
* A gladiator can specialize in multiple weapons. He may specialize in any number of weapons, provided he has the number of proficiency slots required. He must pay the initial slot to become proficient with the weapon, as well as the additional slots required to specialize in it.
* A gladiator is an expert in unarmed combat. He receives a 4-point bonus to modify all punching and wrestling attack rolls; these can be used as pluses or minuses to the roll. The player may consult the Punching and Wrestling Results Table (Player's Handbook, Table 58) after making the roll, before stating how he wants to use the bonus.
* A gladiator learns to optimize his armor when he reaches 5th level. With every five levels of experience, the gladiator gains a +1 bonus to his Armor Class (+1 at 5th level, +2 at 10th, and so on). This benefit doesn't apply to gladiators who aren't wearing armor. Armor spells and rings of protection don't gain the bonus, but more substantial magical protection, such as bracers and cloaks, do.
* A gladiator attracts followers when he reaches 9th level, in the same manner as fighters. His first unit always consists of other gladiators who have come to study his fighting style and "learn from a true master."

### Complete Gladiator's Handbook

Because of their intensive training, gladiators have no time to devote to expanding other abilities: they may never become multiclassed. A gladiator may take the Tumbling proficiency for 1 slot.

Hit dice, THAC0, saving throws and weapon proficiency slots are those of the warrior group; the Dark Sun Campaign Setting page gives no separate progression table for the class."""

RULE = {
    "id": "dsc_ch02_gladiator",
    "book": "DSC",
    "chapterNumber": 2,
    "chapterTitle": "Character Classes",
    "breadcrumbs": "Dark Sun Campaign Setting > Character Classes > Gladiator",
    "topic": "Gladiator",
    "ruleType": "core_rule",
    "summary": "Gladiators are slaves of the city-states or merchant houses, specially trained to participate in brutal physical contests for the enjoyment of the masses.",
    "content": CONTENT,
    "tables": [],
    "relatedRuleIds": [],
    "relatedSpells": [],
    "relatedMagicItems": [],
    "searchKeywords": ["gladiator", "warrior", "arena", "dark sun", "armor optimization", "unarmed combat", "multiple specialization"],
}

GLADIATOR_KITS = ["arena_champion", "beast_trainer", "gladiatorial_slave", "jazst", "montare", "professional_gladiator", "reaver"]


def main():
    dry = "--dry-run" in sys.argv
    with open(RULES, encoding="utf-8") as f:
        rules = json.load(f)
    with open(KITS, encoding="utf-8") as f:
        kits = json.load(f)
    changed = 0
    if RULE["id"] not in {r["id"] for r in rules}:
        rules.append(RULE)
        changed += 1
        print("+ regra", RULE["id"])
    for kit in kits:
        if kit["id"] in GLADIATOR_KITS and kit["classEligibility"]["allowedClasses"] != ["Gladiator"]:
            kit["classEligibility"]["allowedClasses"] = ["Gladiator"]
            for key in ("playable", "hiddenReason", "note"):
                kit.pop(key, None)
            changed += 1
            print("+ kit", kit["id"])
    if dry or not changed:
        print("(nada gravado)" if dry else "(nada a mudar)")
        return
    for path, data in ((RULES, rules), (KITS, kits)):
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    print(f"{changed} alterações gravadas")


if __name__ == "__main__":
    main()
