#!/usr/bin/env python3
"""Gera data/books.json: a lista de livros das regras, com cenário e ordem.

Por quê (2026-10-08, Table Grimoire da web, decisão 6 do usuário): a lista de
livros estava fixa no código (web `bookOrder`, iPad
`RulesCompendiumView.bookOrder`), e nada dizia a qual cenário de campanha cada
livro pertence. Um livro de cenário novo no rules.json (ex.: `RL`, Ravenloft)
não apareceria em lugar nenhum sem mudar código.

Fonte: o título vem do `breadcrumbs` das regras (o trecho antes do primeiro
" > "); a ordem e o cenário, da tabela BOOKS abaixo (escolhas explícitas).
Todo livro do rules.json precisa estar em BOOKS (senão o script para), e todo
livro de BOOKS precisa existir no rules.json.

Cenário: "Core" para os livros gerais; senão o mesmo nome que magias, itens
mágicos e monstros já usam ("Dark Sun", "Ravenloft", "Forgotten Realms"…).

Uso:  python scripts/build_books.py [--dry-run]
"""
import json
import os
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
RULES = os.path.join(ROOT, "data", "rules.json")
OUT = os.path.join(ROOT, "data", "books.json")

# Ordem do Rules Compendium do iPad; livro novo de cenário entra aqui (GT4).
BOOKS = [
    ("PHB", "Core"),
    ("DMG", "Core"),
    ("CPrH", "Core"),
    ("CFH", "Core"),
    ("CPaH", "Core"),
    ("CRH", "Core"),
    ("CBarbH", "Core"),
    ("CBH", "Core"),
    ("CNH", "Core"),
    ("CTH", "Core"),
    ("CPsiH", "Core"),
    # 2026-11-16: livros "Complete" e Tome of Magic minerados (scripts/add_mined_rulebooks.py).
    ("CWH", "Core"),
    ("CBN", "Core"),
    ("TOM", "Core"),
    ("CBE", "Core"),
    # 2026-12-31: Player's Option: Combat & Tactics, só o movimento (scripts/add_combat_and_tactics.py).
    ("POCT", "Core"),
    ("DSC", "Dark Sun"),
    ("DK", "Dark Sun"),
    ("WatW", "Dark Sun"),
    # GT4b (2026-10-12): Thri-Kreen of Athas, pelas páginas da wiki (scripts/add_thri_kreen.py).
    ("TKA", "Dark Sun"),
    # GT4b (2026-10-10): Domains of Dread, pelas páginas da wiki (scripts/add_ravenloft_dod.py).
    ("DoD", "Ravenloft"),
    # GT4b (2026-10-12): Planescape, pelas páginas da wiki (scripts/add_planescape.py).
    ("PCS", "Planescape"),
    ("PWH", "Planescape"),
    ("TIP", "Planescape"),
    # GT4b (2026-10-12): Forgotten Realms, pelas páginas da wiki (scripts/add_forgotten_realms.py).
    ("SofS", "Forgotten Realms"),
    ("FA", "Forgotten Realms"),
    ("PP", "Forgotten Realms"),
    # GT4b (2026-10-12): Dragonlance, pelas páginas da wiki (scripts/add_dragonlance.py).
    ("TotL", "Dragonlance"),
    # GT4b (2026-10-12): Council of Wyrms, pelas páginas da wiki (scripts/add_council_of_wyrms.py).
    ("CWS", "Council of Wyrms"),
    # GT4b (2026-10-12): Al-Qadim, pelas páginas da wiki (scripts/add_al_qadim.py).
    ("AA", "Al-Qadim"),
    ("CShaH", "Al-Qadim"),
    # 2026-12-31: material HomeBrew da mesa, a classe Psi Warrior (scripts/add_psi_warrior.py).
    ("HB", "HomeBrew"),
]


def main():
    dry = "--dry-run" in sys.argv
    with open(RULES, encoding="utf-8") as f:
        rules = json.load(f)
    titles = {}
    for rule in rules:
        titles.setdefault(rule["book"], rule["breadcrumbs"].split(" > ")[0].strip())
    codes = [code for code, _ in BOOKS]
    missing = sorted(set(titles) - set(codes))
    unused = [code for code in codes if code not in titles]
    if missing or unused:
        raise SystemExit(f"livros fora de BOOKS: {missing}; em BOOKS sem regras: {unused}")
    books = [{"id": code, "title": titles[code], "setting": setting, "order": i + 1} for i, (code, setting) in enumerate(BOOKS)]
    for book in books:
        print(f"{book['order']:>2} {book['id']:<7} {book['setting']:<9} {book['title']}")
    if dry:
        print("(dry-run: nada gravado)")
        return
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(books, indent=2, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
