#!/usr/bin/env python3
"""Kits do "Demihumans of the Realms" (Forgotten Realms) com o livro errado (2026-11-28).

A mineração marcou como "The Complete Fighter's/Thief's/Wizard's Handbook" os kits cuja
página traz o quadro "{{Navbox Demihumans of the Realms}}" (Orcslayer, Zurchin, Tunnelrat -
Faerûn, Forester...). Decisão do usuário (2026-11-28):

- `sourceBook` = "Demihumans of the Realms" e `setting` = "Forgotten Realms";
- o Forester desse livro (id `forester`) vira "Forester - Faerûn", no padrão dos irmãos
  ("Giant Killer - Faerûn", "Scout - Faerûn"). O "Forester" do Complete Fighter's Handbook
  (`forester_the_complete`) fica com o nome, e as fichas que o gravaram não mudam (a ficha
  guarda o kit pelo nome).

O livro é achado pelo texto da página (`description.rawWikitext`), não por uma lista de ids.
Idempotente. Uso: python scripts/fix_demihumans_of_the_realms_kits.py [--dry-run]
"""
import argparse
import json
import os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
KITS = os.path.join(ROOT, "data", "kits.json")
NAVBOX = "{{Navbox Demihumans of the Realms}}"
BOOK = "Demihumans of the Realms"
SETTING = "Forgotten Realms"
RENAME = {"forester": "Forester - Faerûn"}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    kits = json.load(open(KITS, encoding="utf-8"))
    changed = 0
    found = 0
    for kit in kits:
        if NAVBOX not in ((kit.get("description") or {}).get("rawWikitext") or ""):
            continue
        found += 1
        before = (kit.get("sourceBook"), kit.get("setting"), kit["name"])
        kit["sourceBook"] = BOOK
        kit["setting"] = SETTING
        if kit["id"] in RENAME:
            kit["name"] = RENAME[kit["id"]]
        if before != (kit["sourceBook"], kit["setting"], kit["name"]):
            changed += 1
    missing = [i for i in RENAME if not any(k["id"] == i and k["name"] == RENAME[i] for k in kits)]
    if missing:
        raise SystemExit(f"kits a renomear não achados: {missing}")
    names = [k["name"].lower() for k in kits]
    dup = sorted({n for n in names if names.count(n) > 1})
    if dup:
        raise SystemExit(f"nomes de kit repetidos (a ficha guarda o kit pelo nome): {dup}")

    print(f"{found} kits do {BOOK}; {changed} alterados")
    if args.dry_run:
        print("(nada gravado)")
        return
    with open(KITS, "w", encoding="utf-8", newline="\n") as f:
        json.dump(kits, f, ensure_ascii=False, indent=2)
        f.write("\n")


if __name__ == "__main__":
    main()
