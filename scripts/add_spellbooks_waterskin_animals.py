"""Itens comuns que faltavam em mundane_items.json (pedido do usuário, 2026-12-30).

- Waterskin (1 gal.): Arabian Adventures, "Zakharan Miscellaneous Equipment"
  (preço Normal). No PHB só existe o Wineskin.
- Spell book e Traveling spell book, por página: DMG cap. 7 (50 e 100 gp). O
  livro não dá o peso.
- Animals: a tabela do PHB cap. 6, na ordem do livro. As linhas de título
  (Dog, Elephant, Horse) viram prefixo, como em "Saddle, Riding".

Preços lidos de rules.json. Roda de novo sem duplicar.
"""
import json
import re
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
PATH = DATA / "mundane_items.json"
MISC = "Miscellaneous Equipment"
rules = {r["id"]: r for r in json.loads((DATA / "rules.json").read_text(encoding="utf-8"))}
items = json.loads(PATH.read_text(encoding="utf-8"))


def item(id_, name, category, cost, weight=None):
    return {"id": id_, "name": name, "category": category, "cost": cost, "weight": weight}


def insert_after(anchor, new):
    if any(x["id"] == new["id"] for x in items):
        return
    items.insert(next(i for i, x in enumerate(items) if x["id"] == anchor) + 1, new)


zakhara = next(t for t in rules["aa_ch00_equipment_lists"]["tables"] if t["title"] == "Zakharan Miscellaneous Equipment")
row = next(r for r in zakhara["rows"] if r[0] == "Waterskin (1 gal.)")
insert_after("water_clock", item("waterskin", row[0], MISC, row[2], f"{row[4]} lbs."))

text = rules["dmg_ch07_spell_books"]["content"]
page = re.search(r"pay (\d+ gp) per page", text)[1]
travel = re.search(r"cost (\d+ gp) per page", text)[1]
insert_after("soap_per_lb", item("spell_book_page", "Spell book (per page)", MISC, page))
insert_after("spell_book_page", item("spell_book_traveling_page", "Traveling spell book (per page)", MISC, travel))

# Quantas linhas pertencem a cada título da tabela.
groups = {"Dog": 3, "Elephant": 2, "Horse": 5}
prefix, left, animals = "", 0, []
for name, cost in rules["phb_ch06_animals"]["tables"][0]["rows"]:
    if name in groups:
        assert cost == "—", name
        prefix, left = name, groups[name]
        continue
    if left:
        name, left = f"{prefix}, {name}", left - 1
    slug = re.sub(r"[^a-z0-9]+", "_", re.sub(r"\(.*?\)", "", name.lower())).strip("_")
    animals.append(item(f"animal_{slug}", name, "Animals", cost))
last_tack = [x["id"] for x in items if x["category"] == "Tack & Harness"][-1]
for new in reversed(animals):
    insert_after(last_tack, new)

ids = [x["id"] for x in items]
assert len(ids) == len(set(ids))
PATH.write_text(json.dumps(items, ensure_ascii=False, separators=(",", ":")), encoding="utf-8", newline="\n")
print(f"{len(items)} itens, {len(animals)} animais")
