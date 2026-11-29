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

## Lote 2: anéis (2026-11-28)

268 anéis sem `power.uses`: 139 com funções (251 no total), 129 de fora.
Passivos com o `power.spell` antigo receberam `[]` (a folha não os puxa): Onyx Ring of Negative Plane Protection, Ring of Animal Magnetism, Ring of Free Action, Ring of Protection from the Elements.
Correções da revisão: os dois Sherry's Ring of Animal Friendship ganharam a mesma função grátis do Ring of
Animal Friendship (um subagente os tinha como passivos); Dart Ring e Lanolin's Ring of Power ficaram com
`chargeCost` null (o texto não diz o custo por uso).

### De fora (sem função ativável)

| Item | Motivo |
|---|---|
| Admundfort, Ring of Leadership | passive (more followers, loyalty bonus) |
| Air Balloon | consumable air supply, no activated power |
| Annulment | passive (cursed, negates wearer's magic) |
| Awareness | passive |
| Balloon of Containment | trap/container, acts on its own |
| Bard's Ring | passive (protection, charm bonus) |
| Berronar Truesilver's Silver Ring | passive (always-on detect lies / thief-skill negation aura) |
| Bone Ring | passive (charges spent automatically on drain) |
| Carnivorous Balloon | hostile trap, no usable function |
| Cat's Eye Ring | passive (infravision) |
| Cilidarius's Ring of Wizardry | passive (extra spell slots) |
| Cursed Ring of the Great Kingdom | curse that just happens |
| Draupnir | produces rings automatically each night |
| Draupnir II | passive (half damage) |
| Gilidarius's Ring of Wizardry | passive (extra spell slots) |
| Gordon's Magic Ring | no reliable activated power (levitates only at random, never on command) |
| Hoinbee's Ring of Truth | passive (detects falsehoods) |
| Hoinbee's Ring of Truth | passive (detects falsehoods) |
| Hot Air Balloon | no activatable power |
| Jhessail's Silver Ring | passive (mental protection) |
| Lucky Ring of the Wild Coast | passive gambling bonus |
| Moodarvian Ring of Emotion | passive (always-on attuned illusion) |
| Mordmorgan's Ring of Warmth | passive |
| Mordmorgan's Ring of Warmth | passive |
| Nuggin's Cursed Ring of Armoring | curse that just happens |
| Nuggin's Cursed Ring of Armoring | curse that just happens |
| Onyx Ring of Negative Plane Protection | passive (charge spent automatically when attacked) |
| Orbus Ring | passive (raises spelljamming ship SR) |
| Pipe of Smoke Rings | cosmetic only, no game function |
| Ring of Affliction | cursed; passive save penalty |
| Ring of Amasis | passive (functions continuously) |
| Ring of Animal Magnetism | passive |
| Ring of Apathy | curse that just happens |
| Ring of Armoring | passive (+1 to AC from own spells) |
| Ring of Beauty | passive |
| Ring of Boccob | passive (cancels magic devices on contact) |
| Ring of Bureaucratic Wizardry | curse that just happens |
| Ring of Clear Thought | passive |
| Ring of Clumsiness | cursed; random secondary power of another ring |
| Ring of Continual Churning | utility, works automatically when placed on a stirrer |
| Ring of Contrariness | cursed; random extra power of another ring |
| Ring of Coolness | passive |
| Ring of Courtly Etiquette | passive |
| Ring of Curses | random failed-enchantment effects, no activatable power |
| Ring of Delusion | cursed; no real power |
| Ring of Delusion | cursed; no real power |
| Ring of Dizziness | curse that just happens |
| Ring of Elemental Adaptation | passive |
| Ring of Faerie | passive |
| Ring of Fearlessness | passive |
| Ring of Feather Falling | passive |
| Ring of Fire Resistance | passive |
| Ring of Fire Resistance | passive |
| Ring of Folly* | cursed; secondary function left to the DM (text too vague) |
| Ring of Fortitude | passive |
| Ring of Free Action | passive |
| Ring of Freedom | passive |
| Ring of Harmlessness | passive |
| Ring of Health | passive |
| Ring of Holiness | passive |
| Ring of Hunan Influence | curse that just happens |
| Ring of Ice | passive |
| Ring of Immunity | passive |
| Ring of Infravision | passive |
| Ring of Infravision Negation | passive |
| Ring of Invisibility Negation | passive |
| Ring of Ixitxachitl Warding | passive |
| Ring of Jasmine Odor | passive |
| Ring of Keys | no activatable power (mundane keys, 10% to open a lock) |
| Ring of Languages | passive |
| Ring of Life | passive |
| Ring of Life Protection | passive |
| Ring of Lightning Resistance | passive |
| Ring of Magic Resistance | passive |
| Ring of Marking* | curse that just happens |
| Ring of Mind Shielding | passive |
| Ring of Mind Shielding | passive |
| Ring of Movement | refers to base item Ring of Flying |
| Ring of Nature's Love | passive |
| Ring of Neutralization | passive |
| Ring of Oak | passive (lets a dryad leave her tree) |
| Ring of Opposition | cursed; no activatable power |
| Ring of Protection | passive |
| Ring of Protection from Charming | passive (spell immunity operates automatically, using charges) |
| Ring of Protection from Stone Guardians | passive |
| Ring of Protection from the Elements | passive |
| Ring of Regeneration | passive |
| Ring of Regeneration | passive |
| Ring of Resistance | passive |
| Ring of Servitude | cursed; passive |
| Ring of Spell Eating | passive (cursed spell turning) |
| Ring of Spell Holding | passive (extends a spell cast on self while worn) |
| Ring of Spell “Turning” | passive (joke item) |
| Ring of Strength | passive |
| Ring of Sustenance | passive |
| Ring of Sustenance | passive |
| Ring of Sustenance II | passive |
| Ring of Swimming | passive |
| Ring of Swimming | passive |
| Ring of Three Witches | cursed; activation only releases hostile witches |
| Ring of Tongues | passive |
| Ring of Truth | passive |
| Ring of Truthfulness | cursed; passive |
| Ring of Truthlessness | cursed; passive |
| Ring of Warding | passive (automatic deflection that consumes charges) |
| Ring of Warmth | passive |
| Ring of Warmth | passive |
| Ring of Water Adaptation | passive |
| Ring of Water Walking | passive |
| Ring of Water Walking | passive |
| Ring of Water Walking II | passive |
| Ring of Windwarding | passive |
| Ring of Winter | text too vague (rumored powers only) |
| Ring of Winter | text too vague (rumored powers only) |
| Ring of Wizardry | passive (extra spell slots) |
| Ring of the Deep | passive |
| Ring of the Drow | passive aura |
| Ring of the Nibelungen | cursed artifact; no activatable power |
| Rocckee's Ring of Bureaucratic Wizardry | cursed; passive modifier to wearer's spells |
| Rocckoe's Ring of Bureaucratic Wizardry | cursed; passive modifier to wearer's spells |
| Rust Balloon | passive (rust monster touch on contact) |
| Samander's Ring | passive |
| Sensor Ring | passive |
| Thal's Ring of Mind Shielding | passive |
| Thal's Ring of Mind Shielding | passive |
| Tika's Ring | passive (protection +2 and from the elements) |
| White Copper Ring of Fire | passive modifier to wearer's fire spells |
| Wizzo's Ring of Compulsions* | cursed; passive |
| Word Balloon | passive |

### Dúvidas registradas na leitura

| Item | Dúvida |
|---|---|
| Anything | perDay 1 taken from 'will change function once per day'; total of 3 uses is the real limit |
| Balloon of Traveling | Balloon trap item; included because it is steered by command words |
| Crius's Ring | Powers work only after the ring is immersed in a priest's blood; before that it is a passive ring of feather falling |
| Dart Ring | Text gives 10d4 charges and 1 shot per turn but does not say each shot spends 1 charge; assumed 1 Cost per use not stated: chargeCost set back to null in review. |
| Golden Ring of Healing | 'Save from death' is triggered by a mortal blow, maybe reactive rather than activated |
| Halaster's Teleportation Ring | Uncursed versions teleport without error to a predetermined spot; Undermountain ones are cursed as written |
| Intier's Ring of Shooting Stars | Refers to base ring of shooting stars; only the 3 named functions listed, limits from DMG (ball lightning/spark shower 1 per night, shooting stars 3/week). legacyPower links priest spell Shooting Stars, but the ring function is not said to be that spell |
| Intier's Ring of Shooting Stars | Same as intier_s_ring_of_shooting_stars |
| Laduguer's Ring | Avatar item; each protective type 1/day for 6 turns, so perDay left null |
| Lanolin's Ring of Power | Each power has its own 1d6 charges; 1 charge per use assumed (not stated) Cost per use not stated: chargeCost set back to null in review. |
| Lore Ring | Stone tell exists in both lists; Priest chosen (priest spell in PHB) |
| Mud Ring | 'meld into stone and water breathing (three times a day)' read as 3/day each; could be 3/day combined |
| Noora's Ring of Djinn Summoning | Refers to base ring of djinni summoning; no frequency given |
| Pyros's Ring of Spell Storing | 'Stored spell, one use until stored again' comes from the usual ring of spell storing, which the text points to; it doesn't say this outright |
| Pyros's Ring of Spell Storing | same as the other Pyros ring: refill rule taken from the usual ring of spell storing |
| Ring of Animal Friendship | the friendship part seems to work just by approaching, with no charge (chargeCost 0); only the guard/protect order clearly costs 1 charge |
| Ring of Armoring | EM text says it works up to 3 times a day for 1 hour, but it only adds to the AC of spells, so it went to none |
| Ring of Burbul | the 'strength' power is mapped to the Strength spell; contrariness rings give Strength 18/00 instead |
| Ring of Cirulon | 'cures light wounds' isn't treated as the Cure Light Wounds spell because its numbers are different |
| Ring of Clairaudience | the text doesn't say it duplicates the spell; it's linked only because it is recharged by someone who can cast Clairaudience |
| Ring of Cloaked Wizardry and Invisibility* | points to the ring of invisibility; usage limits aren't given |
| Ring of Clumsiness | the secondary power may be invisibility or jumping (activatable), but it's rolled at random and the ring is cursed |
| Ring of Contrariness | the extra property may be flying, invisibility or levitation (activatable), but it's rolled at random |
| Ring of Distraction | 20% of these rings fire on their own in the first 5 combat rounds each day; 5% are cursed |
| Ring of Gargoyles | no charges; cost is hit points. Margoyle variant (5%) summons a single margoyle once a day instead. |
| Ring of Gax | each use starts on a random face (DM rolls); Fly/Wizard eye/detect have no frequency. Finger of death is listed after the penalties; kept as a power. |
| Ring of Gaxx | artifact; only the two named invoked powers listed. 7 more random powers from artifact tables are not specified. |
| Ring of Human Control | text only says 'same effect as the potion'; no frequency given. |
| Ring of Impersonation | hat of disguise works like change self, but the text does not name the spell, so spell left null. |
| Ring of Izmur | '10 uses altogether' is a use cap, not stated charges; chargeCost left null and cap put in effect. |
| Ring of Jolting | text says '3 uses then recharge', not 'charges'; treated as 3 charges (chargeCost 1). |
| Ring of Kings | demigod's ring 'for completeness'; functions vague. |
| Ring of Limited Telepathy | communication may be considered always-on; both functions only work with the matching ring. |
| Ring of Lolth | Spider climb/Web: text is silent on class; Wizard chosen (both lists have Spider Climb). Web is 'once per turn', not per day. |
| Ring of Many Wishes | unique item (Vangerdahast); charge count unknown. |
| Ring of Materialization | activated by putting the ring on; may be considered passive. |
| Ring of Paraelemental Command | One id covers four ring types (Ice/Magma/Ooze/Smoke); functions labeled by type. Base ring powers (warmth etc.) left out as passive. Rock to mud and wall of fire are in both lists; chose Wizard |
| Ring of Plant Control | Refers to potion of plant control; numbers not given |
| Ring of Projection II | Text describes a project-image-like effect without naming the spell; spell left null |
| Ring of Quasielemental Command | One id covers eight ring types; functions labeled by type. Transmute water to dust, wall of stone, preserve in both lists; chose Wizard |
| Ring of Randomness | Cursed; power varies by 1d100 table (protection from evil, bless, cure light wounds...), so no spell linked |
| Ring of Remedies | Once per day total across four remedies; listed four functions each perDay 1 with a shared-limit note |
| Ring of Safety | 1d4 uses act like charges but the ring is not charge-based; chargeCost left null |
| Ring of Shocking Grasp | Text does not name the spell; linked Shocking Grasp from legacyPower and the item name |
| Ring of Stone | Flesh to Stone not in lists; used Stone to Flesh (reverse). Stone shape mode has no charges (limited by ring value) |
| Ring of X-Ray Vision | Text does not say the vision is activated; treated as activated because of the use-frequency limit. |
| Ring of the Hierophant | Four ring variants in one entry; listed all four spells, each tagged with its ring. Shapechange is not in the lists, so elemental form has spell null. |
| Ring of the Holy Slayer | Suicide device (command word, single use); kept as an activated function, could go to none. |
| Ring of the Little People | Reduce and improved invisibility are one combined daily use, split in two rows; reduce mapped to Enlarge (reverse). |
| Ring of the Necromancer | Scroll of protection from undead is not the 'Protection from Undead, 5' Radius' spell, so spell null. |
| Ring of the Phoenix | Powers exist only after the wearer dies by fire and is reborn as a phoenix; fire resistance (always on) omitted. |
| Ring of the Vizier | Stored spell 'up to 10 times' treated as 10 charges (chargeCost 1); item is not flagged charge-based. |
| Sherry's Ring of Animal Friendship | Moved from passive to the same free function as the Ring of Animal Friendship (consistency). |
| Sherry's Ring of Animal Friendship | Moved from passive to the same free function as the Ring of Animal Friendship (consistency). |

## Lote 3: Miscellaneous, parte 1 (2026-11-28)

758 itens sem `power.uses`, de "'Ud of the Marids" a "Cloaked Wizardry*" (ordem alfabética): 388 com funções (583 no total), 370 de fora.

### De fora (sem função ativável)

| Item | Motivo |
|---|---|
| Aba of Displacement | passive (as cloak of displacement) |
| Aba of Protection | passive (as cloak of protection) |
| Aba of the Desert | passive (constant cool strength effect) |
| Abbor Alz's Brooch of Warning | passive (cannot be surprised) |
| Accursed Carpet | cursed item that attacks; no activatable power |
| Aegir's Club | weapon strike only |
| Aerial Ward | fixed fortress ward; no carried activatable power |
| Ahto's Sickle | weapon strike only |
| Airboat | vehicle steered by command and rowing; no discrete power |
| Alarm Beacon | passive (helm alarm felt by ring wearers) |
| Alternate World | plot device; summoned being takes the gate |
| Amulet Against Crystal Balls & ESP | passive |
| Amulet Against Disease | passive |
| Amulet of Charm Resistance | passive (+4 saves vs charm) |
| Amulet of Charming | passive |
| Amulet of Communication | passive |
| Amulet of Dragon Warding | passive (AC 0 and spell turning) |
| Amulet of Dramatic Death | triggers automatically on a lethal attack |
| Amulet of Elemental Command | refers to Greater Talisman of Elemental Travel |
| Amulet of Emotions | cursed, passive |
| Amulet of Hunting | passive (hunting bonus) |
| Amulet of Immunity to Charm | passive |
| Amulet of Inescapable Location | cursed, passive |
| Amulet of Inescapable Location | cursed, passive |
| Amulet of Insect Repellency | passive |
| Amulet of Lathander | heals automatically when wearer falls; not activated |
| Amulet of Leadership | passive (attracts followers) |
| Amulet of Life Protection | passive |
| Amulet of Life Protection | passive |
| Amulet of Magic Resistance | passive |
| Amulet of Metaspell Influence | passive (boosts metaspells) |
| Amulet of Neutrality | passive |
| Amulet of Perpetual Youth | passive |
| Amulet of Perpetual Youth and Inexperience | cursed, passive |
| Amulet of Perpetual Youth and Inexperience | cursed, passive |
| Amulet of Power | periodic weekly boost; no activation stated |
| Amulet of Proof Against Detection and Location | passive |
| Amulet of Proof Against Detection and Location | passive |
| Amulet of Proof Against Detection and Location | passive |
| Amulet of Protection | passive (as ring of protection) |
| Amulet of Protection from Alignment Change | passive |
| Amulet of Protection from Crystal Balls and ESP | passive |
| Amulet of Protection from Good | passive |
| Amulet of Protection from Sleep | passive |
| Amulet of Protection from Turning | passive |
| Amulet of Psionic Interference | passive (cursed) |
| Amulet of Psionic Reflection | passive (reflects psionic blast automatically) |
| Amulet of Psychic Protection | passive |
| Amulet of Sleeplessness | passive (protection from sleep), cursed |
| Amulet of Undersea Friendship | passive (permanent friendship) |
| Amulet of Weakening | passive aura |
| Amulet of the Beast | silver passive; ivory is a curse on touch |
| Amulet of the Cairn Hills | passive saves, charges spent automatically |
| Amulet of the Spirit | passive protection |
| Anagakok's Fur | passive |
| Analect of Magic | study tome, no activated power |
| Anchor of Staying | ship equipment, not a character power |
| Anchor of Weight | cursed; refers to base item aerial anchor |
| Anhur's Lance | weapon; refers to base items (rings, amulet of the planes, talisman) |
| Anklet of Growth | cursed; refers to base item anklet of levitation |
| Anklet of Hobbling | cursed |
| Anklet of Sinking | cursed; refers to base item anklet of walking |
| Anklet of Sure Footing | passive |
| Anklet of Walking | passive |
| Antennae of Triangulation | ship sensor, passive |
| Anvil of the Lortmil Mountains | crafting tool |
| Apparatus of Kwalish | vehicle operated by levers, not a power |
| Apparatus of Spikey Owns | cursed |
| Aquatic* | weapon/armor enhancement, passive |
| Arabel's Huggable Bear | passive |
| Arcane Beacon | fixed beacon device |
| Arcane Formula for a Dracolich | lore/process |
| Arcane Formula for a Lich | lore/process |
| Archdruid Cauldron | refers to base items (nine cauldrons), each 1/week |
| Ardraken's Refreshment Simulacrum | humorous vending construct, no activated power |
| Arm Harness | automatic melee attack |
| Arm of Doom | melee attacks and passive touch effect |
| Armband of Comfort and Sleep | passive |
| Armband of Death | cursed |
| Armband of Healing | passive (maximizes cures) |
| Armband of Music | cursed; refers to base items armband of healing/strength |
| Armband of Salutation | cursed |
| Armband of Variable Strength | cursed |
| Armchair of Amnesia | passive |
| Armchair of Helplessness | cursed trap |
| Armchair of Retrieval | trap controlled by a distant creature |
| Armchair of Ugliness | cursed |
| Armored Caparison | passive |
| Arnika's Mirror | lore/plot |
| Artemus's Cloak of Displacement | passive |
| Artemus's Cloak of Displacement | passive |
| Artifurnace | spelljamming helm device |
| Aruthir's Living Door | fixed door, passive |
| Ashley's Net of Entrapment | net weapon; web effect only while ensnaring, command word just exempts owner |
| Ashley's Net of Entrapment | net weapon; web effect only while ensnaring, command word just exempts owner |
| Attraction Rug | passive |
| Attraction Sphere | passive |
| Awl Out | curse that happens on touch |
| Baba Yaga's Hut | description only; legs strike on their own |
| Back Door | trap that happens when opened |
| Backpack of Holding | passive storage |
| Bag of Beans II | alternative random table for bag of beans |
| Bag of Devouring | cursed, passive |
| Bag of Holding | passive storage |
| Bag of Holding | passive storage |
| Bag of Infinite Wealth | passive |
| Bag of Plenty | passive (upgrades coins left inside 24 hours) |
| Bag of Returning | passive |
| Bag of Transmuting | cursed, passive |
| Bag of Transmuting | cursed, passive |
| Bag of Traveling | storage of fixed mundane gear |
| Bahija's Slippers of Spider Climbing | passive (spider climbing while worn) |
| Bahija's Slippers of Spider Climbing | passive (spider climbing while worn) |
| Ball of Avian Attraction | passive while uncovered |
| Ball of Endless String | passive |
| Balor Whip | weapon strike only |
| Baltron's Hand Mirror | passive (shows parasites when looked into) |
| Baltron's Razor | passive (sharp razor) |
| Bands of Bird Restraint | passive |
| Bands of Denial | passive |
| Bands of Might | passive Strength bonus |
| Banner Protection II | passive aura |
| Banner of Attraction | passive (when seen) |
| Banner of Ferocity | passive aura |
| Banner of Friendship | passive (when seen) |
| Banner of Insults | passive (when seen) |
| Banner of Privacy | passive (when seen) |
| Banner of Protection | passive ward once hoisted (blocks 5th+ level spells) |
| Banner of Renown | passive morale aura |
| Banner of Terror | passive fear aura |
| Baphomet's Bardiche | weapon strike only |
| Bardic Helm | spelljamming helm; passive propulsion while music is played |
| Barding of Missile Protection | passive AC bonus (command only resizes) |
| Barrel of Hiding | passive concealment |
| Barrel of Monkeys | curse that just happens |
| Barrel of Poverty | curse that just happens |
| Basin of Hidden Dangers | curse that just happens |
| Basket of Devouring | passive |
| Bead of Oblivion | artifact with always-on area effect; lore |
| Bedroll of Dryness | passive |
| Belial's Military Fork | weapon strike only |
| Bell of Doom | automatic guardian bell (rings when perimeter violated) |
| Bell of Lament | automatic guardian bell |
| Bell of Treachery | guardian bell; text gives no user activation |
| Bell of Warning | passive ship alarm |
| Bell's Palette of Identity | passive protection via painted portrait |
| Belt of Goblinoid Protection | passive AC/save bonus |
| Beltpouch of Disappearance | cursed bag of holding; no activatable power |
| Bench of Encumbrance | curse that just happens |
| Benson's Scarab of Uncertain Friendship | passive |
| Benson's Scarab of Uncertain Friendship | passive |
| Bigby's Demanding Battering Ram | siege ram; passive triple damage |
| Bimbomushi | passive AC/save bonus |
| Bimbomushi | passive AC/save bonus |
| Birth Spoon | passive luck effect; no activatable power |
| Black Crown of Aerdy | passive bonuses and curse |
| Black Crystal Door | door; only opens by command word |
| Black Ivory Horn | cursed: summoned dragonne attacks the blower |
| Black Quiver | weapon strike only (arrow effects on hit) |
| Black Sickle | weapon strike only |
| Black Wall | fixed wall; random aroma table only |
| Blanket of Comfort | passive |
| Blanket of Devouring | cursed |
| Blanket of Protection | passive (while asleep) |
| Blashphor's Magical Diapers and Crib of Pushing | passive; lore/novelty |
| Bloodcoin | passive swindle power with curse |
| Blowgun of Accuracy | weapon bonus only |
| Blowgun of Distance | weapon range bonus only |
| Blowgun of Wild Emotions | weapon strike only (dart effects on hit) |
| Blue Mirror | trap |
| Bolas of Sunlight | thrown weapon, nonmagical |
| Bolder's Cloak of the Rogue | passive (skill/AC bonuses, hidden pockets) |
| Boli | passive (offering-based proficiency bonus) |
| Bolts of Lightning | ammunition; weapon strike only |
| Boots of Balance | passive |
| Boots of Carrying | passive |
| Boots of Cleanliness | passive (cosmetic shine) |
| Boots of Cloudwalking | passive |
| Boots of Comfort | passive |
| Boots of Concealing | passive |
| Boots of Dancing | cursed |
| Boots of Dancing | cursed |
| Boots of Elvenkind | passive |
| Boots of Elvenkind | passive |
| Boots of Feather Falling | passive (permanent feather fall) |
| Boots of Gentle Thievery II | passive (as boots of elvenkind) with geas |
| Boots of Jogging | passive |
| Boots of Speed | passive |
| Boots of Speed | passive |
| Boots of Star Striding | passive |
| Boots of Stomping | passive |
| Boots of Striding and Springing | passive |
| Boots of Traveling and Leaping | passive |
| Boots of the North | passive |
| Boots of the North | passive |
| Bottle of Containment | storage container |
| Bottle of Evaporation | storage container (unreliable) |
| Bottle of Preservation | passive |
| Bowl of Watery Death | cursed item, traps the user |
| Bowling Ball | weapon strike only |
| Box of Many Holdings | passive storage |
| Box of Preservation | passive |
| Box of Preservation | passive |
| Bracelet of Hog-Tying | cursed item |
| Bragi's Harp of Calm | passive save bonus while played |
| Brassier of Defense | passive AC bonus |
| Brazier of Sleep Smoke | cursed item |
| Bridle of Acquiesce | passive |
| Bridle of Control | passive |
| Bridle of Listening | passive |
| Bridle of Speaking | passive |
| Bridle of Taming | passive |
| Bright White Rectangle | passive save bonus |
| Broken Harp | cursed item |
| Bronzewood Cudgel | weapon strike only |
| Brooch of Falling | triggers automatically on a fall (3d10 charges) |
| Brooch of Number Numbing | passive |
| Brooch of Shielding | passive absorption |
| Brooch of Shielding | passive absorption |
| Broom of Animated Attack | cursed item |
| Broom of Blindness | cursed item |
| Broom of Sweeping | no activation described |
| Brush of Detangling | passive |
| Bubble Pipe | cursed item, triggers automatically |
| Buckle of Faulty Lockpicks | cursed passive penalty |
| Buckle of Lockpicks | passive skill bonus |
| Buckle of Opening | cursed item |
| Buckle of Protection | passive AC/save bonus |
| Bucknard's Everfull Purse | passive |
| Bucknard's Everfull Purse | passive |
| Bugle of Reviving | cursed item; refers to base item bugle of waking |
| Building Liar | no activatable power (bragging harp) |
| Burning Wheel | refers to base item Wheel of Lighting; cursed heat effect |
| Bush of Lemmikainen | passive warning (bleeds); lore |
| Button of Confusion | curse that just happens |
| Button of Rosy Vision | passive: holder sees through the paired button |
| Caftan of Protection | passive (as cloak of protection) |
| Cage of Entrapment | cursed lookalike of cage of carrying |
| Cameo of Incompetence | cursed lookalike of cameo of appearance |
| Can of Preserving | passive container |
| Can of Worms | cursed: releases grayworms |
| Candle Snuffer of Exploding | cursed lookalike: explodes as 10d6 fireball, destroyed |
| Candle of Convocation | joke/cursed: strands party on another plane |
| Candle of Everburning | passive: unquenchable 24-hour light |
| Candle of Evocation | text too vague |
| Candle of Unfailing Light | passive: unquenchable light |
| Cane of Age | cursed; weapon strike only |
| Cane of Blindness | cursed; weapon strike only |
| Cane of Stiffness | curse that just happens |
| Canister of Curses | cursed lookalike of canister of condiments |
| Canteen of Coolness | passive |
| Canteen of Purification | passive |
| Cap of Evil | curse (alignment change) |
| Cap of Sleep | curse that just happens |
| Cap of the Beguiler | passive true sight while worn |
| Caparison of Comparison | cursed caparison |
| Caparison of Enslavement | cursed caparison |
| Caparison of Protection | passive (AC/save bonus) |
| Caparison of Silence | passive |
| Caparison of Sustenance | passive |
| Cape of Good Hope | passive (morale/save bonus) |
| Cape of Horns | cursed: command only grows horns |
| Cape of Protection | passive AC/save bonus |
| Cape of Reeking | cursed |
| Carnelian Idol | curse/plot item |
| Carpet of Diving | cursed |
| Carpet of Frying | cursed |
| Cart of Convenience | passive |
| Carving of Restful Sleep | cursed |
| Case of Compression | passive |
| Catapult | passive attack/range bonus |
| Cauldron of Blindness | cursed |
| Cauldron of Entrancement | cursed |
| Ceiling Wax | cursed trap item |
| Celestial Astrolabe | always on, cannot be turned off |
| Censer of Conduct | cursed |
| Censer of Controlling Air Elementals | joke item, no usable power |
| Censer of Summoning Hostile Air Elementals | cursed |
| Censer of Summoning Hostile Air Elementals | cursed |
| Cerulean Blue Rhomboid | passive (free action) |
| Chain Daisy | no activatable power |
| Chain Gong | cursed |
| Chalice of Colors | passive (always changes colors) |
| Chalice of Irreversibility | cursed |
| Chalice of Poison | cursed |
| Chameleon Cloak | passive camouflage |
| Chandrasakar's Air Spores | lore only |
| Chandrasakar's Air Spores | lore only |
| Chaplet of Creature Recognition | passive |
| Chariot of Ra | passive bonuses |
| Chariot of Vix | passive haste/levitation |
| Charm of Pest Protection | passive |
| Charm of Protection from Disease | passive |
| Charm of Protection from Fire | passive |
| Charm of Protection from Spirits | passive |
| Charm of Protection from Theft | passive |
| Charm of Resource | random type table, activation not described |
| Charm of Sympathetic Heating | passive |
| Charm of Tree Climbing | passive (+20% climb trees) |
| Chest of Zorathus | no activatable power (trapped lock) |
| Chicken Heart | curse (command word makes wearer fearful) |
| Chilling Snare | placed trap; random effects on contact |
| Chime of Hunger | refers to base item chime of opening; curse |
| Circlet of Underwater Speech | passive |
| Circlet of the Adder | passive; only unlocks the flail, curse |
| Circlet of the Wyrm | passive |
| Claws of Raking | weapon strike only (claws on command) |
| Clear Pink Sphere | passive |
| Clear Sphere | passive |
| Cleats of Gripping | passive |
| Cloak Clasp of Holding | mundane command (clasp holds/releases) |
| Cloak of Appearance | passive |
| Cloak of Blackflame | passive |
| Cloak of Comfort | passive |
| Cloak of Displacement | passive |
| Cloak of Displacement | passive |
| Cloak of Echoes | passive (cursed) |
| Cloak of Elvenkind | passive |
| Cloak of Elvenkind | passive |
| Cloak of Guarding | passive |
| Cloak of Plenty | passive (refills daily) |
| Cloak of Poisonousness | curse; no activatable power |
| Cloak of Poisonousness | curse; no activatable power |
| Cloak of Protection | passive (AC and saves) |
| Cloak of Protection +2 | passive (AC and saves) |
| Cloak of Reflection | passive (spell reflection) |
| Cloak of Survival | passive |
| Cloak of Symbiotic Protection | passive |
| Cloak of Warmth | passive |
| Cloak of Weather | passive |
| Cloak of the Hellfurnaces | passive |
| Cloak of the Manta Ray | passive; tail spine is an attack |
| Cloak of the Manta Ray II | passive; tail spine is an attack |
| Cloaked Wizardry* | passive enhancement (no magic aura) |
| Cloth of Cleanliness | passive |
| Cloth of Perfect Fit | passive |
| Cloth of Polishing | ordinary use (rubbing), no activated power |
| Cloth of Polishing | ordinary use (rubbing), no activated power |
| Cloud Castle | construction lore, no item power |
| Cloud Castle II | construction lore, no item power |
| Coal of Warmth | passive |
| Coat of the Seas | passive |
| Coin of Almor | curse that just happens |
| Cold Fire | passive light source |
| Collar of Charisma | activates itself automatically |
| Collar of Protection | passive protection bonus |
| Collar of Stiffness | passive |
| Collar of Strangling | curse that just happens |
| Collar of Tusmit | passive |
| Combination Log | refers to base items (other magical logs) |
| Cone of Communication | passive, always on |
| Conical Hat | curse that just happens |
| Continual Light Reflector | passive light source |
| Continual Torch | passive light source |
| Cool Hand Lute | passive resistance and side effects |
| Cooling Fan | mechanical, works while cranked; no activated power |
| Copper Bracelet | glow only, no function |
| Copper Coin | passive location sense |
| Cord of Ekbir | weapon strike only |
| Cosmetology | works automatically when worn |
| Cot of Entrapment | refers to base item cot of suspension; curse |
| Cot of Restlessness | refers to base item cot of suspension; curse |
| Cowl of Warding | passive, all powers automatic |
| Cronus's Sickle | weapon strike only |
| Crown of Souls | lore only, powers detailed elsewhere |
| Crown of Souls II | lore only, powers not given |
| Crown of Yarus | plot item |
| Crown of the Stars | works as a minor helm (ship propulsion), no activated power |
| Crown of the Unicorns | passive communication |
| Crown of the Void | passive, functions continuously |

### Dúvidas registradas na leitura

| Item | Dúvida |
|---|---|
| 'Ud of the Marids | Text says 1/day, 2/day if a bard plays it, yet also says it lets a bard cast it; perDay set to 1 |
| Air Mask | Only charged masks spend charges; uncharged masks are passive |
| Alchemist's Apparatus | Stationary machine run by an operator; kept its invoked powers |
| All-Knowing Eye of Yasmin Sira | Constant at-will avert evil eye/nondetection/true seeing left out as always-on |
| Amazing Mice | Maze usable 1/day and picks one mouse at random (table skips 15-16) |
| Amulet of Aquatic Transformation | Text says 'polymorph (4th-level wizard)'; chose Polymorph Self |
| Amulet of Recall | text gives no frequency or command |
| Amulet of the Hero | 3 heroes total treated as uses, not charges |
| Anstruth Harp | second group: unclear if one power per day total or each once per day |
| Apple of Bragi | text vague; treated as a single-use consumable |
| Arm of Valor | 1% chance per use a piece vanishes (1d12 dmg) |
| Astrolabe of Henrik | cursed item, but the user activates it; kept as a function |
| Auquhol's Hourglass | three types (Extension I/II/III); spell left null since the type varies per item |
| Bag of Beans | results are a random/DM table; kept as one consumable function |
| Bag of Bones | 2/3 are one-shot, 1/3 replenish every sunset |
| Bag of Wind | each bag is one of five types; all listed; 4 uses treated as charges (chargeCost 1, whirlwind 4) |
| Barding of Deceptive Travel | no frequency given for the monster transformation |
| Basin of the Angel | two spell effects in one sip; listed as cure light wounds with cure disease in effect |
| Bead of Prayer | damnation/hindrance beads omitted as curses; unclear if beads are consumed |
| Beaker of Cures | text gives no limit or charges |
| Belenus's Torc | avatar item; no frequency given |
| Bison Skull Totem | Kolkis's evil variant (confusion, slow, fear, sticks to snakes) not listed separately |
| Biwa of Calming | Pacify exists in both lists; class chosen arbitrarily |
| Black Hand | '14 charges' per touch is likely an OCR error for 1d4 |
| Blessed Trident | text implies paladin-only for the spell powers but is not explicit |
| Bone of Turning | thrown-on-hit effect; kept since turning is its only function |
| Boots of Gentle Thievery | combat maneuvers rather than magic powers; may belong in none |
| Boots of Levitation | at-will boots; kept as Levitate since wearer controls ascent/descent |
| Bottle of Trapping | reduce/enlarge not in spell lists as such (Enlarge reversed) |
| Bowl of Blood | fill trigger wording ambiguous; 9d10 fillings treated as charges |
| Bragi's Harp of Calm | also has all bard instrument powers, unspecified |
| Brass Lozenge | charge cost per use not stated; assumed 1 |
| Bright Silver Cylinder | charge cost per use not stated; assumed 1 |
| Brooch of Obsidian Shattering | charge cost per use not stated; assumed 1 |
| Brown Rhomboid | charge cost per use not stated; assumed 1 |
| Bupu's Emerald | bribe-offering is situational; could be treated as passive |
| Cabinet of Air Restoration | charges drained from another item, not the cabinet; chargeCost left null |
| Cameo of Appearance | text doesn't say if single use or reusable |
| Canaith | Doss Lyre abilities not listed (refers to base item) |
| Canaith Mandolin | songs: likely only one of the four per day total; dispel magic class guessed |
| Cap of Teleportation | text says 'teleport without error' but behaviour differs from the spell; spell left null |
| Cape of the Hornet | fly is constant use; invisibility mapped to the spell by analogy |
| Castellan's Magical Prison | location-bound prison system; included gem functions |
| Cegilune's Iron Pot | screen mapped to spell; web left as thrown web, not the spell |
| Chalice of Detection | poison detection (3/day) is automatic, left out |
| Chariot of Flames | smoke column is an optional power some chariots have |
| Cheese of Vile Odors | 3/day taken from 'functions as a cheese of odors' |
| Cindergem | single-touch gems granting 2-hour powers; one function per color |
| Claw of Mighty Simurgh | artifact; use frequency not given |
| Cli Lyre | sung abilities: 'one of the following ... once each day' may mean one total per day |
| Cli Mandolin | Canaith lyre abilities not named; frequencies not given; elemental vague |
| Cloak of Etherealness | 12 total uses treated as charges |
| Cloak of Stars | a cloak has only one type (4 stars); all three types listed |
| Cloak of the Clouds | text says 'lightning'; read as lightning bolt |
| Codex of the Infinite Planes | Monster summoning level unstated; all powers need a daily human sacrifice |
| Coin of Luck (Coin of Greed) | Powers only after pact with Hiddukel; antimagic area is Hiddukel's will, omitted |
| Comb of the Korrigans | Listed as 'suggested powers'; no use limits given |
| Coronet of Communication | Psionic dreamer abilities, so no spell link |
| Cow Bell | Choir bell base effects not described in text |
| Craven Oak | 500 power points (recharge 20/turn); per-power costs not stated |
| Crown of Souls | Self-protection spells (blink, levitate, etc.) are used by the crown itself when threatened; omitted |

## Lote 4: Miscellaneous, parte 2 (2026-11-28)

758 itens sem `power.uses`, de "Crucible of Melting" a "Holy Water" (ordem alfabética): 434 com funções (744 no total), 324 de fora.

### De fora (sem função ativável)

| Item | Motivo |
|---|---|
| Crystal Ball III | text too vague (setting note on communication/scrying use) |
| Crystal Ball IV | random one-time effect on looking; no activatable power |
| Crystal Coffin | passive (feign death on occupant) |
| Crystal Hypnosis Ball | cursed; no usable function |
| Crystal Mirror | passive save bonus |
| Crystal Warrior | guardian NPC statues, not a usable item |
| Crystal of Death Scrying | cursed; shows only random deaths |
| Cube of Disabilities | cursed |
| Cube of Farce | cursed trap |
| Cube of Liquid Cooling | passive |
| Cursed Banner | cursed |
| Cursed Copper Piece | cursed |
| Cursed Figurehead | cursed |
| Cursed Javelin | cursed weapon |
| Cursed School Cap | passive save modifiers; cursed |
| Cursed School Cap | passive save modifiers; cursed |
| Cursed Well Stone | cursed |
| Curtain of Death | cursed trap |
| Curtain of Spying | passive one-way view |
| Cushion of Regeneration | passive |
| Cymbal of Symbols | cursed |
| Daffy Deck | random card draws referring to other decks |
| Dalvan's Circlet | curse and passive bend bars bonus |
| Danleor's Dungeon Chains | restraint; command word only opens shackles |
| Dark Fire | passive (lightless fire) |
| Dart of Biting | weapon strike only |
| Dart of Blinking | weapon strike only |
| Dart of Branding | weapon strike only |
| Dart of Charming | weapon strike only |
| Dart of Curing | weapon strike only (heals on hit) |
| Dart of Disarming | weapon strike only |
| Dart of Dispelling | weapon strike only |
| Dart of Flying | passive range bonus |
| Dart of Homing | weapon strike only |
| Dart of Light | weapon strike only |
| Dart of Penetrating | weapon strike only |
| Dart of Screaming | weapon strike only |
| Dart of Seeking | missile effect only |
| Dart of Sinking | weapon strike only |
| Dart of Slaying | weapon strike only |
| Dart of Stunning | weapon strike only |
| Dart of Teleporting | weapon strike only |
| Dart of Transporting | weapon strike only |
| Dart of Wounding | weapon strike only |
| Dart of the Hornets' Nest | missile weapon only |
| Dead Box | passive |
| Death Helm | spelljamming helm with passive charm curse |
| Death Lance | weapon strike only (charges spent on hits) |
| Death Mask | cursed; passive disease aura |
| Death Mask of Ptah | cursed effect on wearing |
| Death Nail | refers to base item nail of pointing; cursed |
| Death Rock | constant powers (necromancer abilities) and curse; no activated function |
| Deck of Chance | random draw table only |
| Deck of Decking | cursed |
| Deck of Many Things | random draw table only |
| Deck of Many Things II | random draw table only |
| Deck of Restudying | cursed |
| Deck of Wondrous Power | random draw table only |
| Deep Black Sphere | passive |
| Deep Purple Prism | passive |
| Deep Red Sphere | passive |
| Desert Boat | vehicle; no activatable power |
| Devouring Pouch | cursed |
| Dew | passive |
| Diadem of Disenchantment | passive (charges drain on defenses) |
| Diamond Orb of Tyche | artifact; DM-suggested powers learned by gazing, no defined uses |
| Diamond and Silver Mobile | passive |
| Dice of Certain Wagering | passive |
| Dice of Chancelessness | lore only |
| Dido's Flatbox | passive |
| Dido's Flatbox | passive |
| Dimensional Mine | passive trap |
| Dimensional Mine | ship weapon; no activatable power |
| Discus of Disenchantment | weapon strike only |
| Displacer Cloak | passive |
| Display Window | refers to base item window of peeping; cursed |
| Dome of Shapes | passive |
| Door of Disappearance | passive |
| Door of Guarding | intelligent fixed door that obeys commands; no discrete power |
| Door of Teleportation | fixed door; teleports whoever passes through |
| Door of Terror | passive fear aura on approach |
| Dragon Bone | spellcasting aid for divination spells; no power of its own |
| Dragon Cloak | passive save bonuses |
| Dragon Lily Seed | plant; passive fire burst when disturbed |
| Dragon Pearl | passive (periapt of health, light, enlarges substances on contact) |
| Dragon Whistle | signal whistle; no magical function to activate |
| Dragonisle's Harbor Chains | fixed harbor defense; no magical activation described |
| Dragonlance | weapon bonuses only |
| Dragonlance | weapon damage only |
| Draskilion's Amulet of Life | automatic essence capture/possession; cursed suggestion |
| Draw Poker | refers to base item poker of fire control (cursed variant) |
| Dream Cap of Veluna | passive warning dreams while asleep |
| Dress of Amazement | passive Charisma and hypnotism effect |
| Dress of Protection | passive AC and save bonuses |
| Drow Treasure | lore on drow item decay; no function |
| Druid's Cudgel | weapon only |
| Dumathoin's Mattox | avatar weapon only |
| Dunhill's Spelljamming Apparatus of Kwalish | vehicle; no spell-like function |
| Dunhill's Spelljamming Apparatus of Kwalish | uncontrolled artifact juggernaut; no usable function |
| Dunhill's Spelljamming Apparatus of Kwalish | vehicle; no spell-like function |
| Dust of Opposition | cursed; harms the user |
| Dust of Sneezing and Choking | cursed/deceptive dust mimicking dust of appearance |
| Earring of Burrowing | cursed; harms the wearer |
| Earring of Protection | passive (AC and save bonus) |
| Earring of Seamanship | passive (seamanship knowledge) |
| Earring of Understanding | passive (understand languages) |
| Eartrumpet | passive (hear noise / open locks bonus) |
| Egg of Shattering | trap; shatters when handled |
| Elk Clan Ceremonial Belt | passive (ability score bonus) |
| Ellister's Dimensional Mine | trap; triggers when a victim touches it |
| Ellister's Dimensional Mine | trap; triggers when a victim touches it |
| Elmarin Cannon Call | ammunition; effect on hit only |
| Elven Boots | passive (silent movement) |
| Elven Boots II | passive (silent movement) |
| Elven Cloak | passive (near invisibility) |
| Elven Cloak II | passive (near invisibility) |
| Enchanted Grappling Iron | passive (hook chance, climbing bonus) |
| Enhanced Ballistae | passive (attack/damage or range bonus) |
| Enlarging Glass | passive (crossbow sight range) |
| Evem's Mirror of Enviable Image | passive illusion mirror; random viewer effects |
| Everclean Towel | passive (cannot be stained) |
| Everdamp Sponge | passive (always damp and clean) |
| Everfull Cask | passive (fills itself daily, no command word) |
| Everfull Inkwell | passive (never empties) |
| Evolution of Arcane Will Power | spellbook; no activatable power |
| Exalted Component | passive |
| Exploding Candle | trap item; explodes when lit |
| Extreme Violins | curse triggered on attack roll of 20 |
| Eye of Arik | lore/plot only |
| Eye of Infravision | passive |
| Eye of Night | passive |
| Eye of Vecna | passive infravision/ultravision; other powers DM-determined |
| Eye of the Gods | prison vessel; no direct powers |
| Eye of the Leviathan | intelligent artifact casts its own spells; aura passive |
| Eyeglasses of Enhanced Vision | passive |
| Eyeglasses of Sight | passive |
| Eyes of Minute Seeing | passive |
| Eyes of Petrification | cursed; 25% give passive basilisk gaze |
| Eyes of Petrification II | cursed |
| Eyes of the Eagle | passive |
| Eyes of the Eagle | passive |
| Faceless Mask | cursed |
| Faithful Knot | passive |
| Fan Club | weapon only |
| Fan of Dancing | cursed |
| Fanfare | weapon strike only |
| Fanged Mask | passive bite attack |
| Fare's Coat of Protection | passive |
| Fare's Coat of Protection +1 | passive |
| Featherweight Boots | passive |
| Feedbag of Plenty | passive |
| Fez of Disguise | refers to base item hat of disguise |
| Figurehead of Blessing | passive |
| Figurehead of Protection | passive |
| Figurehead of Protection II | passive |
| Finger Nail | cursed |
| Finger of the Master Thief | passive |
| Fingernail of Rending | passive |
| Finniginn's Sling | weapon only |
| Fire's Club | weapon only |
| Firebane Cloak | passive |
| Fireproof Container | passive |
| Fishing Anchor | random effect when dropped; no activated power |
| Fishing Lure | passive proficiency bonus |
| Five Fire | refers to base item jade scepter of defending |
| Flag of Untrue Colors | passive illusion when flown |
| Flask of Curses | curse that just happens |
| Flask of Curses | curse that just happens |
| Flatbox | passive container |
| Flickering White Snowflake | passive save bonus |
| Food Pouch | passive |
| Foot Stool Chest | passive container |
| Forge | spelljammer ship engine; no activated power |
| Fork of Jabbing | cursed: attacks user when commanded |
| Fountain of Time | fixed-location artifact; lore/plot |
| Fountain of Tomorrow | fixed artifact; oracle powers permanent, lore |
| Four-Leaf Clover | passive save bonus |
| Frief's Magical Quiver | passive arrow replacement |
| Frigga's Black Opal Necklace | always-on charm aura |
| Front Door | passive |
| Fur of Elsewhere | passive displacement |
| Fur of Warmth | passive cold protection |
| Furnace | spelljammer ship engine; no activated power |
| Gaea's Black Sickle | weapon strike only |
| Gamalon's Gem of Infravision and Detect Magic | passive (permanent infravision and detect magic) |
| Gamalon's Gem of Infravision and Detect Magic | passive (permanent infravision and detect magic) |
| Game Violin | cursed, passive |
| Gauze of Appearance | passive ward |
| Gavel of Auctions | cursed item; forced auction of user's magic items |
| Gem of Drusion | cursed item; turns user into a tree |
| Gem of Insight | passive; raises Int/Wis over time |
| Gem of Insight | passive; raises Int/Wis over time |
| Gem of Magic Missile Protection | automatic defense against magic missiles |
| Gem of Retaliation | passive; save bonus and automatic reflection |
| Gem of Shielding | passive psionic defense |
| Gemcutter's Tools of Sunndi | proficiency aid; no activatable power |
| Giant Black Pearl | passive; always-on area effect |
| Ginzani's Riding Tack of Flight | works when bridle is placed on mount; passive |
| Girdle of Back Defense | passive |
| Girdle of Dwarvenkind | passive |
| Girdle of Femininity/Masculinity | curse that just happens |
| Girdle of Freshness | passive |
| Girdle of Gender Alteration | curse that just happens |
| Girdle of Giant Strength | passive Strength bonus |
| Girdle of Giant Strength | passive Strength bonus |
| Girdle of Many Pouches | storage; no activatable power |
| Glass of Preserved Words | passive reading aid |
| Glasses of Arcanist | passive reading aid |
| Glasses of Arcanist II | passive while worn (true seeing 2 ft, reading) |
| Glasses of Arcanist III | passive reading aid |
| Glitterlode's Blessed Skyhooks | passive skill bonus |
| Globe of Serenity | always-on aura |
| Gloves of Evasion | passive skill bonuses |
| Gloves of Interception | passive missile catching |
| Gloves of Missile Snaring | passive missile catching |
| Gloves of Missile Snaring | passive missile catching |
| Gloves of Thievery | passive skill bonuses |
| Glow Cube | passive light marker |
| Gnaash's Hat of Stupidity | cursed; passive Int fluctuation |
| Gnaash's Hat of Stupidity | cursed; passive Int fluctuation |
| Gnomish Helm | spelljamming helm (ship propulsion); no activatable power |
| Gnomish Sweeper | siege weapon only |
| Goblet of the Great Kingdom | passive: neutralizes poison in the goblet |
| Goggles of Underwater Sight | passive |
| Gold Pearl | grants an extra priest spell slot; no own power |
| Goldbug | creature/lore; no activatable power |
| Golden | statue with a curse; no activatable power |
| Golden Bridle | pegasus serves the virtuous owner; no activated power |
| Golden Floor | fixed location feature; passive |
| Golden Girdle of Urnst | passive AC bonus |
| Golden Gloves | curse that just happens |
| Golden Pool | fixed location feature |
| Gollum Construckzion | cursed libram; no activatable power |
| Gong of Stunning | cursed: stuns the user |
| Gong of Summoning | cursed: summons hostile giants |
| Graffiti Bottle | cursed/joke item; uncontrollable elementals |
| Grand Helm | spelljamming helm; propulsion device |
| Granite Marble | refers to base item cat's eye marble; cursed |
| Grappling Hook of Luckless Returning | cursed grappling hook |
| Gravitic Stabilizer | passive ship fitting |
| Great Stone Club | weapon only |
| Great Tree | material for making items |
| Green Sphere | passive save bonus |
| Greenmask | passive save bonus |
| Greenstone Amulet | passive spell immunity |
| Grolantor's Club | weapon only |
| Gruumsh's Everburning Torch | passive |
| Guardian Tail | automatic guard; no activated power |
| H'Veyk's Cavernous Cabinet | storage container |
| H'Veyk's Robe of Immediate Access | storage access; no activated power |
| Half Mast | refers to base item portable mast; cursed |
| Halruan Skyship | vessel; control rod steers it |
| Hammock of Entrapment | cursed; passive |
| Hammock of Protection | passive while sleeping |
| Hand of Harrowing | passive ward / strike effect |
| Hand of Vecna | text too vague: powers determined by the DM |
| Handkerchief of Sneezing | cursed version of handkerchief of length |
| Hare Net | refers to base item net of worth; cursed |
| Haroistem's Phylactery of Faithfulness | passive continuous augury |
| Haroistem's Phylactery of Faithfulness | passive continuous augury |
| Harp of Fingerbreaking | refers to base item harp of throbbing (cursed variant) |
| Harp of Questing | cursed: places a quest on the user when played |
| Hasp of Reloading | passive auto-reload once attached |
| Hastsezini's Lance of Fire | weapon strike only |
| Hasty Wheel | passive movement bonus |
| Hat of Command | cursed, passive |
| Hat of Difference | passive while worn (assumed class) |
| Hat of Fools | cursed, passive |
| Hat of Hairiness | cursed variant of hat of disguise |
| Hat of Hairlessness | cursed variant of hat of disguise |
| Hat of Headlessness | cursed variant of hat of disguise; passive gaze save bonus |
| Hat of Holding | passive extradimensional storage |
| Hat of Imprisonment | cursed trap; text too vague |
| Hat of Occupation | cursed, passive |
| Hat of Stupidity | cursed, passive |
| Hat of Stupidity | cursed, passive |
| Hawk Blowgun | weapon bonus only |
| Headdress of Peaceful Contact | passive |
| Healing Cap of Veluna | passive (doubles cure spells) |
| Health Amulet | passive; DM-defined |
| Heart of Hearing | passive (functions continuously) |
| Heart of Kazgaroth | passive (spells not forgotten) |
| Heart of Stone | cursed: petrifies user when activated |
| Heel of Reunion | passive |
| Hefiz's Superb Shiny | cursed, passive |
| Helm of Comprehending Languages and Reading Magic | passive |
| Helm of Opposite Alignment | cursed, passive |
| Helmseeker | ship ammunition only |
| Henry's Carpetbag of Holding | passive storage |
| Henry's Carpetbag of Holding | passive storage |
| Heward's Handy Haversack | passive storage |
| Heward's Mystical Organ | immobile artifact; song powers set by DM/random tables |
| Heward's Mystical Organ II | artifact with random stop-result table only |
| Hiatea's Net | thrown weapon (avatar item) |
| High Anvil of the Dwarves | passive crafting bonus |
| Hinge of Opening | passive once applied |
| Hinge of Shrieking | cursed, passive |
| Hold of Holding | passive extradimensional storage |
| Holy Hand of Bane | guardian construct, not usable |
| Holy Star of the Bright Desert | passive |
| Holy Terror Hockey Stick | weapon strike only |
| Holy Water | creation lore only |
| Horn of Bubbles | cursed; bubbles just happen when threatened |
| Horn of Change | artifact with only random tables, no named power |
| Horn of Change | artifact with only random tables, no named power |
| Horn of Hard Hearts | refers to base item horn of blasting (cursed) |
| Horned Mask | passive |
| Horseshoe of Flying | passive |
| Horseshoe of Luck | passive |
| Horseshoe of Petrification | curse that just happens |
| Horseshoe of Speed | passive |
| Horseshoe of a Zephyr | passive |
| Horseshoe of the Gray Waste | curse that just happens |
| Hourglass of Timekeeping | passive |
| House Boat | passive |
| Howling | weapon throw effect only |
| Hruggek's Javelins of Lightning | weapon strike only |
| Huitzilopochtli's Javelin | weapon strike only |
| Hunter Cloaks | passive |
| Hurricane Lamp | cursed trap, then lamp of long burning |
| Hwesta's Talisman of Memorization | lore only; passive talisman |
| Hwesta's Talisman of Memorization | lore only; passive talisman |
| Ice Box | passive (temperature dial) |
| Incandescent Blue Sphere | passive |

### Dúvidas registradas na leitura

| Item | Dúvida |
|---|---|
| Crutch of Lightning | Ship weapon 'similar to a wand of lightning'; 1 shot per use assumed from '20 shots' |
| Crystal Ball avec Clairaudience | Works like a standard crystal ball; its 3/day limit is not stated here |
| Crystal of the Ebon Flame II | 'Summon shades' may mean the Shades spell; random artifact powers not listed |
| Cubic Foot | Has 2d10 charges but text only states the cost for wall pieces |
| Cubic Yard | Refers to cubic foot; wall-absorbing and charges not restated |
| Cursed Pick of Earth Parting | Cursed, but digging is still a usable function |
| Daghdha's Club | Avatar's item; slaying blow left out as weapon strike |
| Dalamar's Bracelet | Unclear whether listed MR % is passive or only when invoked |
| Dane's Version | Base map of magic and illusions functions not described here |
| Daoud's Wondrous Lanthorn | Jacinth fuel cost missing in text; confusion said to need several prisms |
| Dart of Speaking | one-shot missile used for messages; kept as a function |
| Death Dart | really an animated guardian creature; kept the activation as a function |
| Death Rock of the Darad S'tin | text says 'rumored'; no frequency given |
| Diamond Orb of Tyche | lists named powers (gaseous form, x-ray vision...) but only as DM suggestions |
| Diirinka's Robe | 5 strands per day shared across the three types, so perDay left null |
| Doss | Protection from fire 10' radius not in lists; Protection from evil 10' radius class (bard) picked as Wizard |
| Doss | also has all abilities of the MacFuirmidh harp, not listed in text |
| Dragonnel-by-the-Cliff | text says 'shape change (like the wizard spell)'; may mean polymorph self |
| Drum of Menace | perDay 1 derived from '24 hours after drumming stops' |
| Dugal's Bagpipes of Fear | unclear if the three effects are separate or simultaneous; no frequency given |
| Dynamo of Flying | effects vary per dynamo; only fly assumed; cost scales with vessel tonnage |
| Earring of Paralysis | Hold Person is in both lists; Wizard chosen, text silent |
| Earth and Sea (Mudship) | ship powers; unsure the app wants vessel functions on the sheet |
| Ebon Skull | Animate Dead in both lists, Wizard chosen; turning good priests kept as an activated power |
| Egg of the Phoenix II | complex staged artifact; single summary function |
| Eidolon of Khalk'Ru | 2d4 total uses treated as charges (chargeCost 1) |
| Elvenstar | amplified spell casting needs lost incantations; left out |
| Emperor's Crown | helm powers named only by reference; no limits given |
| Erdlu Canteen | text says once per day but allows more up to 7/week; perDay left null |
| Eversmoking Pipe | charges only on non-permanent pipe; airy water and missile protection are automatic, left out |
| Extradimensional Safe | amulet's charge count not given |
| Eye of Donoagi | 'up to five times a day' may apply to the whole amulet, not just stone meld |
| Eye of Vecna II | water breathing and disease immunity read as passive; clairaudience frequency not given |
| Eyes of Charming | gaze works continuously while worn; listed as a function since it targets one per round |
| Face of Xenous | powers may be used only by Xenous herself rather than the owner |
| Feather Turban | Wind Shadow/Wind Carpet mapped to spells by name; text doesn't say 'as the spell' |
| Fextree Set | two pawns; unclear if once per day each |
| Fiery Brand of Masauwu | suggested powers, unlocked one by one by kills; frequency not given |
| Finder's Stone | destroyed artifact; wand charge costs not given |
| Finder's Stone | destroyed artifact; wand charge costs not given |
| Fire Pepper Talisman | how often the talisman creates peppers is not stated |
| Fist | commanded blow with extra damage; could be seen as a weapon-strike effect |
| Flute of Danger | number of creatures garbled in text ('1dH') |
| Fochlucan Bandore | unclear if each of the 4 song powers is 1/day or only one of them per day |
| Furyondy's Amulet | may trigger automatically on a cursed wearer rather than on command |
| Gas Pipes | refers to pipes of the sewers; creature type and count not stated |
| Gax's Sphere of Annihilation | control of the sphere may not belong on a spell sheet |
| Gem of Curing | 'once a day' may mean one use total per day, not each |
| Gem of Detection | each gem holds only one of the listed powers |
| Girdle of Armida | suggested powers; frequency not stated |
| Girdle of De'Rah | suggested powers; asterisks marking the active ones are missing in the text |
| Girdle of Priestly Might | word of recall only on the holy might variant; protection from evil treated as passive |
| Glowing Globe | 30% of globes are fixed continual light with no control |
| Glowing Globe II | some globes are fixed continual light with no control |
| Glowstone | recharge cost is 1 charge per charge transferred; beam needs the glowglory spell |
| Gnomewrecker | charge cost per use not stated |
| Goerl's Portable Canoe and Tackle Box | unfolding a boat may be better treated as non-spell utility |
| Goerl's Portable Canoe and Tackle Box | same as the other Goerl entry |
| Gold Ellipsoid | could map to Astral Spell; kept null |
| Golden Bell of Blasting | number of uses not stated; effectively a trap on the user |
| Golden Circlet of Greyhawk | frequency of summoning not stated |
| Golden Serpent Belt | unclear if activated or constant; Antimagic Shell not in lists |
| Hand of Vecna | monster summoning level not given; random/stress powers omitted |
| Hand of Vecna II | random major/minor powers from artifact tables omitted |
| Hands of the Healing Spirit | continual light frequency unclear (maybe also 1/day) |
| Harp of Discord | essentially a cursed harp; kept as play function since user chooses to play |
| Harp of Discord | essentially a cursed harp; kept as play function since user chooses to play |
| Headband of the Corusk Mountains | frequency/duration of the control effect not stated |
| Helm Bomb | spelljamming device, borderline as a character function |
| Hill Seed | thrown missile; could be treated as a weapon only |
| Holy Grail II | powers act automatically as need arises after a worthy knight drinks; may be passive |
| Hooded Crown | unclear if 'once a day' covers repulsion and fireball or only teleport; set 1/day on all three |
| Horn Bonnet | Dragon #205 version differs: Str 18/00 for 1 hour, 1/day; used Encyclopedia Magica numbers |
| Horn of Fog II | text very vague about how the escape works |
| Horn of Goodness/Evil | spell class not stated; chose Priest |
| Horn of the Tritons | the 1/day limit is shared by all three functions (bard kits 2/day) |
| Hsssthak's Mirror of Sight and Sound | refers to base item crystal ball with clairaudience |
| Humbaba's Glaring Eye | suggested powers only; flesh to stone mapped to wizard Stone to Flesh reverse; 'summon weather' mapped to Weather Summoning |
| Icon of Chemosh | contact-triggered artifact powers, may not be deliberately activated |
| Icon of Halav | chargeCost values are power points, not charges |
| Icon of Petra | text says 'Weather Control', mapped to Control Weather; chargeCost values are power points |

## Lote 5: Miscellaneous, parte 3 (2026-11-28)

758 itens sem `power.uses`, de "Incense of Meditation" a "Pipes of Panic" (ordem alfabética): 427 com funções (737 no total), 331 de fora.

### De fora (sem função ativável)

| Item | Motivo |
|---|---|
| Incense of Obsession | cursed incense; no usable function |
| Incense of Obsession | cursed incense; no usable function |
| Incubalum | plot device; hatches a random creature when cracked |
| Inkwell of Concealment | passive (ink turns invisible) |
| Internal Conjuration Engine | spelljamming ship propulsion fueled by potions |
| Invisible Sail | passive |
| Invulnerable Coat of Arnd | passive |
| Ioun Stones | passive (orbiting stones, effects by table) |
| Ipsissimo's Black Goose | autonomous guardian construct |
| Iron Anvil of the Armies | passive (smithing aid) |
| Iron Crown of the Bandit Kingdom | passive |
| Iron Heart | passive |
| Iron Shoe of Vidar | passive |
| Iron of Imprisonment | restraint; command word only opens it |
| Iron of Opening | restraint; victim can open it |
| Iron of Transference | power belongs to the shackled victim |
| Itzpixc's Collapsible Barrel | passive container |
| Iubadan's Cauldron | passive (turns stones to meat overnight) |
| Iuz's Cape | passive |
| Izanagi's Lance | weapon strike only |
| Jade Scepter of Defending | passive |
| Janean's Deck of Many Things | random card draws; no fixed power |
| Janean's of Many Things | random card draws; no fixed power |
| Jar of Preserving | passive container |
| Jasper Thunderhand's Handy Haversack | passive container |
| Jasper Thunderhand's Handy Haversack | passive container |
| Javelin of Distance | weapon only |
| Javelin of Lightning | weapon strike only |
| Javelin of Piercing | weapon attack (self-launching missile) |
| Jellaba of Concealment | passive (as cloak of elvenkind) |
| Jellaba of Eyes | refers to base item robe of eyes |
| Jellaba of Scintillating Colors | refers to base item robe of scintillating colors |
| Jewel of Attacks | cursed; passive |
| Jewel of Attacks | cursed; passive |
| Jewel of Attacks Upon the Owner | cursed; passive |
| Jewel of Flawlessness | passive |
| Jewel of Flawlessness | passive |
| Jewel of Obsession | cursed trap item |
| Joal's Glass of Preserved Words | passive reading aid (permanent comprehend languages) |
| Joal's Glass of Preserved Words | passive reading aid (permanent comprehend languages) |
| Joukahainen's Boat | passive |
| Joukahainen's Boat II | passive |
| Joukahainen's Golden Sledge | vehicle; fire breath belongs to the horse |
| Jug of Dyeing | passive |
| Kaftan of Ogrishness | cursed; passive |
| Kaldair Swiftfoot's Cloak | passive (deep pockets) |
| Kangaroo Pouch | passive container |
| Kathena's Pearl of Wisdom | passive: raises paladin's Wisdom |
| Kathena's Pearl of Wisdom | passive: raises paladin's Wisdom |
| Kereenyaga | fixed artifact rock; always-active effects; ceremonies DM-optional |
| Kerisis's Girdle of Femininity | lore only (cursed girdle) |
| Kerisis's Girdle of Femininity | lore only (cursed girdle) |
| Kettle of Fish | cursed: heating creates hostile flying fish |
| Key of Quinarost | automatic: acts as magic jar on owner's death |
| Key of Quinarost II | only opens a specific tower; lore |
| Key of Quinarost III | only opens a specific tower; lore |
| Key of Reunion | passive: points toward paired key |
| Khalid's Pouch of Accessibility | refers to base item pouch of accessibility |
| Khalid's Pouch of Accessibility | refers to base item pouch of accessibility |
| Khas | lore only (chess set) |
| Khenel's Philosopher's Egg | lore only |
| Khenel's Philosopher's Egg | lore only |
| Ki-Helm | spelljamming helm; propulsion only, no activatable power |
| Kite of Lightning | cursed: attracts lightning strikes on user |
| Kulgari (Path Bolts) | ammunition: homing bolts, attack only |
| Lacedonbane | weapon bonus only |
| Ladder of Climbing | passive: +50% climbing |
| Lamp of Continual Light | passive: constant light |
| Lamp of Darkness | cursed: automatic continual darkness |
| Lamp of Ignition | passive: lights automatically |
| Lamp of Infinite Burning | passive: burns without oil |
| Lamp of Long Burning | passive: burns without oil |
| Lamp of Long Burning II | passive: burns without oil |
| Lamp of Multichromaticism | passive: colored light |
| Lamp of Plant Growth | passive: sunlight for plants |
| Lamp of the Genies | genie prison; release terms vary per lamp (too vague) |
| Lamp of the Genies | genie prison; release terms vary per lamp (too vague) |
| Lance of Piercing | weapon bonus only |
| Larder of Holding | passive: preserving storage |
| Larmacian Holy Symbol | passive: extra spells and divination bonuses |
| Lasko's Magical | fountain; random effect tables only |
| Lasting Pipe | passive (long-burning pipe) |
| Law's Banner | passive morale aura while held |
| Leaf of Crumbling | cursed; no activatable power |
| Leather Apron | passive armor |
| Lei Kung's Drum | refers to base item Horn of Blasting |
| Lemmikainen's Belt | passive strength |
| Lens of Detection | passive while looked through (tracking, minute seeing) |
| Lens of Reflection | passive; reflects light spells automatically |
| Lens of Speed Reading | passive reading aid |
| Lens of Subtitles | passive translation |
| Lens of Transformation | fixed dungeon feature; triggers automatically |
| Lens of Ultravision* | passive vision aid |
| Lens of Valuation | passive appraisal tool |
| Lesser Dragonlance | weapon strike only |
| Libram of Constructs | construction manual; no activatable power |
| Libram of Gainful Conjuration | study tome (XP gain); no activatable power |
| Libram of Gainful Conjuration | study tome (XP gain); no activatable power |
| Libram of Golems | construction manual; no activatable power |
| Libram of Ineffable Damnation | study tome (XP gain); no activatable power |
| Libram of Keeping | lore only |
| Libram of Legends | cursed trap book; no activatable power |
| Libram of Ravenloft Golems | construction manual; no activatable power |
| Libram of Silver Magic | study tome (XP gain); no activatable power |
| Libram of Silver Magic | study tome (XP gain); no activatable power |
| Libram of Study | study tome (ability gain); no activatable power |
| Libram of Tedium | refers to base item Tome of Translation (cursed) |
| Libram of the Black Heart | lore and ritual instructions only |
| Libram of the Planes | study tome (plane travel); no activatable power |
| Lifejammer | spelljamming helm; passive power source |
| Light Blue Prism | passive (ioun stone) |
| Lighthouse | passive location beacon |
| Lightweight Equipment | passive weight reduction |
| Locket of Love | passive aura |
| Log of Burning | passive (unconsumed log) |
| Log of Repetitive Burning | passive (regenerating log) |
| Log of Rolling | refers to base item Log of Floating (cursed) |
| Lorloveim's Obsidian Mortar & Pestel | passive grinding tool |
| Lunar Brooch | passive: enhances light spells, operates continuously |
| Lute of Loot | cursed item: plays but only creates a loot curse |
| Lyre of Wounding | cursed item |
| Lyron's Harpsichord of Commanding | lore/plot item tied to Baron Lyron's curse |
| Lyron's Harpsichord of Commanding | lore/plot item tied to Baron Lyron's curse |
| Machine of Lum the Mad | artifact with only a random effect table |
| Machine of Lum the Mad II | artifact lore; powers left to DM / random tables |
| Mage Shot | catapult ammunition (weapon strike effects) |
| Mage Shot | catapult ammunition (weapon strike effects) |
| Mage Shot | catapult ammunition (weapon strike effects) |
| Magemask | passive: continuous magical sight while worn |
| Magic Missile Device | ship weapon powered by a caster's own spell |
| Magical Barding | passive armor bonus |
| Magical Battering Ram | passive ram attack bonus |
| Magical Chess Set | novelty: plays chess, no usable power |
| Magical Darning Needle | passive: knit at double speed |
| Magical Door | random door table, no item function |
| Magical Harpoon | weapon strike only |
| Magical Jettison II | passive ship weapon bonus |
| Magical Jettison II | passive ship weapon bonus |
| Magical Markers | passive: markers seen through membrane |
| Magical Mask | passive: continuous, involuntary sight |
| Magical Paddleboard | weapon strike only |
| Magnificent Mattress | passive: sleep effect when lying on it |
| Malgari (Bolts of Deprivation) | weapon strike only (bolts) |
| Mantle of the Mundane | passive |
| Map of Distortion | cursed item |
| Map of Misleading | cursed item |
| Marble of Quarry | cursed item |
| Marbol's Chess Set | lore: Marbol's self-animating guardian pieces (NPC item) |
| Marion's Robe of Blending | cursed robe, passive |
| Mark's Scarab of Protection | passive save bonus / drain absorption |
| Mark's Scarab of Protection | passive save bonus / drain absorption |
| Maroon Star | passive (ioun stone) |
| Marv's Necklace of Memory Displacement | cursed, passive |
| Marv's Necklace of Memory Displacement | cursed, passive |
| Mask of Magic | passive (involuntary magical sight) |
| Mask of Memory | passive (extra memorized spells, infravision) |
| Mask of Scowling | refers to base item mask of disguise |
| Mask of Smiling | refers to base item mask of disguise |
| Masterful Muffler | passive (blocks sound while worn) |
| Masthead of Durability | passive |
| Mattock of the Titans | tool/weapon use only |
| Maul of the Titans | tool/weapon use only |
| Mazrikoth's Scarab of Death | lore; no activatable power for the wearer |
| Mazrikoth's Scarab of Death | lore; no activatable power for the wearer |
| Medallion of EST | passive (joke item, Cha penalty) |
| Medallion of Missile Attraction | refers to base item medallion of ESP |
| Medallion of Projection | refers to base item medallion of ESP |
| Medallion of Steadiness | passive |
| Medallion of the Arctic | passive |
| Medallion of the Mirror | passive (charges spent automatically) |
| Meginjarder | passive (strength belt) |
| Mellifleur's Robe of Stars | refers to base item robe of scintillating colors |
| Mephistopheles's Fork | weapon strike only |
| Mezin's Skull | lore; powers belong to the attached kuei |
| Mhzentul's Runes | lore/spellbook; no activatable power |
| Midnight Slasher's Boots | passive |
| Midnight Slasher's Cloak | passive |
| Mighty Servant of Leuk-o II | artifact with random power tables only; no named power |
| Minionions of Set | cursed food, no activatable power |
| Mirror Mask | passive (gaze reflection and immunities) |
| Mirror of Duplication | trap: hostile duplicate of any viewer |
| Mirror of Fear | trap: viewers save or flee |
| Mirror of Images | trap: imprisons viewers as images |
| Mirror of Opposition | trap: hostile duplicate of any viewer |
| Mirror of Opposition | trap: hostile duplicate of any viewer |
| Mirror of Reflecting | passive (shows true appearance) |
| Mirror of Reversal | fixed portal to a DM-designed area |
| Mirror of Simple Order | trap: polymorphs viewers |
| Mirror of Sophistication | curse that just happens (beard) |
| Mirror of Spirit Seeing | passive, constantly in effect |
| Mirror of Vanity | trap: viewers save or stare for an hour |
| Moccasins of Free Movement | passive |
| Moloch's Whip | weapon strike only |
| Monkey Head Talisman | passive (learn maneuvers while worn) |
| Morgan's Horse Barding | passive AC bonus |
| Mug of Warming | passive |
| Muzzle of Mauling | cursed: enrages the creature |
| Myl's Mouse Chariot | passive (expands when a mouse is harnessed) |
| Myl's Mouse Chariot | passive (expands when a mouse is harnessed) |
| Myrkul's Tablet of Fate | passive spell reflection; plot item |
| Myste's Stone of Mixed Luck | passive luck bonus/penalty |
| Myste's Stone of Mixed Luck | passive luck bonus/penalty |
| Mystical Brown Coating Box | passive (coats objects placed inside) |
| Mythic Muskmelon | food; no activatable power |
| Nail of Silence | passive (silent spikes) |
| Necklace of Adaptation | passive |
| Necklace of Adaptation | passive |
| Necklace of Air Breathing | passive; harmful to air breathers |
| Necklace of Almor | curse that triggers on death |
| Necklace of Bad Taste | passive aura; possibly cursed |
| Necklace of Elegance | passive |
| Necklace of Greed | passive protection +1 with curse |
| Necklace of Harmonia | artifact with only random cataclysm table |
| Necklace of Memory Enhancement | passive |
| Necklace of Night Seeing | passive infravision |
| Necklace of Petrification | refers to base item necklace of glittering; cursed |
| Necklace of Protection | passive AC/save bonus |
| Necklace of Strangling | curse |
| Necklace of Strangulation | curse |
| Necklace of Strangulation | curse |
| Necklace of Ugliness | passive protection with curse |
| Necklace of Ulutiu | lore only |
| Necklace of Water Breathing | passive water breathing |
| Needle of Death | curse |
| Needle of Sewing | passive |
| Nemean Lion Skin | passive damage reduction |
| Net of Fishing | passive (oversized fishing net) |
| Net of Landing | automatic fall protection, no command word |
| Net of Sneering | talking net; no usable function |
| Never Empty Quiver | passive (unlimited ammunition) |
| Neverending Barrel of Grog | passive (unlimited grog from tap) |
| Neverending Barrel of Salt Pork | passive (100 lb salt pork per day) |
| Ngona | text too vague (DM-chosen minor power) |
| Nightcap of Sleep | curse |
| Nightcap of Vision | passive infravision |
| Niord's Great Trident | weapon; refers to tridents of fish command and submission |
| Nithian Monolith | fixed structure with random side-effect table |
| Nithian Standard | passive troop aura by random table |
| Noj's Bag of Misplacing | random item draw; no defined power |
| Noj's Bag of Misplacing | passive: bag that randomly misplaces items |
| Noj's Claw of Magic Exchange | strike effect: swaps spells with a victim who fails a save |
| Noj's Claw of Magic Exchange | strike effect: swaps spells with a victim who fails a save |
| Noseeum Amulet | passive |
| Not-So-Funny Funhouse | passive trap (mirror of opposition) |
| O-Wata-Tsu-Mi's Jade Trident | weapon strike only |
| Obsidian Horseshoe | passive |
| Ointment Tanning | cursed dye, no useful function |
| Ointment of Scarring | cursed: inflicts damage |
| Omelet of the Planes | joke item, no activatable power |
| Onyx and Steel Mobile | passive: fear on onlookers |
| Orange Cube | passive |
| Orb of Alignment | passive: glows with alignment of toucher |
| Orb of Distant Viewing | joke item: only curses viewer with laughter |
| Orb of the Black Swamp | inert, lore only |
| Orbus | living spelljamming helm, no activatable power |
| Orcish Amulet | passive bonuses |
| Oven of Heating | passive |
| Paddleboard of Wondrous Transformation | weapon strike only |
| Pale Green Ellipsoid | passive spell absorption |
| Pale Lavender Spindle | passive |
| Palm Sign Amulet | lore; beam vs. efreeti and fire resistance are automatic |
| Pan of Cooking | passive |
| Pan of Spicing | passive |
| Paper of Writing | passive |
| Parchment of Looping | reusable scroll surface; spells written vary |
| Parchment of Selective Reading | passive |
| Passage Device | text too vague |
| Pearl of Protection from Fire | passive (fire resistance) |
| Pearl of Ultimate Wisdom | cursed poison, no activatable power |
| Pearl of Wisdom | passive |
| Pearl of Wisdom | passive |
| Pearl of the Sirines | passive (water breathing, movement) |
| Pearl of the Sirines | passive (water breathing, movement) |
| Pearly White Prism | passive ioun stone |
| Pegleg of Walking | passive |
| Pen of Excellence | passive writing abilities |
| Pen of Swift Writing | passive |
| Pen of Truth | passive |
| Periapt of Foul Rotting | curse |
| Periapt of Health | passive |
| Periapt of Proof Against Poison | passive save bonus |
| Periapt of Proof Against Sound | passive save bonus |
| Periapt of Prophecy Protection | passive |
| Periapt of Protection from Vampiric Ixitxachitl and Lacedons | passive ward |
| Periapt of Wound Closure | passive |
| Periapt of Wound Closure | passive |
| Persana's Trident | weapon strike only |
| Philosopher's Egg | laboratory aid, no activatable power |
| Phylactery of Bravery | passive bonuses |
| Phylactery of Faithfulness | passive |
| Phylactery of Long Years | passive |
| Phylactery of Monstrous Attention | curse |
| Phylactery of Righteousness | passive attack bonus |
| Pick of Proficiency | passive |
| Pick of Strumming | passive |
| Pigment of Longevity | crafting component, no activatable power |
| Pillow of Regeneration | passive |
| Pin of Communication | passive while worn |
| Pink Ellipsoid | passive ioun stone |
| Pink and Green Ellipsoid | passive spell absorption |
| Pipe of Puckering | curse |
| Pitchfork of Penetration | weapon strike only (pull from Ethereal on hit) |
| Plague Scepter | weapon strike only (mold plague on hit) |
| Planar Fork | focus for a plane shift spell cast by the user; no power of its own |
| Planetary Locator | passive (tracks bodies automatically) |
| Plumastone | passive (+2 attack, +3 damage) |
| Poison - Ointment | cursed consumable (poison instead of blessing) |
| Pole of Exaggeration | curse that happens on hooking; refers to base item pole of angling/monster fishing |
| Pool Helm | spelljamming helm power source; passive |
| Pool of Tears | location with random drink table |
| Poor Tent | cursed tent; dream effect happens passively |
| Porcupine Quill | cursed item (turns into attacking porcupine) |
| Porpherio's Garden | location lore |
| Portable Hole | container |
| Portable Shadow | passive concealment patch |
| Portrait of Longevity | creation ritual / passive life extension |
| Poseidon's Trident | weapon strike only |
| Pot of Plant Protection | passive |
| Pouch of Accessibility | container |
| Pouch of Accessibility | container |
| Pouch of Holding | container |
| Pouch of Protection | passive damage absorption |
| Pouch of Security | passive alarm |
| Practical Yoke | cursed; refers to base item yoke of obedience |
| Prismal's Block and Tackle | passive |
| Prismal's Fish Hooks | passive |
| Prismal's Grappling Hook | lodges automatically; command word only releases it |
| Prismal's Holy Symbol | passive spell/turning enhancements |
| Prismal's Pitons | passive; command word only releases them |
| Prosthesis | passive |
| Protection Pouch | passive |

### Dúvidas registradas na leitura

| Item | Dúvida |
|---|---|
| Invulnerable Coat of Arn | text lists invisibility and double speed as abilities without frequency or activation detail |
| Ionian | "healing" spell unspecified; spell turning left out as passive (as ring) |
| Iron Flask of Tuerny the Merciless | "stone-flesh" could mean flesh to stone |
| Ivory Plume of Maat | "suggested powers"; no frequency given; repair may be Mending |
| Ivy Bracelet | plant control and speak with plants may be continuous while worn |
| Jacinth of Inestimable Beauty | "paralyzation" may be the wizard spell Paralyzation; detect traps frequency unknown |
| Jewel of Neverwinter | one item for nine gem types: each gem emits only its own spell; spell blocking left out as reactive |
| Jug of Jade | text does not say whether it refills like the jug of jesting |
| Kantele | avatar-only artifact; summon and sleep are one playing |
| Karathoth's Jewel | facets (1d3+4) treated as charges, 1 per duplicate |
| Key of Entrance | text gives 25 charges but not cost per use; assumed 1 |
| Key of Silence | used by striking (attack roll); kept as activated use |
| Key of Unlocking | charges inferred from 'functions as key of opening in all respects' |
| Khurgorbaeyag's Whip | avatar item; strike symbol effect left out |
| Kybal's Cord | each cord has an unknown mix of knots |
| Lamp of Summoning | 20 total appearances treated as charges |
| Leaf of Colors | '3 races per day' limits races, not uses; perDay left null |
| Lens of Remote Viewing | continuous sensor after attunement; may be considered passive |
| Lizardskin Bed | charm person is automatic on each target, folded into effect rather than a separate function |
| Loki's Boots | only names powers (water walking, flying); kept those two, speed/traveling treated as passive |
| Luck Charm | Wish count depends on the charm's strength roll (1 or 2) |
| MacFuirmidh Cittern | Text says one of the four extra songs per day; spell class for protection from evil chosen as Wizard |
| MacFuirmidh Harp | Also has the three Fochlucan harp songs, not named in this text; 'playable once a day' read as perDay 1 |
| Manas | Each goblet probably has only one of the three functions |
| Map of Illusions and Traps | Disarm trap inferred from 'functions as both' map types |
| Map of Mapping and Illusions | Functions taken from the base map of illusions entry; text only names the base map |
| Mask of Bachraeus | text says detect magic or 'stone to flesh' costs 1 Str; assumed it means flesh to stone |
| Maybel's Insect Charm | number of applications not stated |
| Medallion of Faith | unclear if once per day is each power or one of them; detect evil may be passive |
| Medegian Bracelet of Lost Ships | raise cost varies 1-6 charges by size, so chargeCost left null |
| Milenian Scepter | chargeCost is power points (380 PP, recharges 20/turn), not charges |
| Miraculous Mistmaker | recharge needs 24 h, effectively once per day; perDay left null |
| Mirror of Enlightenment | combines three spells; only Know Alignment linked (class arbitrary) |
| Monkey Fist of Ha'chao | planar call has no frequency in the text |
| Monocle of Bagthalos | true seeing is constant (left out); 2 random detection powers from artifact table not listed |
| Musical | a Dispel Silence spell exists but text only says dispel a silence effect; left null |
| Naga Crown | detect invisibility frequency not stated (taken as at will); spell turning left out as passive |
| Nanorion | no uses or limits given; unclear if consumed |
| Necklace of Lilith | ruby gives one of the three cures once per day in total, not each |
| Necklace of Mystic Eidolons | resembles project image but text does not name the spell |
| Nest of Eyes | text gives 30 charges but not cost per vision; assumed 1 |
| Nithian Ankh | each ankh has only one of the listed powers, once |
| Noj's Necklace of Not-so-Smart Missiles | cursed: missiles return to thrower; kept as function anyway |
| Noj's Necklace of Not-so-smart Missiles | cursed: missiles return to thrower; kept as function anyway |
| Obsidian Man of Urik | powers used by the circlet's controller; each use permanently drains 1 hp (statue's) |
| Ollamh Harp | spell classes for control weather/fire storm chosen as Priest (text silent) |
| Orb of Dragonkind II | text says 'image interrogation'; mapped to Imago Interrogation |
| Orb of Holiness | sleep by touch frequency not stated |
| Paralyzation Dust | number of uses not stated |
| Peaceful Periapt of Pax | No frequency given; 'calm others' has no exact spell match; 'true sight' mapped to True Seeing |
| Pearl of Power II | Stationary clan relic in a grotto; powers listed without frequency; Cure Blindness vs Cure Blindness or Deafness |
| Pedestal of Blyphian | Fixed platform used by standing on it; diamond version: 2d6 dmg, art of dragons below ancient, 1d6 hours |
| Pictish Bag of Fiends | Number of uses not stated |
| Pipes of Panic | Refers to wand of fear; spell not named, so left null |
| Pipes of Speaking | 3/day outdoors or 1/day indoors, whichever comes first; perDay set to 3 |
| Plasma Lance | 7 total discharges treated as charges (chargeCost 1) |
| Plasma Lancet | uses/limits taken from plasma lance ('corresponds in all ways') |
| Poker of Summoning | also 'functions as a poker of fire control in all respects' (control fire 3/day) – not listed since text only refers to base item |
| Prismal's Whetstone | 100 uses treated as charges (chargeCost 1) |

## Lote 6: Miscellaneous, parte 4 (2026-11-28)

761 itens sem `power.uses`, de "Psionic Dampener*" a "Wind Howdah" (ordem alfabética): 429 com funções (795 no total), 332 de fora.

### De fora (sem função ativável)

| Item | Motivo |
|---|---|
| Psionic Dampener* | passive restraint on psionicists |
| Puchan's Golden Lance | weapon strike only |
| Pulsing Red Star | passive save bonus |
| Pump Helm | spelljamming helm; ship propulsion only |
| Pure White Octahedron | passive Charisma bonus |
| Purpose Whip | weapon strike only |
| Pyramid Energy | campaign power source requiring a collector; not a carried item |
| Quill of Erasing | cursed; erases scrolls when touched |
| Quill of Longwriting | passive (never needs ink) |
| Quill of Scribbling | cursed; writes gibberish |
| Quill of Swift Writing | passive (writes twice as fast) |
| Quill of Truth | passive |
| Quirk* | random quirk tables for other items |
| Quirk* | random quirk tables for other items |
| Quiver of Ehlonna | storage container |
| Quiver of Returning | passive |
| Quiver of Wrong Returning | passive / cursed |
| Rabbit's Foot | passive save bonus |
| Racial Enhancements* | general rules for racial items |
| Radiant Helm | spelljamming helm; ship propulsion only |
| Raistlin's Cursed Money | curse that just happens |
| Rakasta Tea | refers to base item: potions |
| Rake of Tracking | cursed |
| Rapture Weed | narcotic plant; no activatable power |
| Razor of Close Shaving | passive (+1 Cha after shaving; small knife) |
| Red Chariot of Agni | vehicle; heat aura always on |
| Red Mirror | false prophecy / curse; no usable function |
| Refilling Dart | passive: creates 1d20 darts per day |
| Reptilebane | weapon bonus only |
| Returning Penny | passive: returns to hand |
| Revolving Door | trap door; command word only makes it a normal door |
| Ricking Gong | cursed: striking puts user to sleep |
| Rift Spanner | huge stationary plot device |
| Robe of Blending | passive (cursed Ravenloft robe of blending) |
| Robe of Blending (Agitater) | passive camouflage while worn |
| Robe of Blending (Agitator) | joke cursed item: harms wearer |
| Robe of Blending II (3-speed) | joke cursed item: harms wearer |
| Robe of Eyes | passive |
| Robe of Holding | passive storage |
| Robe of Powerlessness | cursed |
| Robe of Powerlessness | cursed |
| Robe of Protection | passive AC |
| Robe of Repetition | passive chance to recast |
| Robe of Serration | cursed |
| Robe of Veluna | passive |
| Robe of Vermin | cursed |
| Robe of Vermin | cursed |
| Robe of Warmth | passive |
| Robe of the Archmagi | passive |
| Rope of Constriction | cursed |
| Rose of Forgetfulness | hazard, no activatable power |
| Rose of Ravenloft | curse that just happens |
| Ruby, Turquoise, and Emerald Mobile | stationary object; triggers when touched |
| Rudder of Guidance | passive ship equipment |
| Rudder of Guidance II | passive ship equipment |
| Rudder of Maneuverability | passive ship equipment |
| Rudder of Maneuverability II | passive ship equipment |
| Rudder of Propulsion | passive ship equipment |
| Rudder of Propulsion II | passive ship equipment |
| Rudder of Speed | passive ship equipment |
| Rug of Mothering | joke item, no activatable power |
| Rug of Smothering | cursed |
| Rug of Smothering | cursed |
| Rutterkin Snap-Tong | weapon only |
| Sabbard of Holding | passive storage |
| Sacred Bundle | passive |
| Saddle of Secure Riding | passive |
| Saddle of Stability | passive |
| Saddle of Taming | passive while on the mount |
| Saddle of the Spirit Horse | passive: animates on the horse's death |
| Safety Bottle | passive (glassteel bottle) |
| Safety Net | passive feather fall net |
| Sail of Maneuverability | passive maneuverability bonus |
| Sandals of Speed | passive movement bonus |
| Sargasso Detector | passive: always senses sargassos |
| Sash of Fire Resistance | passive fire immunity/resistance |
| Sash of Heat Endurance | passive save bonus and heat tolerance |
| Sash of Immolation | curse that just happens |
| Saw of Mighty Cutting | mundane-use tool, no activated power |
| Saw of Snoring | curse that just happens |
| Saw-Toothed Glaive | weapon strike only |
| Saxon Violin | no known effect |
| Scabbard of Poison | weapon-strike effect: poisons blade automatically on draw |
| Scarab of Death | curse that just happens |
| Scarab of Pest Protection | passive |
| Scarab of Protection | passive: absorbs curses automatically |
| Scarab of Protection II | passive save bonus and absorption |
| Scarab of Uncertainty | passive |
| Scarab of Venom | weapon-strike effect: poisons the blade |
| Scarlet and Blue Sphere | passive ioun stone |
| Scepter of Defense | passive bonuses / parrying in combat |
| Scepter of Light | refers to base item scepter of power; light is a curse |
| Scepter of Truth | passive: affects anyone touching it |
| School Cap | passive save bonus |
| Scorpion Crown | curse only, no practical power |
| Scorpion Ward | passive household ward |
| Scythe of Pain | weapon strike only |
| Sea Dew | crafting component, lore |
| Seal of Vigor | passive healing bonus |
| Seed of Wealth | text too vague |
| Sehanine's Gown | passive (as cloak of displacement) |
| Self-Protecting | refers to base item parchment of looping; trap is a curse |
| Semekhtet Barge | vehicle; refers to base item undersea boat |
| September Horn | refers to base item horn of plenty |
| Series Helm | spelljamming helm, no activated power |
| Serpé's Belt of Swimming | passive |
| Serpé's Belt of Swimming | passive |
| Shahpesh's Incense of Obsession | delusion effect on its owner; no usable function |
| Shahpesh's Incense of Obsession | delusion effect on its owner; no usable function |
| Shalandain's Boots of Starstriding | passive |
| Shalandain's Boots of Starstriding | passive |
| Shard of Shielding | passive (ring of protection +2, fire and cold resistance) |
| Sheath of Frogs | curse that just happens |
| Shell of Protection from Sharks | passive (always-on circle when worn) |
| Ship Rake | refers to base item rake of retrieval; curse |
| Ship's Wheel of Maneuverability | passive |
| Shoe of Fharlanghn | passive |
| Shoe of White Bronze | passive |
| Shovel of Gravedigging | refers to base item shovel of digging; curse |
| Shovel of Internment | curse that just happens |
| Shuriken of Returning | weapon only |
| Sickle of Lycanthropy | weapon strike only |
| Signaling Crystal | no activatable power (signaling device) |
| Silent Purse | passive |
| Silk Coverlet of Warmth | passive |
| Silver Arm of Ergoth | passive (regeneration) and forging lore |
| Silver Arm of Ergoth II | passive (regeneration) and forging lore |
| Silver Crown of Veluna | passive (protection from evil aura, Wisdom bonus) |
| Silver Sphere | passive |
| Silvery Mirror Cube | passive |
| Skain's Satchel | passive |
| Skates of the Roller Hoopers | passive |
| Skull Mask | passive |
| Skull Mask II | passive |
| Sling Bullet of Impact | weapon strike only |
| Sling of Seeking | weapon only |
| Slingstone of Pulverizing | weapon strike only |
| Slippers of Dancing | refers to base item boots of dancing (curse) |
| Slippers of Drinking | curse that just happens |
| Slippers of Kicking | weapon/passive |
| Slippers of Slowness | curse that just happens |
| Slippers of Soft Movement | passive (like boots of elvenkind) |
| Slippers of Spider Climbing | passive while worn |
| Smoke Detection Candle | passive alarm |
| Snake Necklace | passive immunity |
| Snare Drum | cursed; refers to base item bass drum |
| Snowshoes of Speed and Traveling | passive movement |
| Soap of Abrasion | cursed; no usable function |
| Socks of Dryness | passive |
| Socks of Sweating | cursed; passive fire resistance then curse |
| Soft Black Rectangle | passive save bonus |
| Soft-Boiled Egg | refers to base item hard-boiled egg |
| Soul Gem | hostile trap device; not user-activated |
| Spade of Colossal Excavation | digging tool; no activated power |
| Species Enemy Medallion | passive warning |
| Spell Mirror | passive automatic deflection |
| Spelljammer Helm | ship propulsion device; no activated spell-like power |
| Spelljamming Ram | passive ship weapon bonus |
| Sphere of False Calling | cursed; random alarms |
| Sphere of Warning | passive alarm |
| Spider's Boots of Stealth | passive (as slippers of spider climbing, thief bonuses) |
| Spirit Hut | passive location benefits |
| Spirit Mask | passive spellcasting boost |
| Spoon of Eating | passive |
| Spoon of Mixing | passive bonus to potion mixing |
| Spoon of Sticking | cursed |
| Spyglass | passive viewing |
| Square Wheel | passive |
| Stairs of Breaking | cursed; refers to base item stairs of ascending/descending |
| Stairs of Judgment | cursed; refers to base item stairs of ascending/descending |
| Standing Stones | ceremonial site amplifier; no power of its own |
| Star of Celene | passive reaction bonus |
| Stick of Standing | passive |
| Stirrups of Horsemanship | passive proficiency |
| Stone of Cold Immunity | passive absorption |
| Stone of Continual Light | passive light source |
| Stone of Everburning | passive heat |
| Stone of Good Luck | passive luck bonus |
| Stone of Good Luck | passive luck bonus |
| Stone of Silence | passive: silence permanently cast on the stone |
| Stone of Weight | cursed item; just happens |
| Stone of Weight | cursed item; just happens |
| Stone of the Well | passive: works when placed in a well |
| Storm Rider of the Gearnat Sea | passive ship enchantment |
| String of Attachment | passive anti-theft tether |
| Stun Bolt | weapon strike only |
| Sulmish Robe of Magical Enhancement | passive: protection and extra spell slots |
| Sumbar Oracle | fixed location (oracle well), not a carried item |
| Sunbolt | weapon only |
| Sundial of Timekeeping | passive |
| Surya's Chariot | deity vehicle; lore only |
| Svirfnebli | weapon strike only |
| Sweet Onion | no activatable power |
| Table of the Elements | cursed: creates hostile elementals instead of food |
| Talisman of Chaos Supreme | refers to base item talisman of lawfulness |
| Talisman of Memorization | passive |
| Talisman of Orcas | passive turning penalty |
| Talisman of the Griffon | passive |
| Talisman of the Sphere | passive control bonus for sphere of annihilation |
| Tangle of String | cursed item |
| Tapestry of Disease Warding | passive |
| Tar's Whip +2, +3 vs. Chaotic Creatures | weapon bonus only |
| Tar's Whip Chaotic Creature | weapon bonus only |
| Tarot Deck of Many Things | random card-draw effects only (like deck of many things) |
| Tart of Accusation | curse that just happens |
| Tart of Enticement | curse that just happens |
| Tathlum | thrown weapon, single use |
| Tea Set of Skill and Grace | passive proficiency bonus |
| Tea of the Zhakar | poisonous drink, no magical function |
| Teeth of Dalhvar-nar | powers left to the DM |
| Teleportation Arches | construction manual; arches teleport passively |
| Telescope of Fantastic Vision | cursed; refers to base item telescope of true vision |
| Temperature Bottle | passive |
| Ten-Penny Nail | cursed; refers to base item nail of securing |
| Tenser's Tantalus | passive floating carrier |
| Tent of Captivity | cursed; refers to base item tent of luxury |
| Tent of Warning | refers to base item polychromatic tent |
| The Biting Whetstone | passive |
| The Dragon Bellows | passive forge bonus |
| The Globe or a Million Wrongs | spirit container, no activatable power |
| The Silver Tongs | passive |
| The Stronghold Anvil | passive forge bonus |
| Thor's Magical Gloves of Power | passive strength bonus |
| Thread of Aging | curse that just happens |
| Throne of Death | cursed |
| Throne of Incineration | cursed |
| Throwing Iron | thrown weapon only |
| Throwing Star of Ojy-Du | weapon strike only |
| Thuba's Efreeti Bottle | lore only; refers to base item efreeti bottle |
| Thuba's Efreeti Bottle | lore only; refers to base item efreeti bottle |
| Tiger Cloak of Chalyik | passive reaction bonus and automatic berserk |
| Timberbane's Clockwork Chopper-Ripper | weapon only |
| Tiny Hands Pouch (Magic Bag) | passive proficiency bonus |
| Torc of Stability | passive |
| Torloch's Saddle of Comforts | container of other magic items (each works as its own item) |
| Torque of the Goddess | passive |
| Travel Stone | lore; psionic wild talent from random table, gate use not described |
| Tree of Malice | fixed tree; fruit effect is a hazard |
| Tree of Unending Lamentation | fixed tree; aura hazard |
| Tree of Venom | fixed tree; poisonous fruit hazard |
| Tree of the Ravenous | fixed tree; fruit effect is a hazard |
| Tribal Lance | weapon; fear is automatic |
| Trick Door | fixed door opened by knock code |
| Trident of Elemental Death | passive weapon bonus |
| Trident of Fish Control | weapon strike only |
| Trident of Submission | weapon strike only |
| Trident of Yearning | cursed weapon |
| Trollflower Seed | passive |
| Troppenribb's Goggles | passive |
| Tub of Fat | cursed |
| Turret | passive |
| Tvashtri's Golden Robe | passive |
| Tzolo's Guardian | creature, not a usable item |
| Udo's Belt of Flying | text too vague (works with a rider, no activation) |
| Udo's Belt of Flying | text too vague (works with a rider, no activation) |
| Ultimate Helm | powers from random tables only |
| Uluth'gak's Gythka | passive weapon bonus |
| Uluth'gak's Gythka +2 | passive weapon bonus |
| Undead Bottle | cursed |
| Underwater Boat | vehicle, no activated power |
| Underwater Chariot | vehicle, no activated power |
| Unnecessary Violin | passive |
| Urn of Curses | cursed |
| Urn of Water Purification | passive |
| Utensil of Cleanliness | passive |
| Utensil of Etiquette | passive |
| Utensil of the Cultured Palate | passive |
| Vainamoinen's Belt | passive: cloud giant strength |
| Vainamoinen's Boat | passive |
| Vainamoinen's Sledge | passive |
| Vainamoinen's Tears | lore only |
| Vampire Sheath | lore/plot: Immortal prison, no usable function |
| Veil | passive |
| Vest of Attraction | cursed, passive |
| Vest of Missile Protection | passive |
| Violets of Pain | natural poison flower, no activatable power |
| Violin Rack | refers to random violins, no function given |
| Vladium's Fabulous Equine Brush | no activatable power |
| War Bonnet | passive |
| War Paint | passive AC bonus once applied |
| War Shirt | passive |
| Warfu Stone | random table of passive boons |
| Warming Cauldron | passive: heats contents |
| Warmth Stone | passive: warms when held |
| Water Elemental Slayer | weapon strike only |
| Watertight Container | passive |
| Wax of Careful Hearing | passive save bonus |
| Wax of Hearing | cursed, passive |
| Wax of Waning | cursed, passive |
| Weightless Item* | passive |
| Well of All Heals | fixed location; heals those who bathe |
| Well of Dreams | fixed location; random tables only |
| Well of Many Worlds | works passively like a portable hole |
| Wemick's Cane of Striking | weapon strike only |
| Wemick's Cane of Striking | weapon strike only |
| Wheel of Floating | passive |
| Wheel of Fortune | random table only |
| Wheel of Keening | passive weapon bonus |
| Wheel of Misfortune | random table only |
| Whip of Feathers | weapon strike only |
| Whip of Frost, Fire, and Fear | weapon strike only |
| Whip of the Furies | weapon strike only |
| Whistle of Deafness | refers to base item whistle of training (cursed) |
| White Cloak of Charming | passive |
| Winch of Power | mechanical tool; command word only fixes it in place |
| Wind Fire | refers to base item staff of wizardry |
| Wind Howdah | passive levitating vehicle |
| Wind's Club | weapon strike only |
| Window of Peeping | refers to base item Window of Spying |
| Window of Visiting | refers to base item Window of Peeping (cursed) |
| Wings of the Rakers | refers to base item Wings of Flying; other benefits passive |
| Wizard's Key | passive |
| Wizard's Robe | passive (casting bonus) |
| Wolfspaw | passive aura |
| Wondrous Writing Set | passive proficiency bonus |
| Woodland Shoes | works when worn (passive) |
| Woodworker's Tools of Dyvers | passive crafting bonus |
| X | cursed tent; refers to base item Tent of Dew |
| Yama's Robe | passive |
| Yin-Yang Mirror | passive trap effect |
| Yoke of Boar Harnessing | passive |
| Yoke of Irritation | cursed, no activatable power |
| Yoke of Underwater Action | passive |
| Zadore's Poison Sheath | passive; weapon strike only |
| Zadron's Pouch of Wonders | random grab bag; powers belong to drawn items (random tables) |
| Zen's Banner | passive aura |
| Zen's Banner | passive aura |
| Zinzerena's Cloak | passive |
| Zither of Zombie Protection | refers to base item Zither of Zombie Control (cursed) |
| Zoster of Zoophobia | refers to base item Zoster of Zeal (cursed) |
| Zwann's Irrigation Can | passive once buried |
| Zwann's Irrigation Can | passive once buried |

### Dúvidas registradas na leitura

| Item | Dúvida |
|---|---|
| Psychometron of Nerad | psionic disciplines powered by PSPs, not charges |
| Pyramid Energy | could be listed as point-cost uses (healing 2 pts/hp, control statue, etc.) |
| Quaal's Mystical Feather Token | triggers automatically when wet; kept as a usable function |
| Quaal's Mystical Feather Token | triggers automatically when wet; kept as a usable function |
| Queen Ehlissa's Marvelous Nightingale | uses/day not stated for detect evil and speak with animals; 1-4% cumulative possession risk per use |
| Queen's Eye | spell mappings for beholder-style rays (flesh to stone, slow, cause wounds) approximate |
| Rainbow Scarf of Sinbad | artifact 'suggested powers'; frequencies not given |
| Rainbow Spindle | 1 charge per use assumed |
| Red Pearl | 'cure 10 hp a day' read as one 10-hp cure per day |
| Regalia of Might | random artifact table powers omitted; Animate Dead class (Wizard) is a guess |
| Regalia of Might | frequency not given for most powers (perDay null); 'Paralyzation' left as non-spell; pieces/sets prefixed in names |
| Rhun's Horned Cloak | bull form kept as non-spell since limited to one form |
| Robe of Stars | text only says the robe 'enables' astral travel; unclear if activated |
| Robe of Useful Items II | text lists contents only; assumed patches like robe of useful items |
| Rudra's Box of Cloning | 'works only 50 times' treated as 50 charges |
| Scarab of Enraging Enemies | text gives no charges |
| Scarab of Insanity | 1 charge per use implied, not stated |
| Scarab of Insanity | 1 charge per use implied, not stated |
| Scarab of Venom | activated 2/day blade poison; treated as weapon-strike effect |
| Scepter of Life | text garbled; 'restore hit points at will' is vague |
| Scepter of the Forgotten City | text reads '1d6-4 days', assumed 1d6+4 |
| Seat of Bane | evil sitters only; one power at a time besides ESP; no charges |
| Sebastian's Chime of Opening | base chime charges not stated in text |
| Sebastian's Chime of Opening | base chime charges not stated in text |
| Serpent Belt | remote sight/hearing may be always-on rather than activated |
| Shadow Belt | artifact 'suggested powers'; no frequency given; immunity is passive |
| Shadow Cloak | plain 'darkness' is not in the spell lists; left spell null |
| Shakuhaci of Peace | Pacify has no stated daily limit; 'Protection from spirits, 15' radius' might be Circle of Protection from Spirits |
| Shard of Sakkrad | powers are 'suggested' (DM may vary); no use limits given |
| Sheath of Smallness | text garbled on shrink size (sheet version says 1/12) |
| Ship of Pearl | vehicle; listed as a function because it obeys verbal commands |
| Sigh Danovitche's Wings of Flying | activation not stated explicitly (cape turns into wings) |
| Silver Carp | once per day refers to the whole 1-hour animation, not each power separately |
| Sim's Prism of Light Splitting | the three primary colors refer to the base prism and are not listed |
| Smoke | any amount can be used; chargeCost 1 is per 1d2 unit |
| Snake Belt | two different source versions merged into one entry |
| Solomon's Magic Carpet | text gives only flight stats; activation assumed |
| Star | three separate gems in one entry; Mo-pelar refers to gem of true seeing |
| Stone Scepter of Shih | protection from undead may be passive; minor powers usable by any good bearer |
| Storm Rider's' Pearl | also has all powers of a traveler's pearl, not listed in text |
| Syranita's Opal Necklace | also has all functions of a ring of shooting stars (not named in text) |
| Table of Contents | also functions as a table of plenty (functions not repeated) |
| Tablecloth of Feasting | has 1d20+80 charges but cost per meal not stated |
| Talisman of Dreams | mostly a passive chance; 'controlled or randomly' suggests it can be invoked |
| Talisman of Lawfulness | 7 charges; cost per use not stated |
| Talisman of Pure Good | 7 charges; cost per use not stated |
| Talisman of Ultimate Evil | 7 charges; cost per use not stated |
| Tamate-Bako | may affect the opener too; reads like a trap item |
| Teeth of Dalhvar-nar II | wall of fire linked to the spell though text only gives numbers; molar power is random |
| Telescope of True Vision | 20 charges; text doesn't say cost per use, assumed 1 |
| Tenser's Portmanteau of Frugality | case holds materials for 4d10 uses; treated as 1 charge per use |
| The Watchers | dangerous painting; functions kept since a knowing user can choose to use them |
| Timeglass of the Wizard | secondary powers cost age, not stated as charges; chargeCost left null |
| Torc of Craftsmanship | treated each proficiency use as 1 of 30 charges |
| Torc of the Gods | shapechange not tied to the Shape Change spell (likely druidic), so spell null |
| Triad of Betrayal | invoked coin powers need oath to Hiddukel; Continual Light class chosen as Wizard |
| Trident of Commanding Water Creatures | charge cost per use not stated (probably 1) |
| Trident of the Hunter | perDay 3 assumes three tines |
| Trident of the Phlogiston | unclear whether air purification is activated or automatic |
| Tzolo's Guardian | its oval stone (sink 1/week, wall of stone 2/day) works only for the guardian per text |
| Veil of X-Ray Vision | could be seen as passive while worn; kept due to daily limit |
| Venom Lance | detect good/cause fear class not stated; Priest reversals assumed |
| Verthandi's Invincible Hourglass | artifact 'suggested powers', revealed over time; DM may vary |
| Vestments of Power | lesser vestments have only passive protections; uses are greater only |
| Violet Dindower's Dust of Disappearance | permanency on dust; unclear if reusable or one-shot |
| Violet Dindower's Dust of Disappearance | permanency on dust; unclear if reusable or one-shot |
| Wave | fish commanding/warning only named by base item; warning omitted as mostly passive |
| Weed of the Witch | burn duration garbled in text (1d6-10 rounds) |
| Widow's Walk | anti-fog cloud is not a listed spell |
| Wife of Ilmarinen | powers used by the construct on user's command |
| Wind's Lance | avatar weapon; 'lightning bolt' not stated to be the spell |
| Wizard's Tunic | activation and frequency not described |
| Wo-ha Ui-jung | set of 10 vessels in one entry; only explicit invoked powers listed; one-time/permanent Squatting Toad and unclear Sitting Dog/Dancing Hart left out |
| Yellow Kohl | text only says the formula turns 1d10 lb of metal to gold; usage unclear |
| Yo-Yo of Fate | 'during the course of a day' read as once per day |
| Zadron's Pouch of Wonders | many drawn sub-items have functions (Zadron's wand, glove of push, etc.) but they are random |

## Lote 7: armas, armaduras e escudos (2026-11-28)

1151 itens sem `power.uses`, de "Abbathor's Armor" a "Hadrion's Spear" (ordem alfabética): 390 com funções (690 no total), 761 de fora.
Correções da revisão: 3 itens reescritos, 5 movidos para de fora (motivos nas tabelas).

### De fora (sem função ativável)

| Item | Motivo |
|---|---|
| Aasimon | passive (dancing/vorpal sword) |
| Aasimon Bow | weapon strike only |
| Abhorrence of Shape Changers | passive |
| Accelerator | ship weapon, no activatable power |
| Acid Arrow | weapon strike only |
| Adjatha, the Drinker | passive drain on contact |
| Aegis-Fang | passive (returning) |
| Agni's Red Axe | weapon strike only |
| Agoraphobic* | weapon quirk, no activatable power |
| Ama-Tsu-Mara's Vorpal Axe | weapon strike only |
| Amatsu-Mikaboshi's Sword | weapon strike only |
| Anti-stoneskin* | weapon strike only |
| Antimagic Arrow | weapon strike only |
| Aphrodite's Dagger | weapon strike only |
| Apollo's Arrow | weapon strike only |
| Aquatic Armor* | passive (underwater bonuses) |
| Ar'ondight | passive |
| Ares's Spear | weapon strike only |
| Armor Bath | bath confers permanent armor; no activatable power |
| Armor Piercing Dagger | passive |
| Armor of Absorption | passive (absorbs energy drain) |
| Armor of Acidic Secretion* | curse |
| Armor of Blackflame | passive protection |
| Armor of Charm | triggers when hit; not activated |
| Armor of Comfort* | passive |
| Armor of Command | passive aura |
| Armor of Concealed Wizardry* | passive |
| Armor of Continual Cleanliness | passive |
| Armor of Coolness | passive |
| Armor of Healing | automatic healing, not activated |
| Armor of Horus | passive resistance |
| Armor of Missile Attraction | curse |
| Armor of Possession | curse |
| Armor of Presence | passive aura |
| Armor of Rage | curse |
| Armor of Reflection | automatic reflection |
| Armor of Solamnia | passive |
| Armor of Swimming* | passive |
| Armor of Temperature Control* | passive |
| Armor of Underwater Action | passive air supply |
| Armor of Vulnerability | curse |
| Armor of Vulnerability II | curse |
| Armor of Warmth | passive |
| Armor of the Arcane | passive protection |
| Armor of the Desert Evening | passive |
| Armor of the Undead | always-on aura |
| Arrow of Aggravation | cursed; no activatable power |
| Arrow of Attraction | weapon strike only |
| Arrow of Biting | weapon strike only |
| Arrow of Blinding | weapon strike only |
| Arrow of Blinking | passive |
| Arrow of Bow-Breaking | cursed; no activatable power |
| Arrow of Burning | weapon strike only |
| Arrow of Charming | weapon strike only |
| Arrow of Charming II | weapon strike only |
| Arrow of Curing | weapon strike only |
| Arrow of Darkness | weapon strike only (enspelled arrow used to blind) |
| Arrow of Disarming | weapon strike only |
| Arrow of Disintegration | weapon strike only |
| Arrow of Dispelling | weapon strike only |
| Arrow of Distance | passive |
| Arrow of Draconian Slaying | weapon strike only |
| Arrow of Enchantment | passive |
| Arrow of Explosions | cursed; no activatable power |
| Arrow of Extended Range | passive |
| Arrow of Fear | effect occurs automatically when fired as an attack |
| Arrow of Fire | weapon strike only |
| Arrow of Flying | passive |
| Arrow of Force | weapon strike only |
| Arrow of Harm | weapon strike only |
| Arrow of Holding | passive |
| Arrow of Holding II | weapon strike only |
| Arrow of Ice | weapon strike only |
| Arrow of Justice | weapon strike only |
| Arrow of Law | weapon strike only |
| Arrow of Light | weapon strike only (enspelled arrow used to blind) |
| Arrow of Lightning | weapon strike only |
| Arrow of Maglubiyet's Wounding | weapon strike only |
| Arrow of Misdirection | cursed; no activatable power |
| Arrow of Multiplicity | passive |
| Arrow of Paralyzation | weapon strike only |
| Arrow of Penetrating | passive |
| Arrow of Penetration | passive |
| Arrow of Perseverance | passive |
| Arrow of Piercing | weapon strike only |
| Arrow of Polymorphing | weapon strike only |
| Arrow of Pursuit | passive |
| Arrow of Returning | passive |
| Arrow of Rock Piercing | passive |
| Arrow of Screaming | effect occurs automatically when fired as an attack |
| Arrow of Screaming II | effect occurs automatically when fired as an attack |
| Arrow of Seeking | passive |
| Arrow of Seeking II | passive |
| Arrow of Set | weapon strike only |
| Arrow of Sinking | weapon strike only |
| Arrow of Slaying | weapon strike only |
| Arrow of Slaying II | passive |
| Arrow of Slaying III | weapon strike only |
| Arrow of Slaying IV | weapon strike only |
| Arrow of Sleighing | automatic effect when drawn, no activated power |
| Arrow of Stunning | weapon strike only |
| Arrow of Teleporting | weapon strike only |
| Arrow of Transporting | weapon strike only |
| Arrow of Wounding | weapon strike only |
| Arumdina | passive |
| Arvoreen's Sword | passive |
| Aslyferund's Armor | passive immunities |
| Astral Deva | passive / weapon strike only |
| Athena's Shield | passive gaze effect |
| Athena's Spear | passive |
| Axe +2, Throwing | passive |
| Axe of Brotherhood | passive |
| Axe of Cutting | passive |
| Axe of Enchantment | passive |
| Axe of Hurling | passive (thrown weapon) |
| Axe of Hurling +4 | passive (thrown weapon) |
| Axe of the Woodsman | passive |
| Backbiter | cursed weapon, no activatable power |
| Balisarda | passive |
| Balmung | passive |
| Bane of Enchanted Beings | passive |
| Baravar Cloakshadow's Dagger | weapon strike only |
| Bargrivyek's Flail | weapon strike only |
| Barnus's Gnomebane | passive |
| Barnus's Short Sword, +1 Gnomebane | passive |
| Battle Star | passive / weapon strike only |
| Beholder Mouthpick | weapon strike only |
| Belenus's Sword | weapon strike only (flaming blade adds damage) |
| Benn Griff's Sword | passive |
| Berronar Truesilver's Mace | weapon strike only |
| Berserk Dancing Sword | passive / curse |
| Black Bow | passive / curse |
| Black Kumade | passive |
| Black Mace | passive / weapon strike only |
| Blackflame | passive |
| Blade of Banishing | passive (constant effect) |
| Blade of Black Ice | passive |
| Blade of Lathander | passive / weapon strike only |
| Bladeless Sword | passive |
| Blades of Corusk | list of swords, no activatable power |
| Blood Drinker | weapon strike only |
| Bloodfearer Weapon* | curse that just happens |
| Bloodsword | passive |
| Blue Armor of the Crystalmist Mountains | passive |
| Bombard | passive |
| Boneiron* | passive |
| Bonewood* | passive |
| Bow of Accuracy | passive |
| Bow of Anshan | passive |
| Bow of Distance | passive |
| Bow of Doubling | passive |
| Bow of Enchantment | passive |
| Bow of Heartseeking | weapon strike only |
| Bow of Lir | passive |
| Bow of Marksmanship | passive |
| Bow of Neverending Arrows | passive (creates arrows automatically) |
| Bow of Speed | passive |
| Bow of Vampire Slaying | weapon strike only |
| Bow of Warning | curse, passive |
| Bow of the Centaurs | passive |
| Bow of the Forest | passive |
| Bow of the Unicorn | weapon strike only (sleep/hold/slaying arrows) |
| Bracer of Archery | passive |
| Bracer of Attraction | curse |
| Bracer of Brachiation | passive movement ability |
| Bracer of Brandishing | curse/automatic |
| Bracer of Cleanliness | passive |
| Bracer of Defense | passive AC |
| Bracer of Defenselessness | curse |
| Bracer of Deflection | passive AC/parry bonus |
| Bracers of Archery | passive |
| Bracers of Defense | passive AC |
| Bracers of Defenselessness | curse |
| Bracers of Invulnerability | passive when worn |
| Bradlie's Leather Armor | passive |
| Bradlie's Leather Armor +1 | passive |
| Brandobaris's Dagger | avatar weapon; transformation only |
| Brihaspati's Axe | passive |
| Brihaspati's Bow | weapon strike only |
| Brittleblade Weapon* | passive |
| Buckle Knife | passive |
| Buckle of Armor | passive (AC 3) |
| Buckler Knife | passive |
| Callarduran Smoothhands's Axe | weapon strike only |
| Callarduran Smoothhands's Chain Mail | passive |
| Ceremonial Dagger | passive |
| Chainsword | weapon strike only (extra damage on command) |
| Chih-Nii's Dagger | weapon strike only |
| Chill Blade | weapon strike only (chill on strikes) |
| Chopping Sword | weapon strike only |
| Clamorour | refers to base item holy avenger |
| Claustrophobic Weapon* | curse, passive |
| Claw of the Bear | weapon claws on command; climbing passive |
| Clawed Gauntlets | weapon strike only |
| Climbing Claws | passive climbing bonus / weapon |
| Cloak of Shields | passive damage absorption |
| Colada | refers to base item holy avenger |
| Coldfire Shield | passive |
| Companion Sword | passive |
| Concussion Arrows | weapon strike only |
| Copper Shield | passive blinding shine |
| Coral Armor | passive |
| Corellon's Long Bow | passive |
| Corellon's Sword | passive |
| Courtain | refers to base items holy avenger/vorpal/sharpness |
| Crossbow of Accuracy | passive |
| Crossbow of Distance | passive |
| Crossbow of Enchantment (Magic Crossbow) | passive |
| Crossbow of Klee | passive |
| Crossbow of Multiplication | passive |
| Crossbow of Speed | passive |
| Crossbow of Speed II | passive |
| Cursed Berserker Sword | curse, passive |
| Cursed Bow | curse, passive |
| Cursed Sword | curse, passive |
| Cursed Sword II | curse, passive |
| Cyric's Sword | sword-controlled healing; other powers unspecified |
| Dagger +2, Longtooth | passive |
| Dagger of Concealment | passive (ring/dagger shape change only) |
| Dagger of Defiance | passive |
| Dagger of Illusory Metal | passive |
| Dagger of Impaling | weapon strike only |
| Dagger of Quickness | passive |
| Dagger of Resource | tools only; gem/lens functions not given |
| Dagger of Set | weapon strike only |
| Dagger of Sounding | passive tool |
| Dagger of Throwing | passive |
| Dagger of Throwing II | passive (thrown attack bonus) |
| Dagger of Truth | curse, passive |
| Dagger of Vengeance | weapon strike only / curse |
| Dagger of Venom | weapon strike only |
| Dagger of Venom | weapon strike only |
| Dagger of the Evil Eye | curse, passive |
| Dagger of the Magius | passive |
| Dale Sword | flame tongue; extra damage on strikes only |
| Death Watch Beetle | passive shield |
| Defender | passive |
| Delzoun's Fist | passive (throwing, giant strength, spell turning) |
| Demeter's Spear | weapon strike only |
| Desert Blade | refers to base item sun blade |
| Discus Shield | thrown weapon only |
| Dolphins' Bane | passive |
| Dragon Crippler | passive |
| Dragon Fang Dagger | passive |
| Dragon Slayer | passive |
| Dragonarmor | passive |
| Dragonbait's Holy Avenger | passive (holy avenger dispel magic aura, 5 ft) |
| Dragonflail | passive |
| Dragonscale Shield | passive |
| Dragonshield | passive |
| Dragonslayer | passive |
| Drain Life Energy Sword | weapon strike only |
| Driver | passive |
| Durandan | passive (vorpal, sharpness) |
| Dwarf Thrower | weapon strike only |
| Dwarven Thrower II | passive / thrown weapon |
| Eagle Bow | passive |
| Earth Arrows | weapon strike only |
| Eastern Wooden Armor | passive |
| Elkhorn's Sword | passive (glows near gold) |
| Elven Arrow | passive |
| Elven Chain Mail | passive |
| Elven Dagger | passive detection glow |
| Elven Sword | passive |
| Elven Sword II | passive |
| Emperor's Sword | passive (dancing, life stealing, sharpness) |
| Enlil's Helmet | passive |
| Equalizer of Gran March | weapon strike only |
| Everstriking Sword | passive / curse |
| Evil Dragon Armor | passive resistance |
| Evil Wyrmslayer | passive |
| Eviscerator | passive |
| Evithyan's Blade | weapon strike only |
| Excalibur | passive |
| Excalibur | passive |
| Excalibur II | refers to base item holy avenger |
| Expeller | passive |
| Faerie Fire Arrow | weapon strike only |
| Fainil Armor | passive |
| Fang Dagger | weapon strike only |
| Fiendbane | passive (glow, immunity) |
| Final Word | passive |
| Fire Claws | passive / weapon |
| Fire Seed Arrow | weapon strike only |
| Fire Teeth Bow | extra fire damage on own arrows only |
| Fire Trap Arrow | weapon strike only |
| Fire's Shield | passive |
| Firebow | extra fire damage on own arrows only |
| Fist of Odin | passive |
| Fjalar's Gauntlet | weapon strike only |
| Flamberge | refers to base item flame tongue |
| Flame Blade | passive (extra fire damage, ring of warmth) |
| Flame of the North | passive (reflection, absorption, alignment detection) |
| Flaming Arrow | weapon strike only |
| Flaming Sword II | refers to base item flame tongue |
| Fleeting Flail | weapon strike only |
| Flying Dagger | animated guardian, no wielder-activated power |
| Flying Dagger II | animated guardian, no wielder-activated power |
| Flying Scimitar of Tusmit | weapon strike only (thrown, returning) |
| Foefinder | always-on detect evil |
| Forseti's Sword | weapon strike only |
| Fossilized Weapon* | passive |
| Frey's Sword | weapon strike only |
| Frey's Sword II | weapon strike only |
| Frey's Two-Handed Sword | weapon strike only |
| Frey's Two-Handed Sword II | weapon strike only |
| Freya's Fiery Dagger | weapon strike only |
| Freya's Frost Brand | passive charm aura |
| Frigga's Dagger | weapon strike only |
| Frostreaver | passive |
| Gae Bolg | passive |
| Gaerdal Ironhand's Hammer | weapon strike only |
| Galanti | no special powers |
| Gauntlet of Dexterity | passive |
| Gauntlet of Dexterity II | passive |
| Gauntlet of Entrapment | curse |
| Gauntlet of Fumbling | curse |
| Gauntlet of Holding | passive grip / strike |
| Gauntlet of Might | strike damage bonus; passive regeneration |
| Gauntlet of Ogre Power | passive |
| Gauntlet of Ogre Power II | passive |
| Gauntlet of Polishing | passive |
| Gauntlet of Proficiency | text too vague |
| Gauntlet of Specialization | text too vague |
| Gauntlet of Sticking | curse |
| Gauntlet of Swimming and Climbing | passive |
| Gauntlet of the Valorous | single gauntlet passive; pair powers random from table |
| Gauntlets of Dexterity | passive |
| Gauntlets of Ogre Power | passive |
| Gauntlets of Swimming and Climbing | passive |
| Gelliad's Armor | passive |
| Gelliad's Dagger | weapon strike only |
| Gelliad's Sword | weapon strike only (charges double damage) |
| Gem Bow | weapon strike only (gem-charged arrow damage) |
| Genie Slayer | passive |
| Genieblight | passive |
| Genies' Bane | passive |
| Genies' Bane | passive |
| Geniescourge | passive |
| Giant Slayer | passive |
| Githyanki Silver Sword | weapon strike only |
| Glorius Sword | weapon strike only |
| Gnarldan's Armor | passive |
| Gnarldan's Battle Axe | weapon strike only |
| Goblins' Bane | passive |
| Goblinvolent | passive |
| Goibhniu's Spear | weapon strike only |
| Goibhniu's Warhammer | weapon strike only |
| Golembane | passive |
| Golemblight | passive |
| Golgomere's Hammer of Thunderbolts | weapon strike only (storm on hurled hit) |
| Golgomere's Hammer of Thunderbolts | weapon strike only (storm on hurled hit) |
| Gram | weapon strike only |
| Grankhul's Sword | weapon strike only |
| Graz'zt's Sword | weapon strike only (acid on command, extra damage) |
| Gregory's +5 Holy Avenger | passive (holy avenger dispel magic aura, 5 ft) |
| Gregory's Holy Avenger | passive (holy avenger dispel magic aura, 5 ft) |
| Griffon Mane | passive |
| Grimjaw | involuntary contact effects |
| Gruumsh's Spear | weapon strike only |
| Hachiman's Sword | weapon strike only |
| Hades's Sowrd | weapon strike only |
| Hadrion's Spear | passive |
| Hammer of Gesen | weapon strike only (power word, kill on a struck creature 1/week) |
| Hammer of Nailing | passive tool |
| Hammer of Penetration | passive (smash through walls as an attack) |
| Hammer of Silence | passive |
| Hammer of Thunderbolts | weapon strike only |
| Hammer of Vengeance | weapon strike only |
| Harmonizer | passive / uncontrolled sword effects |
| Harpo's Orcslayer | passive |
| Harpo's Short Sword +2 Orc-Slayer | passive |
| Hastseltsi's Hand Axe | passive |
| Hastseltsi's Throwing Dagger | passive |
| Hastsezini's Bow | weapon attack only |
| Hastsezini's Hand Axe | passive |
| Hastsezini's Shield | passive |
| Hawk Bow | passive |
| Heartseeker | weapon strike only |
| Heartseeker | refers to base item sword of dancing (passive) |
| Heartseeker | weapon strike only |
| Heartseeker Bow | weapon strike only |
| Heartseeker II | weapon strike only |
| Heartwood Spear | text too vague |
| Heartwood Spear | text too vague |
| Hecate's Dagger | avatar weapon, passive/strike only |
| Heimdall's Armor | refers to base item gem of brightness |
| Heimdall's Sword | avatar weapon, passive/strike only |
| Heimdall's White Armor | passive |
| Hel's Sword | avatar weapon, passive/strike only |
| Helm of 40-Watt Brilliance | no activatable power |
| Helm of Alignment Change | curse |
| Helm of Blonding | no activatable power |
| Helm of Comprehending Languages and Reading Magic | passive |
| Helm of Light Seeing | passive |
| Helm of Opposite Alignment | curse only |
| Helm of Reading | passive |
| Helm of Seabreathing | passive |
| Helm of Sensory Protection | passive |
| Helm of Subterranean Sagacity | passive (improves dwarf detection) |
| Helm of Underwater Vision | passive |
| Helm of Valor | passive (reactive missile defense) |
| Helm of Waterdeep | passive |
| Helmet of Liaison | no own power (companion piece) |
| Hephaestus's Hammer | avatar weapon, passive/strike only |
| Heracles's Bow | avatar weapon, passive/strike only |
| Hiatea's Long Bow | avatar weapon, passive/strike only |
| Hiatea's Spear | avatar weapon; flame tongue on wish is extra damage only |
| Ho Masubi's Sword | avatar weapon, passive/strike only |
| Hofud | avatar weapon, passive/strike only |
| Holy Avenger | passive aura (magic resistance, dispel magic 5 ft radius) |
| Holy Shield | passive (AC, permanent protection from evil) |
| Holy Sword | passive aura (negates spells 10 ft) |
| Hornblade | passive |
| Hornblade | passive |
| Hruggek's Morning Star | avatar weapon, passive/strike only |
| Ice Claw | passive (intelligent sword; frost brand) |
| Ice Fang | weapon attack only (creates ice arrows) |
| Illusory Bow | weapon attack only (illusory ammunition) |
| Illusory Missiles | ammunition, single use |
| Ilneval's Broad Sword | avatar weapon, passive/strike only |
| Ilneval's Red Chain Mail | passive |
| Indra's Bow | avatar weapon; lightning bolts are its normal shots |
| Indra's Flaming Sword | avatar weapon, passive/strike only |
| Indra's Golden Armor | passive |
| Intelligent Weapon II* | random-table generator; nothing named |
| Intelligent Weapon* | random-table generator; nothing named |
| Invisible Weapon* | passive (detect invisibility while grasped) |
| Iron Gauntlet of Urnst | weapon strike only |
| Ironfang | passive |
| Ironstar Mace | weapon strike only |
| Iyarim's Flying Dagger | autonomous guardian, no activated power |
| Jaysen's Long Sword +1, +2 vs. Magic-using Creatures | passive |
| Jaysen's Magebane | passive |
| Joukahainen's Crossbow | passive |
| Joukahainen's Golden Helmet | passive warning |
| Joyeuse | weapon strike only |
| Justicer | passive |
| Kaldair Swiftfoot's Sword | weapon strike only |
| Kali's Sword | avatar weapon, passive/strike only |
| Karali's Silver Short Sword +3 | weapon strike only |
| Karali's Silver Sword | weapon strike only |
| Keolish Plate Mail of the Seas | passive |
| Kiaransalee's Dagger | avatar weapon, passive/strike only |
| Kirith-Kanoi | passive (spell turning for dwarves) |
| Knife of Continual Sharpness* | passive |
| Knife of Sharpness | refers to base item sword of sharpness |
| Koalinth Slayer | passive |
| Kostchtchie's Hammer | weapon strike only |
| Kostchtchie's Hammer | weapon strike only |
| Kullervo's Sword | weapon strike only |
| Kumakawa | passive |
| Kusunogi no Tsurugi (Grass Quelling) | automatic effects when drawn; passive |
| Laduguer's Shield | passive |
| Laeral's Spell Shield | passive |
| Laeral's Storm Armor | passive |
| Lafarallinn's Sword | passive |
| Lance of Fire | passive |
| Lancelin's Sword | passive |
| Large Shield +1, +4 vs. missiles | passive |
| Lassiviren's Sword | weapon strike only |
| Last Shot | passive |
| Lemmikainen's Armor | passive |
| Lemmikainen's Sword | passive |
| Life Taker | refers to base item nine lives stealer |
| Lightweight Weapon* | passive |
| Living Weapon* | guardian creature, no activatable power |
| Loki's Envenomed Dagger | refers to base item dagger of venom |
| Longtooth Dagger | passive |
| Lycanthrope Slayer Arrow | weapon strike only |
| Mace of Crushing | weapon strike only |
| Mace of Disruption | weapon strike only |
| Mace of Pain | weapon strike only |
| Mace of Spellwarding | involuntary absorption; passive |
| Mace-Wand | refers to random wand from wand table |
| Mace-Wand of Lightning | refers to base item wand of lightning |
| Mageslayer | passive |
| Magic Bow | passive |
| Magic Shield | always-on aura |
| Magical Defense Shield | passive |
| Maglubiyet's Axe | passive |
| Mallet of Luck | weapon strike only |
| Mamluk Sword of Obedience | weapon strike only |
| Mantooth II | passive (deflects magic in combat; sword strike) |
| Maul of the Titans | passive |
| Medicine Bow | passive |
| Medicine Shield | passive (protection from normal missiles) |
| Memnor's Morning Star | weapon strike only |
| Meredin's Luck Blade | text too vague |
| Meredin's Short Sword +1 Luck Blade | text too vague |
| Mervic's Dagger | passive; other powers unspecified |
| Might of Heroes | passive |
| Mimung | passive |
| Missile Attractor | cursed, passive |
| Missile Deflector | passive |
| Missile Weapon of Accuracy | passive |
| Missile Weapon of Distance* | passive |
| Mitra's Sword of Light | passive |
| Molydeus's Axe | refers to base item dancing sword |
| Morgan's Half Plate Horse Barding +1 | passive |
| Morglay | refers to base item luck blade |
| Motopua | passive |
| Mourner's Armor | passive / curse |
| Movanic Deva | passive |
| Nagelring | passive (sword +5 defender) |
| Nanna Sin's Black Axe | weapon strike only |
| Narcissistic Weapon* | passive / curse-like quirk |
| Nebelun's Mace | weapon strike only; wand of wonder refers to base item |
| Neekar | passive (speaks and reads languages) |
| Nightbringer | weapon strike only (blinding on hit) |
| Nightwatcher | passive (night vision, darkness dispel, alarm hum) |
| Nightwind | no special powers |
| Nilbog | arrow strike effect only |
| Nine Lives Stealer | weapon strike only (natural 20) |
| Nine Steps Draining | weapon strike only (natural 20) |
| Noj's Bracers of Brandishing | passive aura on charged items |
| Noj's Bracers of Brandishing | passive aura on charged items |
| Noj's Missile Attractor | passive |
| Noj's Shield-1, Missile Attractor | passive |
| Nomog-Geaya's Broad Sword | weapon strike only (wounding) |
| Nomog-Geaya's Hand Axe | weapon strike only |
| Nut's Black Dagger | weapon strike only |
| Oberon's Arrow of Slaying | arrow strike only |
| Oberon's Arrow of Subduing | arrow strike only |
| Odin's Bow | passive |
| Odin's Sword | passive |
| Oil of Armor | consumable oil, passive AC |
| Oil of Armor | consumable oil, passive AC |
| Osiris's Royal Flail | weapon strike only (as mace of disruption) |
| Peacemaker | passive (+2) |
| Petrified Shield | passive |
| Petrified Weapon* | passive |
| Phandoorl's Bracer | passive |
| Phantom | passive (+1) |
| Phantom Bow | passive (creates arrows when drawn) |
| Philippan | passive |
| Pickaxe of Piercing | weapon strike only |
| Piercer | passive (sword of sharpness) |
| Plate Mail of Vulnerability | cursed, passive |
| Plate of Solamnus | passive |
| Platter of Purity | passive (purifies automatically) |
| Platter of Purity II | passive (purifies automatically) |
| Poisonsword | weapon strike only |
| Psychic Armor | passive |
| Psychic Helm | passive |
| Purple-Leaf* | passive |
| Quarrel of Biting | missile strike only |
| Quirk* | random quirk table; nothing activatable named |
| Quiver of Arrow Storing | passive storage |
| Quiver of Ehlonna & Bow +1 | storage quiver and +1 bow; no activatable power |
| Rabbitslayer | passive (auto-returning) |
| Raiden's Mace | weapon strike only |
| Rainbow Armor | always-on aura |
| Raji's Armor of the Desert Evening | passive |
| Raji's Armor of the Desert Evening | passive |
| Raji's Shield of the Holy | passive (turn undead bonus) |
| Raji's Shield of the Holy | passive (turn undead bonus) |
| Random Target Dagger | passive/cursed quirk |
| Ratri's Sword | weapon strike only |
| Razor Claws of Chakyik | weapon strike only |
| Red Armor of the Hellfurnaces | passive |
| Red Dragon Scale Mail | passive |
| Red Robin | no special powers |
| Red Shafted Arrow | passive |
| Refilling Arrow | passive |
| Rel Astran Sword of Enmity | passive |
| Reptilian Legionnaire | passive |
| Retaliator II | passive |
| Returning Spear | passive (auto-returning) |
| Ring of Resistance to Breath Weapons | passive immunity |
| Rudra's Bow | missile strike only |
| Runehammer | weapon strike only (rune effect on target struck) |
| Rust Blade | weapon strike only (involuntary) |
| Rutterkin Flatchet | passive |
| Rutterkin Halberd | passive |
| Rutterkin Sling Blade | passive enchantment |
| Sahuagin Dolphin Dagger | passive |
| Sampsa's Golden Axe | passive aura / on-contact effect |
| Sauvagine | passive (flame tongue: strike damage only) |
| Savitri's Sword | weapon strike only |
| Scale Cleaver | passive |
| Scale Mail of Horus | passive |
| Scalebane | passive |
| Scimitar of Speed | passive |
| Scourge of Regenerators | passive |
| Serpent Slicer | passive (glows near dragons, speak with dragons) |
| Shag's Battle Axe | passive |
| Shag's Battle Axe +1 | passive |
| Sharkbane | passive |
| Shichi's Daikyu | weapon strike only (unerring shots) |
| Shield -1, Missile Attractor | cursed, passive |
| Shield Ring | passive AC bonus |
| Shield of Absorption | passive, not under user control |
| Shield of Blow Turning | passive; sanctuary only an optional DM idea |
| Shield of Charm | triggers automatically when user is hit |
| Shield of Concealed Wizardry | passive (concealed magic) |
| Shield of Huma | passive breath protection |
| Shield of Lorin | passive breath protection |
| Shield of Medusae | passive gaze reflection |
| Shield of Proof Against Cold | passive save bonus |
| Shield of Proof Against Electricity | passive save bonus |
| Shield of Proof Against Fire | passive save bonus |
| Shield of Proof Against... | passive save bonus |
| Shield of Reflection | automatic reflection |
| Shield of the Holy | passive turning bonus |
| Shield, large, +1, +4 versus Missiles | passive |
| Shina-Tsu-Hiko's Sword | weapon strike only |
| Shivering Weapon* | passive |
| Short Sword of Quickness | passive |
| Shu's Sword | weapon strike only |
| Shukenja | passive mental strength and AC |
| Sif's Sword | passive immunity |
| Silver Sword | weapon strike only |
| Siva's Scimitar (Magic Sword) | weapon strike only |
| Skoriaan's Drow Chain Mail | cursed, no activatable power |
| Skorian's Drow Chain Mail +0 | cursed, no activatable power |
| Slayer | weapon strike only |
| Sleeping Bag of Armor Nullification | passive |
| Snake Arrow | weapon strike only (arrow becomes viper) |
| Snakebane | passive |
| Soma's Dagger | weapon strike only |
| Spear of Accuracy | passive |
| Spear of Obliteration | weapon strike only |
| Spear of Panic | weapon strike only |
| Spear of Paralysis | weapon strike only |
| Spear of Vix | weapon strike only (blinding strike) |
| Spear of the Eagle | weapon strike only (thrown) |
| Special Sword | generation tables only, no specific item |
| Spectral Sword | passive / weapon strike only |
| Spectral Weapon* | weapon strike only |
| Spellblade | passive immunity/reflection vs. one spell |
| Spirit Arrow | weapon strike only |
| Spiritburner | passive (flame tongue: strike damage only) |
| Staff-Mace | form change only |
| Staff-Spear | form change only |
| Staff-Spear | form change only |
| Starfall | passive |
| Sticky Shield | passive; command word only releases weapons |
| Stirge's Bite | weapon strike only |
| Stoneiron Weapon* | passive |
| Storm Hammer | passive |
| Stronmaus's Hammer of Thunderbolts | weapon strike only |
| Sulward's Axe | passive / weapon strike only |
| Sung Chiang's Dagger | weapon strike only |
| Sunsword | passive (glows automatically near undead) |
| Surtr's Flaming Sword | weapon strike only |
| Surtr's Iron Armor | passive |
| Surya's Sword of Light | passive aura |
| Susanoo's Blue Sword | weapon strike only |
| Susk, the Silent | passive |
| Sword +1, Cursed | curse, passive |
| Sword +2, Dragon Slayer | passive |
| Sword +2, Giant Slayer | passive |
| Sword +2, Nine Lives Stealer | weapon strike only (natural 20) |
| Sword +5, Holy Avenger | passive (magic resistance and dispel aura) |
| Sword of Arak | passive / curse |
| Sword of Arvoreen | passive / weapon strike only |
| Sword of Assassination | passive |
| Sword of Backstabbing | passive |
| Sword of Bast | passive (geas-granted bonuses) |
| Sword of Cleaving | weapon strike only |
| Sword of Cowardice | abilities from random table, none named |
| Sword of Dragon Slaying | passive |
| Sword of Efreeti Slaying | weapon strike only |
| Sword of Free Action | passive |
| Sword of Friendship | passive |
| Sword of Honor | passive |
| Sword of Horus | refers to base items holy avenger, luck blade, defender, vorpal |
| Sword of Insanity | weapon strike only |
| Sword of Life Stealing | weapon strike only (natural 20) |
| Sword of Life Stealing | weapon strike only (natural 20) |
| Sword of Lyons | passive (invisible while sheathed) |
| Sword of Mammal Slaying | passive |
| Sword of Odin | passive |
| Sword of Quickness | passive |
| Sword of Skewering | passive |
| Sword of Souls | weapon strike only |
| Sword of Underwear Snatching | joke entry, no function |
| Sword of Vampiric Regeneration | weapon strike only |
| Sword of Wounding | weapon strike only |
| Sword of the Believer | passive |
| Sword of the Ebon Flame | weapon strike only / passive infravision |
| Sword of the Giants | passive |
| Sword of the Golden Gulf | passive (water breathing while held) |
| Sword of the Planes | passive |
| Sword of the Planes | passive |
| Sword of the Wild Coast | curse, passive |
| Sword, +4 Defender | passive |
| Taragarth, the Bloodbrand | passive protections |
| Tefnut's Sword | weapon strike only |
| The Answerer (Fragarach) | passive |
| The Answerer II-VII | passive |
| The Bearded Hammer | passive crafting bonus |
| Thor's Kiss | passive |
| Throwing Axe | passive |
| Throwing Dagger of Returning | passive |
| Thumb Height Man's Axe | weapon strike only |
| Torshorak Axe | passive |
| Tortoise Shield | passive |
| Tufala's Jambiya | passive |
| Tufala's Jambiya +2 | passive |
| Tvashtri's Dagger | weapon strike only |
| Twinkle | passive |
| Unbreakable Weapon* | passive |
| Uncharged Weapon* | passive |
| Undeadbane | passive |
| Undeadbane II | passive |
| Underwater Crossbow | passive |
| Uranus's Sword | passive |
| Valis's Bow | fires special arrows (ammunition) |
| Varuna's Mace | weapon strike only |
| Voice of Heroes | passive |
| Vorpal Sword | weapon strike only |
| Vorpal Sword II | weapon strike only |
| Warbringer | passive |
| Warlord Blade of the Shield Lands | passive |
| Weapon of Balance* | passive |
| Weapon of Concealed Wizardry* | passive |
| Weapon of Defending* | passive |
| Weapon of Deflecting* | reactive passive defense |
| Weapon of Detection* | detection chosen from random table |
| Weapon of Disruption* | refers to base item mace of disruption (strike) |
| Weapon of Draining* | weapon strike only |
| Weapon of Enchantment* | passive |
| Weapon of Extinguishing* | passive |
| Weapon of Extra Damage* | weapon strike only |
| Weapon of Flame* | weapon strike only |
| Weapon of Flaming* | weapon strike only |
| Weapon of Lefthandedness* | passive |
| Weapon of Proficiency* | passive |
| Weapon of Returning* | passive |
| Weapon of Silence* | passive |
| Weapon of Slaying* | weapon strike only |
| Weapon of Slicing* | weapon strike only |
| Weapon of Slowing* | weapon strike only |
| Weapon of Specialization* | passive |
| Weapon of Speed II* | passive |
| Weapon of Speed* | passive |
| Weapon of Surrender* | curse that just happens |
| Weapon of Venom* | refers to base item dagger of venom |
| Weapon with Bonus vs. Opponent* | passive |
| Weapons of the Ether | spellbook, no activatable power |
| Werebane | passive |
| White Armor of the Griff Mountains | passive |
| White Shield | passive |
| Willow Wand* | passive |
| Withering Pickaxe | weapon strike only |
| Wood-Iron | passive |
| Wooden Arrow | passive |
| Woodiron Weapon* | passive |
| World-Shield Ore | passive antimagic |
| Wyrmcleaver | passive |
| Wyrmslayer | passive |
| Wyrmsvenin | passive |
| Xochiquetzal's Dagger | weapon strike only |
| Yama's Dagger | weapon strike only |
| Yondalla's Shield | passive reflection |
| Yondalla's Sword | passive |
| Zeus's Spear | weapon strike only |
| Zinzerena's Sword | weapon strike only |
| Zzzzzz's Axe of Snoring | weapon strike only |

### Dúvidas registradas na leitura

| Item | Dúvida |
|---|---|
| Abaris's Arrow | legend entry, no frequency given |
| Abbathor's Dagger | may be always-on detection |
| Aegis | fear range 10 yards; duration not stated |
| Albruin | heal amount not stated |
| Anything Weapon* | form change is a command function with 3 lifetime uses; perDay left null |
| Arbane's Sword of Agility-Mothers | haste is 2 rounds per 24 hours, not 2 uses; perDay null |
| Armet by Wayland | artifact 'suggested powers'; frequency not stated |
| Armor of Electricity | charge is a toggle; damage triggers when hit |
| Armor of Energy Drain | charge is a toggle; drain triggers when hit |
| Arrow of Roping | rope arrow; included as utility like climbing/connection, no command word |
| Arrow of Signaling | utility firing rather than activated power; included as signal |
| Arrow of Silence | text only implies effect at impact point; included as utility silence |
| Arvoreen's Chain Mail | 'all cure wounds spells' read as the three PHB ones, each 1/day |
| Athena's Helmet | unclear if shell is activated or always on |
| Axe of the Emperors | Cause fear: no Cause Fear in lists, used Remove Fear reversed |
| Bael's Morning Star | Strike-like power, kept because it reaches any location |
| Balor | No Detect Good in lists; balor-only weapon |
| Belenus's Sword | Flaming on command adds strike damage; may be passive |
| Black Arrow of luz | Chosen before firing; could be seen as strike only |
| Black Flame | Extraordinary powers extra damage and heating left out (unclear) |
| Bow of Levitation | levitation seems continuous while the bow is used, not clearly activated |
| Browdow's Ring of Utmost Weapon Harm | text reads as each ability once a day |
| Caloric Shield | consumable oil, not armor; treated as 1 single-use charge |
| Celestial Fury | lightning bolt not stated as the spell, so spell left null |
| Chalice of the Shield Lands | ritual activated by a priest, not the holder |
| Crusader | dispel magic listed without 'on command'; holy avenger radius power |
| Dragon Claws | artifact powers loosely described; no limits given |
| Dragonbait's Holy Avenger | holy avenger dispel may be meant as passive |
| Dzance's Guardian Shield | borderline strike effect; needs absorbed lightning first |
| Ebonbane | symbols are the intelligent sword's own power, not the wielder's |
| Ebonbane II | symbols are the darklord sword's own power, not the wielder's |
| Fate's Promise | dispel magic may be meant as passive (holy avenger style) |
| Fionnghuala's Sword | 'heal her' may not be the Heal spell |
| Flame Tongue | torch-light on command kept as light-on-command; may be judged strike flavor |
| Flames on Command | same as flame tongue; main effect is combat bonus |
| Floating Blade of Shin Lu | specific illusion/charm spells not named; luck blade wishes not named in text |
| Foebane | 'jump' read as Jump spell; drink life force is a strike enhancement but also heals |
| Frost Brand | extinguish fire is a use of the blade, not a command power |
| Garl Glittergold's Battle Axe | unclear if 'heal' means the Heal spell |
| Gauntlet of Heat | perDay given per gauntlet; pair doubles produce flame/heat metal |
| Gauntlet of the Valorous | pair gets 1d3 of 12 named table powers (spells); could be listed if DM records the roll |
| Gemsword | power stones optional (0-3); power strike kept as commanded 1/day attack |
| Greenswathe | commanded special strike kept; may be weapon strike only |
| Gregory's +5 Holy Avenger | holy avenger dispel may be passive rather than activated |
| Gregory's Holy Avenger | holy avenger dispel may be passive rather than activated |
| Gungnir | fear mapped to Symbol spell (fear only) |
| Hammer of Gesen | Invoked power word, kill (1/week) needs a hit; excluded as strike-only, could be included |
| Hammer of Kharas | Hammer itself chooses when to activate powers; 20th level of magic use |
| Hammer of Vitroin | ESP and wall of stone left out: the hammer uses them against the wielder |
| Helm of Brilliance | gems modeled as charges (separate pools per gem type) |
| Helm of Dragons | locating may be passive knowledge; only while Tyranthraxus is in the Realms |
| Helm of Selnor | 'special charm' – not mapped to Charm Person |
| Helmet of Halav | chargeCost holds Power Points (265 PP, +20/turn) |
| Helmet of Petra | chargeCost holds Power Points (300 PP, +20/turn) |
| Holy Avenger | Dispel magic 5 ft radius treated as passive aura |
| Holy Revenger | Two forms; detect traps could map to Find Traps |
| Ilyana | 'heal its wielder' may mean the Heal spell |
| Kura, The Darkness | blade's '-3 bonus' as written, probably +3; blade use limit not stated |
| Laprov | hostile sword; powers may be withheld or misrepresented |
| Luck Blade | wishes used as charges (1 per wish) |
| Mace of St. Cuthbert | powers only after slaying the predetermined monster; fire resistance treated as passive |
| Maroon | healing/levitation/teleportation are extraordinary powers with no stated limits or numbers |
| Mirror-Shield of Rheddrian | summoning covers several spells; spell left null |
| Mjolnir | avatar item |
| Peregrine's Sword | cast as 8th-level priest; priest list only has Charm Person or Mammal, used wizard Charm Person |
| Pharaoh's Crook | ring of human control is a base item; kept as a single control function |
| Pharaoh's Flail | frequency of the fighter-skills power not stated |
| Pipe Tomahawk | council-smoking effects; borderline as activated powers |
| Remove Curse Armor | Remove Curse exists in both lists; chose Priest |
| Rocksplitter Axe | strike-on-stone effect; borderline activated power |
| Scroll of Protection from Magical Weapons | text says 1d4-4 rounds; assumed typo for 1d4+4 |
| Sess'innek's Sword | text is garbled; powers assumed to belong to the two-handed sword |
| Seventh Blade | scabbard works as a rod of victory (not listed); 'twice a day' read as each power |
| Shield of Electricity | charging is activated but damage is reactive; may belong in none |
| Shield of Energy Drain | charging is activated but drain is reactive; may belong in none |
| Shield of Energy Drain II | charging is activated but drain is reactive; may belong in none |
| Shield of Remove Curse | Remove Curse in both lists; Priest chosen |
| Shimmering Blade of Shin Ginsen | 3/day may apply only to charm; vorpal/luck blade powers omitted |
| Silencer of Bodash | random powers from tables omitted |
| Singing Sword | suggestion depends on passive song entrancement; borderline activated |
| Snow on the Mountain | 'healing' power not specified (heal or cure wounds) |
| Spellbinder | absorption is reactive; kept as a usable function |
| Storm Star | Bolt is unleashed with an attack, but hits even on a miss; kept as ranged power |
| Stormbringer | Dancing is a wielder combat option; kept for consistency with sword of dancing |
| Sword +3, Frost Brand | Extinguishing by thrusting blade into fire may be considered passive |
| Sword of Babette Maelstrom | Unclear if sphere of force and dispel magic are one combined power |
| Sword of Blackflame | Spell radius is 20 ft vs. 15 ft; automatic spell reflection left out |
| Sword of Dancing | Dancing is a combat option rather than a spell-like power |
| Sword of Kas | Water breathing listed without detail; treated as constant and left out |
| Sword of Olynthos | Commanded once a day but effect depends on the next strike |
| The Edge | pommel daggers counted as a ranged power fired on command |
| Tideripper | class for dispel magic/part water/strength guessed |
| Token | activated growth; text doesn't say how often |
| Tri-Entity | many powers; unholy reaver powers not listed beyond detection; teleport-on-lethal-blow left out as automatic |
| Tulen's Plate Mail of Etherealness | charge cost not stated; 1 assumed |
| Tulen's Plate Mail of Etherealness | charge cost not stated; 1 assumed |
| Weapon of Breathing* | one effect per day, water or air; unclear if wielder chooses |
| Weapon of Flying II* | self-attacking flight counted as activated power |
| Weapon of Forgetfulness* | activated by weaving the blade, no use limit given |
| Weapon of Hiding* | invisibility frequency not stated |
| Weapon of Illumination* | three versions; charge cost applies to lesser only |
| Wyrmhelm | 'command dragons' could be Command or Command Dragon spell |
| Zosh's Xebec of Doom | cursed item; ship function kept |
