# Funções ativáveis dos itens mágicos (`power.uses`) fora do DMG

Curadoria em `scripts/magic_item_uses.json`, aplicada por `scripts/add_magic_item_uses_2.py` (o DMG
fica em `add_magic_item_uses.py`). Cada item foi lido do texto; regras no docstring do script.

Convenções: `chargeCost` 0 = grátis, null = sem cargas ou o texto não diz; `perDay` só para limite
diário (semana, mês etc. vão no `effect`); magia invertida aponta para a normal com "(reverse)" no
`effect` (como no DMG: Cause Serious Wounds → Cure Serious Wounds).

## Lote 1: Rods/Staves/Wands (2026-11-28)

314 itens sem `power.uses`: 260 com funções (839 no total), 54 de fora.
Leitura dividida entre subagentes e revisada; correções da revisão: as magias "Cause ..." e "Harm"
(que a base só tem como magia de mago) viraram a magia de sacerdote invertida; o Rod of Beguiling
(carta de 1991) diz "2 ft" e ficou com os 20 ft do DMG.

### De fora (sem função ativável)

| Item | Motivo |
|---|---|
| Capacitor Staff | weapon strike only (stored charge adds 2d4 to next hit) |
| Centeotl's Staff | weapon strike only |
| Delmaria's Staff of Withering | weapon strike only (charges spent on hit) |
| Delmaria's Staff of Withering | weapon strike only (charges spent on hit) |
| Dionysus's Staff | weapon strike only (touch causes confusion) |
| Fraz-Urb-Iuu's Staff | refers to base items rod of beguiling, rod of rulership, staff of command |
| Gaff of Gaffes | curse that just happens |
| Idun's Staff | weapon strike only |
| Ixtlilton's Staff | weapon strike only |
| K'uei Hsing's Staff | refers to base item rod of cancellation (plus staff +3) |
| K'ung Fu-tzu's Staff | weapon strike only |
| Kuan Yin's Quarterstaff | weapon only (stunning damage) |
| Lao Tzu's Staff | weapon strike only |
| Meriadar's Quarterstaff | weapon strike only (symbol of persuasion on goblinoids struck) |
| Monadic Deva Rod | weapon strike only (rod of smiting); usable only by its monadic deva |
| Monkey's Staff | passive save and spell-roll bonuses |
| O-Kuni-Nushi's Staff | weapon strike only |
| Panzuriel's Quarterstaff | weapon strike only (extra electrical damage) |
| Quirks of Magical Rods | rules table, not an item |
| Ranike Rod | weapon strike only (smoke cloud on hit vs insects) |
| Rod of Blind Walking | passive |
| Rod of Dominion | passive morale bonus when displayed on tour |
| Rod of Electrification | weapon strike only |
| Rod of Health | refers to base item staff of healing (functions not named) |
| Rod of Indestructibility | passive; unbreakable rod, no activated power |
| Rod of Parrying | weapon / parrying AC bonus only |
| Rod of Rastinon | plot device for the alchemist's apparatus; no activatable power |
| Rod of Singing | curse that just happens |
| Rod of Smiting | weapon strike only |
| Rod of Smiting | weapon strike only |
| Rod of Smiting | weapon strike only |
| Rod of Teeth | refers to base item rod of absorption; spell drain is a weapon strike |
| Rod of Victory | passive mass-combat bonus |
| Rod of Weaponry | weapon only (splits into weapons) |
| Shang-ti's Staff | refers to base item staff of thunder and lightning |
| Silver Rod | passive ioun stone save bonus |
| Staff of Air and Water | passive water breathing |
| Staff of Battle | weapon only (extra attacks, thrown double damage) |
| Staff of Commanding | refers to base items rings of animal, human and plant control |
| Staff of Curing II | weapon strike only (slays porcine creatures) |
| Staff of Disjoining | weapon strike only (feeblemind / disjoin on a hit) |
| Staff of Osiris | passive (+3 weapon, blocks one melee attack per round) |
| Staff of Raket | psionic PSP receptacle; no activatable item power |
| Staff of Shock | weapon strike only (electrical damage on contact) |
| Staff of Striking | weapon strike only |
| Staff of Striking | weapon strike only |
| Staff of Striking (Local 531) | joke cursed item; no activatable power |
| Staff of Stunning | weapon strike only |
| Staff of Withering | weapon strike only (charges spent on a hit) |
| Staff of Withering | weapon strike only (charges spent on a hit) |
| Staff of the Druids | passive (extra spell per level, 1 charge per day) |
| Thoth's Staff | refers to base items (staves of command, curing, magi, striking, power); avatar only |
| Wand of Continual Light | permanent continual light on the wand; nothing to activate |
| Wand of Death | Orcus's touch-death effect; no activated function |

### Dúvidas registradas na leitura

Ficaram como escrito; vale conferir se aparecerem em jogo.

| Item | Dúvida |
|---|---|
| Anything Wand | Text mentions 'three other special uses' but describes only the duplicate-a-wand function. |
| Aric's Staff of Power | Text says 'darkness 5' radius'; mapped to Darkness, 15' Radius (staff of power base). Shield 5' radius mapped to Shield. |
| Aric's Staff of Power | Same as main entry: darkness 5' radius mapped to Darkness, 15' Radius. |
| Asmodeus's Ruby Rod | Rod of absorption function left out (base item, not described). Cause Serious Wounds/Cause Critical Wounds/Harm exist only in the Wizard list. |
| Blackstaff | Cause critical wounds and Harm only exist in the Wizard list, though these are priest powers. Death touch left without spell (Priest 'Death Touch' exists but text does not call it the spell). |
| Blackstick Rod | Each function has its own 2 charges; undead rulership use/cost not described. |
| Dalamar's Wand of Lightning | 7 charges stated but cost per bolt not given (DMG wand of lightning is 1). |
| Extendable Hand of Enjoyment | Continuous tool effect rather than a discrete power; kept as one function. |
| Geb's Quarterstaff | Open-ended 'any earth magic' power; only transmute rock to mud named. |
| Jizo | Spell list has only 'Protection from Undead, 5' Radius'; item is 15' radius so spell left null. |
| Karelia's Wand of Illusion | Charge cost not given in text (DMG wand of illusion is 1 per use). |
| Karelia's Wand of Illusion | Charge cost not given in text. |
| Ky Trencha Ukang | Staff is currently split into 5 scroll reels; powers only if reformed. Fire enchantment and polymorph other have no stated limit. |
| Malice's Rod of Reincarnation | Reincarnate-on-hit (2 uses only, save negates) left out as a weapon-strike effect; resurrection charge cost per rod of resurrection not given in text |
| Malice's Rod of Reincarnation | Same as non-card version: reincarnate-on-hit (2 uses) left out as strike effect |
| Meriadar's Wand of Size Alteration | Text only mentions reducing; no charges stated |
| Mirynda's Wand of Polymorphing | Charge cost not stated (base wand of polymorphing uses 1 per use) |
| Mirynda's Wand of Polymorphing | Charge cost not stated (base wand of polymorphing uses 1 per use) |
| Nabil's Wand of Magic Missiles | Charge cost not stated (base wand: 1 charge per missile) |
| Nabil's Wand of Magic Missiles | Charge cost not stated (base wand: 1 charge per missile) |
| Odin's Rune Wand | Rulership/summon/stored spells have no frequency or charges in text; antimagic shell is always-on and death-on-handling is a curse, both left out |
| Osmal's Staff of the Woodlands | Staff of the woodlands +2 base powers not named in text, omitted; this version says 3d8 per bolt, card set says 5d8 |
| Osmal's Staff of the Woodlands | Staff of the woodlands +2 base powers not named in text, omitted; 5d8 here vs 3d8 in other version |
| Phandore's Wand of Fire | Also has all wand of fire functions, but text does not name them, so omitted |
| Phandore's Wand of Fire | Also has all wand of fire functions, but text does not name them, so omitted |
| Pharaoh's Ruling Staff | Each power has its own pool of 5 charges; chargeCost 1 assumed per use |
| Ranike | Also has ranike rod's strike power (left out as weapon-strike) |
| Rod of Absorption | Absorption is semi-passive; costs are spell levels, not charges |
| Rod of Beguiling | Text says 2-foot radius; DMG rod of beguiling is 20 ft – likely a typo Card says 2 ft; corrected to the DMG 20 ft. |
| Rod of Elemental Fire | Random table effect, usable only by Lord Soth; no frequency given |
| Rod of Expeditious Transport | Mount variants split by charge cost; shadow walk only on 1 in 10 rods. |
| Rod of Glyph Creation | Cost varies 1–3 by glyph, so chargeCost null. |
| Rod of Health | Has all powers of a staff of healing, no charges, once a day per creature; could be filled from the staff. |
| Rod of Justice | Hold by touch is close to a weapon-strike effect; kept since it is a command spell. |
| Rod of Leaders | Paralyze touch via mace; one-shot that drains the rod, kept as activated. |
| Rod of Many Things | Shape-forming command; marginal for a spell sheet. |
| Rod of Melting | Charge cost variable (ego/bonus), chargeCost null. |
| Rod of Orbs | Automatic gaze immunity (1 charge/attack) left out as passive; true seeing class Priest per text. |
| Rod of Seven Parts | Lightning bolt damage not stated beyond '20 HD'. |
| Rod of Seven Parts II | Minor powers per segment; major powers need N parts joined. Fly 'at will' chargeCost 0 though item has no charges. |
| Runestick Wand | Generic stored-spell function; spells chosen at creation. |
| Rust Wand | Metal to Rust exists in wizard list; wu jen item. |
| Scant Wand of Storms | Second table lists 'charges drained' 3–5 per effect, apparently on severe weather; costs used are the first list. |
| Shadowstaff | Unlimited charges; uses limited per day, chargeCost null. |
| Shou Hsing's Walking Stick | 'mice per day' read as twice per day; staff of withering (base item) not expanded. |
| Skull-Staff of Hepmonaland | Fear power implied to use charges but cost not given. |
| Snake Staff | Command after a hit; borderline weapon-strike effect. |
| Snake Staff II | Optional DM charges (+1 snake attack per charge, cure transfer) left out. |
| Staff of Aquatic Wizardry | No 'Summon Water Elemental' spell in lists; Dust taken as wizard 'Dust'. |
| Staff of Caracanomnos | No plain 'Curse' or 'Darkness' in lists ('Darkness, 15' Radius' differs: 10 yd radius). |
| Staff of Disjoining | Both powers need a hit with the staff (1 charge feeblemind, 2+ charges disjoin); left as none per weapon-strike rule. |
| Staff of Flames | Sunfire mapped to 'Sunfire (At'ar's Fire)', Sun stones to 'Sun Stone'; Conjure Fire Elemental exists only in priest list. |
| Staff of Glyphs | Charge cost depends on the preset glyph (1, 2 or 3 in the example). |
| Staff of Harming | Cause spells exist only in the wizard list (text says reversed priest spells); legacy maxCharges 2 conflicts with 4-charge power. |
| Staff of Hornwood | Charge cost of the antipathy area is not given (only melee hits drain charges). |
| Staff of Magius | Hidden powers occur randomly and must be mastered; 1-charge 'strike at double damage' left out as weapon strike. |
| Staff of Mishakal | Teleport (15) and deflect dragon breath (10) are flat costs, not per level. |
| Staff of Power | Retributive strike kept without numbers (text points to staff of the magi). |
| Staff of Scrivening | Text says copy drains two charges but also one per round over 4 rounds. Automatic glyph/symbol protection (6 charges) left out. |
| Staff of Silence | Deafness ward charge cost not stated. |
| Staff of Slinging | Activated ranged attack; could also be read as a weapon effect. |
| Staff of Wizardry | also has all staff of power functions, which the text does not list; charge costs not given in this text |
| Staff of an Element | Functions depend on the staff type rolled; labels carry the element. Elemental-plane powers left out (passive). |
| Staff of the Druids | Daily charge for extra spells could be shown as a use; treated as passive. |
| Staff of the Elements: Air | Named Air but text lists fire powers (Fire variant lists air powers); followed the text. Last two powers have no frequency. |
| Staff of the Fates | Int cost for reincarnation/sending/truename/geas missing in text; truename not in spell lists. |
| Staff of the Necromancer | 'Enfeeble' mapped to the list's Enfeeble (could mean Ray of Enfeeblement) |
| Staff of the Ninja | left out blade extension, once/day envenomed blade (strike effect), water walking (passive) |
| Staff of the Priest Kings | charge cost of basic functions not given (200 charges); variant functions only on some staves; '2d4' etc. read as number of uses |
| Staff of the Sands | text 'desert first' read as Desert Fist; conjure earth elemental mapped to wizard Conjure Elemental (Priest list has Conjure Earth Elemental); Create Shade picked as Al-Qadim version |
| Staff of the Sea | conjure water elemental mapped to wizard Conjure Elemental (Priest list has Conjure Water Elemental) |
| Staff of the Seven Seas | clerical staff but Airy Water exists only in wizard list; legacy maxCharges 1 looks wrong |
| Staff of the White Well | greater powers: once per month, only one of the eight, regained by Moonwell recharge |
| Staff of the Winds | text says 'flame mages' get the 1-charge discount, read as wind mages (typo); Living Jambiya not in lists (Flying Jambiya exists); conjure air elemental mapped to wizard Conjure Elemental |
| The Rod of Seven Parts | artifact with segment-dependent powers; class for true seeing/control winds is a guess; major/resonant uses have 5% chance to scatter the Rod |
| Thithion's Wand of Fire | charge costs taken from the DMG wand of fire (text only names the functions) |
| Titania's Wand | also works as staff of power and gem of brilliance (functions not listed); avatar item |
| Tithion's Wand of Fire | charge costs taken from the DMG wand of fire (text only names the functions) |
| Wand of Arc Lighting | also has the normal wand of lightning powers, which the text does not list |
| Wand of Beauty and Ugliness | wand of ugliness strike (charges the beauty wand) left out as a strike effect |
| Wand of Color | charge cost per use not stated (100 charges, recharged by color spell) |
| Wand of Earth and Stone | Dig costs half a charge; chargeCost left null since it must be an integer |
| Wand of Ice Storms | Text gives no charge cost per use. |
| Wand of Knock | Negate hold/wizard lock costs 1 charge per caster level (variable), so chargeCost null; 'Open lock' not linked to Knock since text doesn't say it works as the spell. |
| Wand of Light | Has no charges; unlimited uses, so chargeCost null. |
| Wand of Lightning Bolts | Text gives no charge cost (DMG wand of lightning uses 2 for a bolt); left null. |
| Wand of Lightning Bolts II | No charge cost given. |
| Wand of Lolth | Stingsword kept as a command-word transformation; could be seen as weapon-only. |
| Wand of Metal Command | All functions work only in the hands of a dwarf or gnome. |
| Wand of Ochalor's Eye | Linked to Fear though text says 'extra-strong fear spell' with its own cone/save rules. |
| Wand of Orcus | Left out 'cause serious wound; user receives 2d12' - reads as a penalty to the user; unclear if it is a power. Double speed is passive. |
| Wand of Steam and Vapor | Vapor linked to Fog cloud since text says it equals a fog cloud. |
| Wand of Wonder III | Text is only a table; Wonder II text says these new wands use 1 charge per use, not stated here. |
| Wand of Wonder IV | Text is only a table; Wonder II text says these new wands use 1 charge per use, not stated here. |
| Wand of Wonder V | Text is only a d20 table; no charge info. |
| Wand of the Sun | Sunscorch exists only in the priest list though wielded by fire mages. |
| Wand of the Underdark | Darkness/Silence are 30-ft versions linked to the 15-ft radius spells (duration up to permanent); 'once per turn' is not a daily limit. |
| War Staff of Nyrond | Once per year; arguably not a sheet-style power. |
| Whisper's Rod of Transportation | Twice-a-day limit stated for the lesser functions; unclear if it also applies to plane shift. Plane Shift only in the priest list. |
| Witch Wand | Max 10 charges per day overall (not per function). Class picks for spells in both lists (Hold Person, Locate Object, Continual Light, Remove Curse, Plant Growth) are guesses. ESP cost not stated; protection from normal missiles and ring +3 vs. lycanthropes/undead/elementals are passive. |
