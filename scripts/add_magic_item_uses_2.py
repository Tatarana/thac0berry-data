#!/usr/bin/env python3
"""Funções ativáveis (`power.uses`) dos itens mágicos fora do DMG, por lotes (2026-11-28).

Continuação de add_magic_item_uses.py (DMG, escrito à mão em Python). Aqui são milhares de
itens, então a curadoria fica em JSON: `scripts/magic_item_uses.json`, com uma entrada por item
lida do texto (Encyclopedia Magica, cenários, revistas):

    {"<id do item>": [{"name", "spell": [nome exato, "Priest"|"Wizard"] | null,
                       "chargeCost", "perDay", "effect"}]}

Mesmas regras do DMG: só funções ativadas (magias, palavras de comando, invocações,
detecções, cura); efeitos de golpe de arma, bônus passivos e itens sem função ficam de fora (o
item não recebe `power.uses`). A lista de cada lote e os itens deixados de fora, com o motivo,
ficam em `docs/usos-de-itens-magicos.md`.

Lote 1 (2026-11-28): Rods/Staves/Wands. Lote 2 (2026-11-28): anéis. Lotes 3–6:
Miscellaneous, em ordem alfabética. Lote 7: armas, armaduras e escudos. Um item com `power.spell`
antigo cujo efeito é passivo entra com `[]` (nenhuma função), para a folha não o puxar.

Confere cada magia contra a base (nome exato, na classe indicada) e para se alguma não
existir; para também se um id não existir. Não sobrescreve os itens do DMG (que são de
add_magic_item_uses.py). Idempotente; `--dry-run` só mostra o que mudaria.
"""
import glob
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from add_magic_item_uses import USES as DMG_USES, snake, spell_names  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
CURATION = ROOT / "scripts" / "magic_item_uses.json"


def main():
    dry = "--dry-run" in sys.argv
    names = spell_names()
    curation = json.load(open(CURATION, encoding="utf-8"))
    clash = sorted(set(curation) & set(DMG_USES))
    if clash:
        sys.exit(f"itens que já são do add_magic_item_uses.py (DMG): {clash}")

    resolved, missing = {}, []
    for item, uses in curation.items():
        out = []
        for u in uses:
            u = dict(u)
            if u.get("spell"):
                spell, cls = u["spell"]
                found = names.get(cls, {}).get(spell.lower())
                if not found:
                    missing.append(f"{item}: {spell} ({cls})")
                    continue
                u["spell"] = {"id": snake(found), "name": found, "class": cls}
            else:
                u["spell"] = None
            out.append({k: u.get(k) for k in ("name", "spell", "chargeCost", "perDay", "effect")})
        resolved[item] = out
    if missing:
        sys.exit("Magias que não existem na base:\n  " + "\n  ".join(missing))

    files, tight = {}, {}
    for f in sorted(glob.glob(str(ROOT / "data" / "magic_*.json"))):
        text = open(f, encoding="utf-8").read()
        files[Path(f)] = json.loads(text)
        # Os arquivos estão em dois formatos compactos ("a":1,"b" ou "a": 1, "b"); mantém o de cada um.
        tight[Path(f)] = '","' in text[:2000]
    by_id = {it["id"]: (path, it) for path, items in files.items() for it in items}
    unknown = sorted(i for i in resolved if i not in by_id)
    if unknown:
        sys.exit(f"ids não encontrados: {unknown}")

    changed, n = set(), 0
    for item_id, uses in resolved.items():
        path, it = by_id[item_id]
        power = it.get("power") or {"name": None, "chargeBased": True, "maxCharges": None, "spell": None}
        if power.get("uses") == uses:
            continue
        power["uses"] = uses
        it["power"] = power
        changed.add(path)
        n += 1
    print(f"{len(resolved)} itens na curadoria; {n} alterados em {len(changed)} arquivo(s)")
    if dry:
        print("(dry-run: nada gravado)")
        return
    for path in changed:
        # Mesmo formato compacto do arquivo (como add_magic_item_uses.py).
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps(files[path], ensure_ascii=False, separators=(",", ":")))


if __name__ == "__main__":
    main()
