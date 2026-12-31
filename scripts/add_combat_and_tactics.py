#!/usr/bin/env python3
"""Player's Option: Combat & Tactics (POCT), cap. 1: as regras do movimento de
combate (Movement, Combat Actions e Scale), para a opção de campanha
"Player's Option combat movement" da web (2026-12-31).

Texto: ../thac0berry-data-mining/data/rules_combat_and_tactics/ch01_battle_system.json.
As tabelas NÃO vêm de lá: a extração perdeu a primeira linha de cabeçalho e a
última coluna (carga e movimento ficaram deslocados). As daqui foram conferidas
na wiki de origem ("Movement (POCT)", "Combat Actions (POCT)"). Uma correção à
wiki: Força 6-7, Mod., diz 20 (entre 21 e 39); a Tabela 47 do PHB, que esta
resume, começa Moderate em 30.

Idempotente: rodar de novo troca as regras do POCT, no fim do arquivo.

Uso:  python scripts/add_combat_and_tactics.py [--mining CAMINHO] [--dry-run]
      depois: python scripts/build_books.py
"""
import argparse
import json
import os
import re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
RULES = os.path.join(ROOT, "data", "rules.json")
BOOK = "Player's Option: Combat & Tactics"
CHAPTER = "Player's Option Combat System"


def table(title, headers, text):
    rows = [[cell.strip() for cell in line.split("|")] for line in text.strip().splitlines()]
    assert all(len(row) == len(headers) for row in rows), title
    return {"title": title, "headers": headers, "rows": rows}


# Na ordem em que aparecem no texto; None = a lista de ações (vira texto).
TABLES = {
    "poct_ch01_movement": [
        table("Base Movement by Race", ["Character Race", "Movement Rate"], "Human|12\nElf or Half-elf|12\nDwarf|6\nGnome|6\nHalfling|6"),
        table("Encumbrance Breakpoints", ["Character Strength", "Light", "Moderate", "Heavy", "Severe"], """
3|6|7|8|10
4-5|11|14|17|20
6-7|21|30|39|47
8-9|36|51|66|81
10-11|41|59|77|97
12-13|46|70|94|118
14-15|56|86|116|146
16|71|101|131|161
17|86|122|158|194
18|111|150|189|228
18/01|136|175|214|253
18/51|161|200|239|278
18/76|186|225|264|303
18/91|236|275|314|353
18/00|336|375|414|453"""),
        table("Combat Movement by Encumbrance", ["Base Move", "None", "Light", "Moderate", "Heavy", "Severe"], """
1|1|1|1|1|1
2|2|2|1|1|1
3|3|2|2|1|1
4|4|3|2|1|1
5|5|4|3|1|1
6|6|4|3|2|1
7|7|5|4|2|1
8|8|6|4|2|1
9|9|7|5|2|1
10|10|7|5|3|1
11|11|8|6|3|1
12|12|9|6|3|1
13|13|10|7|3|1
14|14|11|7|4|1
15|15|12|8|4|1
16|16|12|8|4|1
17|17|13|9|4|1
18|18|14|9|5|1"""),
    ],
    "poct_ch01_combat_actions": [
        None,
        table("Spell Action Phases", ["Casting Time", "Phase"], "1-3|Fast\n4-6|Average\n7-9|Slow\n1 round or more|Very Slow"),
        table("Magical Item Action Phases", ["Item", "Phase"], "Potion|Average\nScroll|Very Slow\nRod, Staff, or Wand|Fast\nMiscellaneous Magical Item|Average"),
    ],
    "poct_ch01_scale": [],
}
ACTIONS = ["Attack", "Cast a Spell", "Charge", "Cover", "Fire/Throw Missiles", "Guard", "Move", "Parry", "Run", "Sprint", "Unarmed Combat", "Use a Magical Item", "Withdraw"]
SUMMARIES = {
    "poct_ch01_movement": "Combat movement in squares: base movement by race, adjusted for Strength and Dexterity, then for encumbrance.",
    "poct_ch01_combat_actions": "What a character can do in a combat round, and how far each action lets the character move.",
    "poct_ch01_scale": "Melee scale (5-foot squares) and missile scale (5-yard squares) on the battle map.",
}


def clean(text, refs):
    """Texto da wiki → markdown das regras; `refs` entra no lugar de cada [TABLE_REF: Table]."""
    pending = list(refs)
    text = re.sub(r"\[TABLE_REF: Table\]", lambda _: pending.pop(0), text)
    assert not pending, "sobrou tabela sem lugar no texto"
    text = re.sub(r"\{\{frac\|1\|1\|2\}\}", "1½", text)
    text = text.replace("31/2", "3½").replace("the apropriate", "the appropriate").replace("the the", "the").replace("Base Phase.\\", "Base Phase.")
    text = re.sub(r"^(\{\{Navbox.*|Category:.*|\{\{clear\}\}|thumb\|.*)$", "", text, flags=re.M)
    text = re.sub(r"^===\s*(.+?)\s*===\s*$", r"\n### \1\n", text, flags=re.M)
    text = re.sub(r"^==\s*(.+?)\s*==\s*$", r"\n## \1\n", text, flags=re.M)
    # No original, "Encumbrance" é um subtítulo como "Strength" (a marca se perdeu).
    text = re.sub(r"^Encumbrance$", "## Encumbrance", text, flags=re.M)
    text = re.sub(r"^\* ", "- ", text, flags=re.M)
    return re.sub(r"\n{3,}", "\n\n", text).strip()


def convert(record):
    tables = TABLES[record["id"]]
    refs = ["\n".join(f"- {a}" for a in ACTIONS) if t is None else f"[TABLE_REF: {t['title']}]" for t in tables]
    topic = record["topic"]
    return {
        "id": record["id"],
        "book": "POCT",
        "chapterNumber": 1,
        "chapterTitle": CHAPTER,
        "breadcrumbs": f"{BOOK} > Chapter 1: {CHAPTER} > {topic}",
        "topic": topic,
        "ruleType": "optional_rule",
        "summary": SUMMARIES[record["id"]],
        "content": clean(record["content"], refs),
        "tables": [{"tableNumber": "", **t} for t in tables if t],
        "relatedRuleIds": [i for i in TABLES if i != record["id"]] + ["phb_ch06_encumbrance"],
        "relatedSpells": [],
        "relatedMagicItems": [],
        "searchKeywords": record["searchKeywords"] + ["player's option", "combat & tactics"],
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mining", default=os.path.join(ROOT, "..", "thac0berry-data-mining", "data"))
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    with open(os.path.join(args.mining, "rules_combat_and_tactics", "ch01_battle_system.json"), encoding="utf-8") as f:
        source = {r["id"]: r for r in json.load(f)}
    with open(RULES, encoding="utf-8") as f:
        rules = json.load(f)
    added = [convert(source[i]) for i in TABLES]
    leaks = [r["id"] for r in added if re.search(r"\[\[|\]\]|\{\{|\}\}|<[a-zA-Z/][^>]*>|&[a-z]+;|thumb\||^=", r["content"], re.M)]
    if leaks:
        raise SystemExit(f"markup de wiki sobrou em: {leaks}")
    result = [r for r in rules if r["book"] != "POCT"] + added
    print(f"{len(added)} regras do POCT (antes {len(rules)}, depois {len(result)})")
    if args.dry_run:
        return
    with open(RULES, "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(result, indent=2, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
