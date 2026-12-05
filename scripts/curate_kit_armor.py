#!/usr/bin/env python3
"""Grava em data/kits.json as armaduras de cada kit (`mechanics.armor.picks`).

A curadoria, lida kit a kit do texto de equipamento, fica em
`scripts/kit_armor_picks.json` (por id do kit; nomes de data/armor.json):
  body, shields, helms  o que o kit deixa ter na criação (null = regra da classe; [] = nada)
  required              o kit manda comprar (uma das listadas, quando são do mesmo tipo)
  recommended           o kit sugere ou o personagem começa com elas
  discouraged           o kit desaconselha, sem proibir

Uso:  python scripts/curate_kit_armor.py [--dry-run]
"""
import json
import os
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
KITS = os.path.join(ROOT, "data", "kits.json")
ARMOR = os.path.join(ROOT, "data", "armor.json")
CURATION = os.path.join(ROOT, "scripts", "kit_armor_picks.json")
FIELDS = ["body", "shields", "helms", "required", "recommended", "discouraged"]


def read(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def main():
    curation = read(CURATION)
    armor = read(ARMOR)
    names = {a["name"] for a in (armor if isinstance(armor, list) else next(v for v in armor.values() if isinstance(v, list)))}
    raw = open(KITS, encoding="utf-8", newline="").read()
    kits = json.loads(raw)
    rows = kits if isinstance(kits, list) else next(v for v in kits.values() if isinstance(v, list))
    by_id = {k["id"]: k for k in rows}
    problems = [f"kit desconhecido: {i}" for i in curation if i not in by_id]
    for kit_id, entry in curation.items():
        for field in FIELDS:
            problems += [f"{kit_id}.{field}: armadura desconhecida {n!r}" for n in entry[field] or [] if n not in names]
    if problems:
        sys.exit("\n".join(problems))
    for kit_id, entry in curation.items():
        by_id[kit_id]["mechanics"]["armor"]["picks"] = {f: entry[f] for f in FIELDS}
    print(f"{len(curation)} kits")
    if "--dry-run" in sys.argv:
        return
    indent = len(raw.split("\n")[1]) - len(raw.split("\n")[1].lstrip(" "))
    text = json.dumps(kits, ensure_ascii=False, indent=indent or None) + ("\n" if raw.endswith("\n") else "")
    with open(KITS, "w", encoding="utf-8", newline="\r\n" if "\r\n" in raw else "\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
