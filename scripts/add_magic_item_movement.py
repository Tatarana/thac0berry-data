#!/usr/bin/env python3
"""Efeito dos itens mágicos no movimento de quem os usa (`movement`), 2026-12-31.

Pedido do usuário: as Boots of Striding and Springing dão "a base movement rate of 12" e a ficha
não contava. Curadoria lida do texto de cada item (busca por movement/speed/MV/encumbrance em
todos os magic_*.json). Entra só o que muda o andar do próprio personagem; ficam de fora voo, nado,
montarias, veículos, criaturas invocadas, efeitos em outros alvos e poções.

    base              movimento base que o item dá (vale o maior entre ele e o do personagem)
    bonus             soma ou desconto fixo
    multiplier        multiplica o movimento; multiplierForTwo: com dois do mesmo item
    slowedOverPounds  perde 1 a cada 10 lb acima disto (corpo + equipamento)
    maxLoad           só vale até esta carga
    when              só vale nesta situação: a ficha explica, mas não aplica sozinha
    note              ressalva do livro que a ficha não confere

Idempotente; `--dry-run` só mostra o que mudaria.
"""
import glob
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

SPEED_REST = "An hour of rest for every hour of continuous fast movement, up to eight hours."
MOVEMENT = {
    "boots_of_striding_and_springing": {"base": 12, "note": "Up to 12 hours per day; then the boots need 12 hours to recharge."},
    "boots_of_speed": {"base": 24, "slowedOverPounds": 200, "note": SPEED_REST},
    "boots_of_speed_1991_card_set": {"base": 24, "slowedOverPounds": 200, "note": SPEED_REST},
    "boots_of_stomping": {"base": 24, "slowedOverPounds": 200, "note": "Work as boots of speed, but the footsteps can be heard up to 120 feet away. " + SPEED_REST},
    "sandals_of_speed": {"base": 18, "note": "Up to 16 hours a day."},
    "skates_of_the_roller_hoopers": {"base": 24},
    "amulet_of_cheetah_speed": {"bonus": 2, "maxLoad": "light", "note": "Only in non-bulky armor or none. Once per day, a run at 45 for three rounds."},
    # O item é do D&D básico, em pés por turno: 120' por turno = 12, então 30' = 3.
    "glass_slippers": {"bonus": -3, "note": "The book says 30 feet per turn, on a scale where 12 is 120 feet per turn."},
    "anklet_of_hobbling": {"multiplier": 0.6667, "multiplierForTwo": 0.3333},
    "slippers_of_slowness": {"multiplier": 0.5, "note": "Works as a slow spell while worn."},
    # Só numa situação: explicados, não aplicados.
    "armor_of_haste": {"multiplier": 2, "when": "for 1 turn, once per day, on command"},
    "shield_of_haste": {"multiplier": 2, "when": "for 1 turn, once per day, on command"},
    "weapon_of_speeding": {"multiplier": 2, "when": "for 1 turn, on command"},
    "pronghorn_cap": {"base": 24, "when": "for up to 1 hour, once per day"},
    "cheetah_cloak_of_amedio": {"base": 45, "when": "sprinting for three rounds, once every three turns"},
    "shoe_of_fharlanghn": {"base": 18, "when": "when running, only for a worshiper of Fharlanghn"},
    "stone_of_weight": {"multiplier": 0.5, "when": "in combat or pursuit"},
    "stone_of_weight_1991_card_set": {"multiplier": 0.5, "when": "in combat or pursuit"},
    "tomorast_s_hand": {"bonus": -3, "when": "while both hands are clasped in defense"},
    "boots_of_pinching": {"bonus": -1, "when": "for each turn of tracking, cumulative, until the boots are removed"},
}


def main():
    dry = "--dry-run" in sys.argv
    pending, changed = dict(MOVEMENT), 0
    for name in sorted(glob.glob(str(ROOT / "data" / "magic_*.json"))):
        text = open(name, encoding="utf-8").read()
        items = json.loads(text)
        separators = next((s for s in ((",", ":"), (", ", ": ")) if json.dumps(items, ensure_ascii=False, separators=s) == text.rstrip("\n")), None)
        touched = 0
        for item in items:
            effect = pending.pop(item["id"], None)
            if effect and item.get("movement") != effect:
                item["movement"] = effect
                touched += 1
        if touched and not separators:
            sys.exit(f"{name}: formato inesperado; nada gravado neste arquivo")
        if touched and not dry:
            with open(name, "w", encoding="utf-8", newline="\n") as f:
                f.write(json.dumps(items, ensure_ascii=False, separators=separators) + text[len(text.rstrip("\n")):])
        changed += touched
    if pending:
        sys.exit(f"ids não encontrados: {sorted(pending)}")
    print(f"{len(MOVEMENT)} itens na curadoria; {changed} alterados{' (dry-run)' if dry else ''}")


if __name__ == "__main__":
    main()
