#!/usr/bin/env python3
"""HomeBrew: a classe Psi Warrior (regra) e os 39 poderes psiônicos exclusivos dela.

Fonte: o texto da classe e o PDF "Psiwarrior powers" do usuário (2026-12-31), traduzidos
para o inglês, com as respostas do mestre às 22 perguntas:
- nenhum poder tem pré-requisito;
- saves: o melhor valor entre Warrior (PHB 60) e Psionicist (CPsiH 8) em cada nível;
- Precognition, Offensive custa 8 (17 e 23 com os aumentos); Prescience, Offensive, 23 no máximo;
- Bolt: 3 PSPs por aumento (11 no total); Concussive Detonation: 2d6 no resultado 20;
- Body Adjustment cura 1d8; Burst é devotion com score Intelligence;
- "Fate Link" virou "Shared Fate" (o nome já existe no CPsiH); Duodimensional Weapon é Psychoportation;
- Perfect Riposte: até o número de ataques de oportunidade; Energy Conversion: até o fim do round seguinte;
- poder sem Augment perdeu a menção aos "PSPs extras".

O custo inicial de quem tem Augment vai como "4+" (o jogador diz quantos PSPs gasta).
`exclusiveClasses` diz quem pode aprender o poder. Rodar de novo regrava os mesmos registros.

Uso:  python scripts/add_psi_warrior.py [--dry-run]
"""
import json
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
RULES = os.path.join(ROOT, "data", "rules.json")
POWERS = os.path.join(ROOT, "data", "psionic_powers.json")

ABILITY = {"Wis": "Wisdom", "Int": "Intelligence", "Con": "Constitution", "Dex": "Dexterity"}
CLA, PK, PM, PP = "Clairsentience", "Psychokinesis", "Psychometabolism", "Psychoportation"
D, S = "Devotion", "Science"
SELF = "the psi warrior"
EXTRA = "The extra PSPs must be declared before the power check."
ALL = "He spends all the PSPs."
ALLX = "He spends all the PSPs, including the extra ones."

# (título, disciplina, tipo, score, custo, manutenção, alcance, preparação, área, resumo, efeito, score exato, 20)
POWER_LIST = [
    ("Moment of Insight", CLA, D, "Wis -2", "4+", None, "personal", "0", "the psi warrior (creatures within 30 feet)",
     "A faint light fills the psi warrior's eyes, letting him see concealed enemies clearly for a moment.",
     "A faint light fills the orbits of the psi warrior's eyes, giving him enough clarity of sight to fully detect concealed enemies. For 1 round he ignores the effects of concealment, but not of invisibility, on any creature within 30 feet. Whatever creates the concealment (fog, shadows or absolute darkness), he can see through it to the target for a brief instant, and the attack penalties caused by that concealment do not apply.\n\n**Augment:** For every 2 additional PSPs spent when the power is used, its duration increases by 1 round, to a maximum of 5 rounds (12 PSPs in total). " + EXTRA,
     "The vision is sharp: the range doubles (60 feet) and the psi warrior gains +1 on attack rolls against targets that were concealed.",
     "The light bursts in the psi warrior's eyes, and he is dazzled for 1d4 rounds (-4 on attack rolls). " + ALLX),
    ("Perfect Archery", CLA, D, "Wis -1", "4+", None, "personal", "0", SELF,
     "The psi warrior can use missile weapons while engaged in melee, with no penalty and no retaliation.",
     "Quick thinking protects the psi warrior from retaliation while he shoots amid the chaos of battle. For 1 round he can use missile weapons even while engaged in melee, without the penalties the DM would apply for shooting while engaged. Adjacent enemies also gain no attack bonus and no free attack against him because of the shot.\n\n**Augment:** For every additional PSP spent when the power is used, its duration increases by 1 round, to a maximum of 5 rounds (8 PSPs in total). " + EXTRA,
     "The aim is precise: the psi warrior gains +1 on missile attack rolls while the power lasts.",
     "The psi warrior's mind scatters: he suffers -2 on missile attack rolls for the duration of the power. " + ALLX),
    ("Perfect Riposte", CLA, S, "Wis -5", "18+", "7/round", "touch", "1", "melee weapon touched",
     "Bonded with his melee weapon, the psi warrior strikes back at once when an enemy attacks him in melee and misses.",
     "The psi warrior takes on a menacing glow and forms a perfect bond with his melee weapon, which he must be wielding when he uses the power. While he pays the maintenance cost and wields the bonded weapon, he can immediately attack any creature that attacks him with a melee weapon or a natural attack and misses, as long as the creature is within reach of his weapon.\n\nThis counterattack is made outside the initiative order and does not use up the psi warrior's action for the round. In one round he can make as many counterattacks as the attacks of opportunity he is entitled to (*Player's Option: Combat & Tactics*: warriors have three, plus one per five levels). If he lets go of the weapon, the power ends.\n\n**Augment:** By spending 6 additional PSPs (24 PSPs in total), the psi warrior can use the power without spending his action for the round (preparation time 0). The extra PSPs must be declared before the power check and do not change the maintenance cost.",
     "The bond is perfect: the counterattack gains +2 on the attack roll.",
     "The bond breaks violently: the psi warrior suffers -2 on attack rolls with that weapon for 1d4 rounds. " + ALLX),
    ("Precognition, Defensive", CLA, D, "Wis -4", "4+", None, "personal", "1", SELF,
     "Seeing a split second into the future, the psi warrior improves his Armor Class and saving throws.",
     "The psi warrior's awareness extends a fraction of a second into the future, letting him better evade an opponent's blows. For 1 round per level, his Armor Class improves by 1 (AC goes down by 1) and he gains +1 on all saving throws. In any situation where his Dexterity adjustment would not apply to AC (surprised, held or helpless, for example), these bonuses do not apply. He can end the power whenever he wishes.\n\n**Augment:** The power can be augmented in either or both of these ways. " + EXTRA + "\n\n* For every 3 additional PSPs, the bonus to AC and saving throws increases by 1, to a maximum of +3 (10 PSPs in total).\n* With 6 additional PSPs, the power can be used without spending the action for the round (preparation time 0). With both augments at their maximum, the total cost is 16 PSPs.",
     "The glimpse of the future is clear: the bonus to AC and saving throws increases by 1 more, on top of any augment.",
     "The glimpse of the future blurs: the psi warrior suffers -1 to AC and saving throws for the whole duration of the power. " + ALLX),
    ("Shared Fate", CLA, D, "Int", "10+", None, "20 yards", "1", "2 living creatures within 30 feet of each other",
     "The psi warrior links the fates of two creatures: the damage one of them suffers, the other suffers too.",
     "The psi warrior temporarily links the fates of two creatures, which must be within 30 feet of each other when the power is used. Both make a saving throw vs. spell, and the link forms only if both fail. It lasts 1 turn per level of the psi warrior.\n\nWhile the link lasts, if one creature feels pain, so does the other. When one of them loses hit points, the other loses the same number. Only damage the creature actually suffers is transferred: if it is immune to an effect (such as a type of energy) or avoids it, the linked creature does not suffer it either. No other effect is transferred by the link.\n\nIf one of the linked creatures dies, the other must immediately make a saving throw vs. paralyzation, poison or death magic. If it fails, it suffers the effect of losing 2 experience levels (or 2 Hit Dice, for a monster). The lost levels return after 24 hours, with no need for restoration magic.\n\n**Augment:** For every 2 additional PSPs spent when the power is used, both creatures suffer a -1 penalty on their saving throws against it, to a maximum of -3 (16 PSPs in total). " + EXTRA,
     "The link is firm: both creatures suffer -2 on their saving throws (cumulative with the augment).",
     "The link takes hold of the wrong person. It joins the psi warrior to one of the two chosen creatures (picked at random by the DM), with no saving throw for either of them. The other creature is not affected. The link lasts for the power's normal duration, unless dispelled. " + ALLX),
    ("Prescience, Offensive", CLA, D, "Wis -4", "8+", None, "personal", "1", SELF,
     "Seeing a split second into the future, the psi warrior places his blows better and gains a damage bonus.",
     "The psi warrior's awareness extends a fraction of a second into the future, letting him better place his blows against an opponent. For 1 round per level, he gains +2 on damage rolls with his weapon attacks. He can end the power whenever he wishes.\n\n**Augment:** The power can be augmented in either or both of these ways. " + EXTRA + "\n\n* For every 3 additional PSPs, the damage bonus increases by 1, to a maximum of +3 more (17 PSPs in total, for a final bonus of +5).\n* With 6 additional PSPs, the power can be used without spending the action for the round (preparation time 0). With both augments at their maximum, the total cost is 23 PSPs.",
     "The glimpse of the future is clear: the damage bonus increases by 2 more, cumulative with the augment (base +4).",
     "The glimpse shows the wrong future. The psi warrior's first attack during the power misses automatically, because he strikes where he saw the enemy, not where the enemy is. After that, he suffers -2 on damage rolls until the duration ends. " + ALLX),
    ("Fate of One", CLA, S, "Int -3", "30", None, "personal", "0", SELF,
     "A limited omniscience lets the psi warrior reroll one saving throw, attack roll, or ability or proficiency check.",
     "A limited omniscience allows the psi warrior to reroll one saving throw, attack roll, or ability or proficiency check. Whatever the new result is, he must use it, even if it is worse than the original. Each roll can be repeated only once by this power.\n\nThe power can be used instantly, fast enough to gain its benefit in an emergency. Using it does not take up the psi warrior's movement or attack, but it counts as the one power with a preparation time of 0 that he can use in the round. If it is used to repeat a saving throw, he can use it even when it is not his turn.",
     "The vision is clear: the psi warrior can choose the better of the original roll and the new one, instead of having to accept the new one.",
     "The vision of the future splinters into too many possibilities. The psi warrior makes two new rolls instead of one, and must use the worst of the three results (the original and the two new ones). He is also disoriented, with -2 on saving throws for 1d4 rounds. " + ALL),
    ("Darkvision, Psionic", CLA, D, "Int", "8", None, "personal", "1", SELF,
     "The psi warrior sees in total darkness, in black and white, out to 60 feet.",
     "The psi warrior gains the ability to see in the dark. For 1 hour per level, he can see in total darkness out to 60 feet, with no light source. This sight is in black and white only: he cannot tell colors apart, but he sees shapes, relief, creatures and objects clearly. The power does not let him see through solid obstacles or reveal invisible creatures. He can end it whenever he wishes.",
     "The sight is sharp: the range doubles to 120 feet.",
     "The psi warrior's eyes adapt to the dark too well. For 1d4 turns he is sensitive to light: any strong light (nearby torches, lanterns, daylight) dazzles him, with -4 on attack rolls and -2 on saving throws while he is exposed to it. " + ALL),
    ("Precognition, Offensive", CLA, D, "Wis -4", "8+", None, "personal", "1", SELF,
     "Seeing a split second into the future, the psi warrior aims his blows better and gains an attack bonus.",
     "The psi warrior's awareness extends a fraction of a second into the future, letting him better aim his blows against an opponent. For 1 round per level, he gains +1 on attack rolls. He can end the power whenever he wishes.\n\n**Augment:** The power can be augmented in either or both of these ways. " + EXTRA + "\n\n* For every 3 additional PSPs, the attack bonus increases by 1, to a maximum of +3 more (17 PSPs in total, for a final bonus of +4).\n* With 6 additional PSPs, the power can be used without spending the action for the round (preparation time 0). With both augments at their maximum, the total cost is 23 PSPs.",
     "The glimpse of the future is clear: the attack bonus increases by 2 more, cumulative with the augment (base +3).",
     "The psi warrior sees the future too early and moves ahead of the enemy. For the whole duration of the power he suffers -2 on attack rolls, and he loses initiative in the next round. " + ALLX),

    ("Sever the Tie", PK, D, "Wis -3", "10", None, "50 yards", "1", "10-foot-radius burst",
     "A psychokinetic scythe cuts the bond between undead and the Negative Energy Plane, dealing 3d8 points of damage.",
     "This power severs the bond between an undead creature and the Negative Energy Plane, wounding or destroying it. The psi warrior's psychokinetic \"scythe\" inflicts 3d8 points of damage on all undead in the area of effect. A successful saving throw vs. spell halves the damage. Undead reduced to 0 hit points or fewer fall inert and crumble to dust (if corporeal) or slowly disperse (if incorporeal). Creatures that are not undead suffer no effect.",
     "The cut is clean and deep: the damage increases to 4d8, and the undead suffer -2 on the saving throw.",
     "The power fails, and the bond recoils like a whip. The psi warrior suffers 1d6 points of negative energy damage (no saving throw). " + ALL),
    ("Bolt", PK, D, "Int", "5+", None, "0", "1", "ammunition created",
     "The psi warrior creates 2d4 ectoplasmic bolts, arrows or sling bullets with a +1 bonus.",
     "The psi warrior creates 2d4 crossbow bolts, arrows or sling bullets of ectoplasm, suited to his size, which dissolve into their ectoplasmic particles when the duration ends or after they are shot. The duration is 1 round per level. The ammunition has +1 on attack and damage rolls and counts as a +1 magical weapon for the purpose of striking creatures that can only be harmed by magical weapons.\n\n**Augment:** For every 3 additional PSPs spent when the power is used, the ammunition's bonus on attack and damage rolls increases by 1, to a maximum of +3 (11 PSPs in total). " + EXTRA,
     "The ectoplasm condenses in abundance: the amount of ammunition doubles (4d4).",
     "The ectoplasm condenses misshapen, and no ammunition is created. " + ALLX),
    ("Keen Edge", PK, D, "Int -2", "8", None, "20 yards", "0", "1 weapon, or 50 missiles touching one another",
     "A piercing or slashing weapon becomes magically sharp, doubling its critical hit range.",
     "This power makes a weapon magically sharp, improving its ability to deal telling blows. The weapon's critical hit range is doubled: a natural 20 becomes 19-20, a range of 19-20 becomes 17-20, and a range of 18-20 becomes 15-20. The power works only on piercing or slashing weapons. If used on arrows or bolts, the keen edge of each missile ends after a single use, whether or not it hits the intended target (treat *shuriken* as arrows, not as thrown weapons, for this power). The duration is 1 turn.\n\nSeveral effects that increase a weapon's critical range do not add up, and the power cannot be used on natural weapons, such as claws.",
     "The edge is exceptionally keen: the duration of the power doubles.",
     "The blade wears away in the process: the weapon suffers -1 on attack rolls for as long as the power would have lasted. " + ALL),
    ("Concussive Detonation", PK, S, "Con -4", "22", None, "100 yards", "2", "20-foot-radius sphere",
     "A massive blast of telekinetic force inflicts 4d6 points of damage on everything in the area.",
     "A loud, echoing boom accompanies the blast of force created by the psi warrior. It is a massive explosion of telekinetic force that inflicts 4d6 points of force damage on all creatures and unattended objects in the area of effect. A successful saving throw vs. spell halves the damage. Objects that are not being carried or worn suffer full damage unless they make an item saving throw vs. crushing blow. Because the damage is pure force, it is not reduced by resistance or immunity to fire, cold, electricity or other forms of energy.",
     "The blast is more concentrated: the damage increases by 1d6 and the victims suffer -2 on the saving throw.",
     "The boom turns against the psi warrior, who suffers half the power's damage (2d6, no saving throw) and is deaf for 1d6 rounds. " + ALL),
    ("Weapon of Energy", PK, S, "Con -2", "12", None, "0", "1", "1 weapon wielded by the psi warrior",
     "The psi warrior's weapon is charged with cold, electricity or fire, for 1d6 extra points of damage per hit.",
     "The psi warrior infuses the weapon he is wielding with cold, electricity or fire energy, chosen when the power is used. For 1 round per level, each successful hit with the weapon inflicts 1d6 extra points of damage of the chosen type. Creatures immune to that type of energy do not suffer the extra damage. If the psi warrior drops or loses the weapon, the power ends.\n\nIf the table uses optional critical hit rules, a critical hit inflicts 1d10 extra points of energy damage (or 2d10 if the weapon's critical multiplier is x3, or 3d10 if it is x4).\n\nThe power can be used on a weapon that already deals energy damage. If the weapon already deals the same type of damage, the effects add up. If the power is used again on a weapon already under its effect, the new use replaces the old one, even if the energy types are different.",
     "The energy is intense: the extra damage of each hit becomes 2d6.",
     "The energy runs out of control and turns against the psi warrior. The DM rolls the type (1d3: 1 cold, 2 electricity, 3 fire), ignoring the psi warrior's choice, and he suffers 2d6 points of damage of that type (no saving throw). The weapon slips from his hands and stays charged with energy for 1d4 rounds: whoever wields it in that time suffers 1d6 points of damage of the same type per round. " + ALL),
    ("Stomp", PK, D, "Con", "3+", None, "20 feet", "1", "cone, 20 feet long and 20 feet wide at its end",
     "The psi warrior's stomp sends a shock wave along the ground, knocking creatures down.",
     "The psi warrior's stomp causes a psychokinetic shock wave that travels along the ground, toppling creatures and loose objects. The wave affects only creatures standing on the ground in the area of effect. Creatures that fail a saving throw vs. spell are thrown to the ground, fall prone and suffer 1d4 points of bludgeoning damage. A prone creature suffers -2 on attack rolls and loses its Dexterity bonus to AC until it stands up, which takes up its movement in the next round. Creatures that make the saving throw suffer no effect.\n\n**Augment:** For every additional PSP spent when the power is used, the damage increases by 1d4, to a maximum of 4d4 (6 PSPs in total). " + EXTRA,
     "The wave is more violent: creatures that fail the saving throw also drop whatever they are holding, and the saving throw suffers -2.",
     "The shock wave reverberates inward: the psi warrior falls to the ground, suffers 1d4 points of bludgeoning damage (no saving throw) and loses the next round's movement getting up. The ground around him cracks, forming rough terrain in a 10-foot radius (half movement) for 1d4 rounds. " + ALLX),
    ("Energy Ray", PK, D, "Con", "4", None, "20 yards", "1", "1 creature or object (ray)",
     "A ray of cold, electricity, fire or sonic energy inflicts 1d6 points of damage on one target.",
     "When he uses this power, the psi warrior chooses cold, electricity, fire or sonic. He creates a ray of the chosen energy, which springs from his fingertip and strikes a target within range, inflicting 1d6 points of damage if he succeeds on a missile attack roll with the ray (using his THAC0). There is no saving throw.\n\n* **Cold:** +1 point of damage per die (1d6+1).\n* **Electricity:** +3 on the attack roll if the target is wearing metal armor, and the psi warrior gains +2 on the check to overcome the creature's magic resistance or resistance to powers, if any.\n* **Fire:** +1 point of damage per die (1d6+1).\n* **Sonic:** -1 point of damage per die (1d6-1), and it ignores the hardness (damage resistance) of objects.",
     "The ray is precise and powerful: the damage increases by 1d6 and the attack roll gains +2.",
     "The energy turns against the psi warrior, who suffers 1d6 points of damage of the chosen type (no saving throw). " + ALL),
    ("Inertial Plating", PK, S, "Con -3", "18", "7/round", "personal", "1", SELF,
     "A psychokinetic barrier against the skin reduces the damage of every physical attack by 5 points.",
     "The psi warrior creates a psychokinetic barrier close to his skin that resists blows, cuts, stabs and slashes, and gives some protection against falls. The initial duration is 1 round, and he can keep the barrier in the following rounds by paying the maintenance cost.\n\nWhile the power lasts, every physical attack that hits him (weapons, natural attacks, missiles and punches) has its damage reduced by 5 points, whether or not the weapon is magical. The damage can drop to 0. The barrier does not protect against fire, cold, electricity, acid, spells or damaging psionic powers. It also absorbs half the damage he would suffer from a fall. He can end the power whenever he wishes, and it ends if he stops paying the maintenance cost.",
     "The barrier is dense: the damage reduction rises to 8 points per physical attack.",
     "The barrier hardens around the body like plaster drawn too tight. The psi warrior is immobile and crushed for 1d4 rounds (he cannot move or attack, and suffers 1d4 points of damage per round), and then the shell breaks. " + ALL),

    ("Body Adjustment", PM, D, "Con -2", "10+", None, "personal", "1", SELF,
     "The psi warrior takes control of his body's healing and cures himself of 1d8 points of damage.",
     "The psi warrior takes control of his own body's healing process, curing himself of 1d8 points of damage.\n\n**Augment:** For every 3 additional PSPs spent when the power is used, it cures 1d8 more points of damage, to a maximum of 4d8 (19 PSPs in total). " + EXTRA,
     "The healing is more efficient: the psi warrior recovers twice the damage cured (for example, 2d8 with no augment, or 6d8 with the augment to 3d8).",
     "The body reacts erratically. The psi warrior recovers no hit points and spends only half the PSPs (including the extra ones, if any)."),
    ("Energy Conversion", PM, S, "Con -3", "15", None, "personal (absorption); 30 yards (ray)", "1", "the psi warrior; 1 target (ray)",
     "The psi warrior absorbs energy attacks, stores the damage avoided and can release it as a ray.",
     "This power works like *energy containment*, except that, instead of radiating the absorbed energy as light, the psi warrior stores it and can release it later as a ray. During the round in which the power is active, he can absorb attacks based on electricity, fire, cold, heat and sound: he doubles the result of his saving throw against the attack. If he succeeds, he suffers no damage; if he fails, he suffers only half. The damage he avoids this way is stored as energy of the matching type.\n\nThe stored energy can be turned into a single ray. Shooting the ray takes an action and must be done by the end of the round after the power is used; after that, the energy dissipates as harmless light. The ray must be of one of the stored energy types (if there is more than one, the psi warrior chooses which to use, and the energy of the other types is lost). If the ray hits the target (an attack roll with the psi warrior's THAC0), the target suffers damage equal to the amount of energy of that type stored, to a maximum of 3 points of damage per level of the psi warrior. Anything above the maximum is lost.",
     "The absorption is perfect: during that round, saving throws against energy attacks succeed automatically, and the energy avoided is stored twice over.",
     "The psi warrior becomes an energy attractor for 1 turn: all his saving throws against energy attacks fail, causing full damage, and all the stored energy is lost."),
    ("Exhalation of the Black Dragon", PM, D, "Con", "8", None, "20 yards", "1", "1 creature or object (ray)",
     "The psi warrior spits vitriolic acid at a target for 3d6 points of damage.",
     "The psi warrior spits vitriolic acid from his mouth at the target. If he succeeds on a missile attack roll with the ray (using his THAC0), the target suffers 3d6 points of acid damage. There is no saving throw.",
     "The acid is more corrosive: the damage increases by 1d6 and the attack roll gains +2.",
     "The acid splashes back on the psi warrior, who suffers half the acid damage (no saving throw). " + ALL),
    ("Psionic Lion's Charge", PM, D, "Con -2", "5", None, "personal", "0", SELF,
     "When he charges, the psi warrior can make all the attacks he is entitled to in the round.",
     "The psi warrior gains a lion's powerful ability to charge. When he makes a charge, he can make all the attacks he is entitled to in the round (for example, the extra attacks of a high-level warrior, of specialization or of two-weapon fighting), instead of the single attack a charge normally allows. The power lasts only as long as the charge.\n\nThe psi warrior can use it with an instant thought, fast enough to gain the benefit as he charges. Using it does not take up his movement or attack, but it counts as the one power with a preparation time of 0 that he can use in the round. It can only be used on his own turn.",
     "The charge is ferocious: the psi warrior gains +2 on the attack rolls of all the attacks of the charge, cumulative with the normal charge bonus.",
     "The lion's instinct takes over. The psi warrior must charge the nearest creature, picked at random by the DM (ally, enemy or neutral), even if he does not want to, and makes only one attack, at -2. If there is no creature within charging range, he runs in a straight line to the limit of his movement and loses the round's attack. " + ALL),
    ("Vampiric Blade", PM, D, "Con -4", "8", None, "0", "1", "1 weapon wielded by the psi warrior",
     "The psi warrior's weapon feeds on its victims, giving him temporary hit points equal to half the damage dealt.",
     "The weapon the psi warrior wields begins to feed on the lives of its victims. For 1 round per level, whenever he wounds a living creature with the weapon, he gains temporary hit points equal to half the damage dealt (rounded down). These points absorb damage before normal hit points, do not heal wounds, and disappear 1 turn after they are gained. Temporary hit points from new blows do not add to earlier ones: the highest value always applies. He can never have more than 3 temporary hit points per level.\n\nThe power affects the weapon only while it stays in his hands or until the duration expires. If he drops or loses the weapon, the power ends.",
     "The blade is voracious: the psi warrior gains temporary hit points equal to the total damage dealt, instead of half.",
     "The blade turns against its wielder. The first time the psi warrior wounds a creature during the duration, the weapon drains his life instead of feeding him: he suffers damage equal to half the damage dealt (10 points at most, no saving throw), and the power ends. " + ALL),
    ("Resist Death", PM, S, "Con -3", "20", None, "personal", "1", SELF,
     "A shield of life force and psionic energy protects the psi warrior from energy drain and death effects.",
     "The psi warrior combines his life force with psionic energy in a shield that protects him from negative energy attacks. For 1 turn per level, the power prevents energy drain (the loss of levels or Hit Dice) and any other negative energy effects, such as the touch of a *wight*, a spectre or a vampire. While the power lasts, he gains +4 on saving throws against death spells and psionic or magical death effects. If the effect does not normally allow a saving throw, he is entitled to one vs. paralyzation, poison or death magic, with the same +4.\n\nThe power does not restore levels already drained and does not protect against other types of attack, even if they may be deadly (swords, fire, poison and so on).",
     "The shield is firm: the bonus on saving throws against death effects rises to +6.",
     "The shield turns inside out and attracts negative energy instead of repelling it. For the power's normal duration, the psi warrior suffers -2 on saving throws vs. death and -2 to AC against attacks by undead, and any energy drain that strikes him affects one more level or Hit Die. He also suffers 1d6 points of damage (no saving throw). " + ALL),
    ("Rage of the Remorhaz", PM, S, "Con -5", "24", None, "personal", "1", SELF,
     "The psi warrior's skin glows red and burns whatever touches it for 4d6 points of fire damage.",
     "The psi warrior's skin pulses with a red glow, generating heat so intense that anything that touches his body suffers 4d6 points of fire damage. Creatures that hit him with natural or unarmed attacks (including punches, bites, claws and grappling) suffer this damage with each hit. Creatures that hit him with melee weapons do not suffer the heat damage, but their weapons do: with each hit, the weapon must make an item saving throw vs. magical fire. If it fails, weapons of wood, leather or bone burn and are destroyed, and metal weapons are warped by the heat, with -1 on attack and damage rolls (cumulative with each failure; the weapon is destroyed when it reaches -3). Magical weapons add their enchantment bonus to the saving throw. Creatures immune to fire suffer no damage.\n\nThe psi warrior and his belongings are immune to his own heat, but are neither resistant nor immune to heat from other sources. The duration is 1 round per level, and he can end the power whenever he wishes.",
     "The heat is even more intense: the damage of the touch increases to 5d6, and weapons make the item saving throw at -2.",
     "The heat turns inward. The psi warrior loses his immunity to his own heat and immediately suffers 4d6 points of fire damage (no saving throw). His clothes and nonmagical belongings catch fire, and he goes on suffering 1d6 points of damage per round for 1d4 rounds, until the flames go out. The power has no effect. " + ALL),
    ("Touchsight", PM, D, "Con", "10+", None, "personal; 60-foot field", "1", SELF,
     "A subtle telekinetic field lets the psi warrior feel everything within 60 feet, even in darkness.",
     "The psi warrior generates a subtle telekinetic field of mental contact that lets him \"feel\" his surroundings even in total darkness or when his sight would be blocked by the physical environment. The field extends 60 feet from him. The duration is 1 round per level, and he can end the power whenever he wishes.\n\nWhile the field lasts, he ignores the effects of invisibility, darkness and concealment, although he must have line of effect to a creature or object to perceive it (solid barriers block the field). He needs no checks to notice creatures: he perceives and precisely locates all creatures within 60 feet. In many circumstances, comparing his normal senses with what the field reveals is enough to tell visible, invisible, hidden and concealed creatures apart.\n\n**Augment:** For every 2 additional PSPs spent when the power is used, the radius of the field increases by 10 feet, to a maximum of 90 feet (16 PSPs in total). " + EXTRA,
     "The contact is sharp: the radius of the field increases by 30 feet at no additional cost, on top of the augment.",
     "The field turns inside out and transforms every detail of the surroundings into pain. For 1d4 rounds, the psi warrior is blind and stunned (-4 on attack rolls and no Dexterity bonus to AC). " + ALLX),
    ("Psionic Scent", PM, D, "Con", "5", None, "personal", "1", SELF,
     "The psi warrior gains a monster's keen sense of smell, to detect enemies and follow trails.",
     "The psi warrior gains an enhanced sense of smell, like the scent ability of some monsters. It lets him detect approaching enemies, sniff out hidden ones and track by smell. He identifies familiar odors the way humanoids identify familiar sights. The duration is 1 turn per level.\n\nHe detects opponents within 30 feet by smell. If the opponent is upwind (the wind blows from the opponent to the psi warrior), the range increases to 60 feet; if downwind, it drops to 15 feet. Strong odors, such as smoke or rotten garbage, are detected at twice these ranges. Overpowering odors, such as skunk musk or a troglodyte's stench, are detected at three times the normal range.\n\nWhen he detects an odor, the exact location of its source is not revealed, only its presence somewhere within range. He can spend the round's movement to note the direction of the odor. Whenever he comes within 5 feet of the source, he pinpoints it.\n\nHe can follow trails by scent. To find or follow one, the DM calls for a Wisdom check (or the use of the tracking proficiency, if he has it). For a fresh trail the check is normal and unmodified, no matter what surface holds the scent. The difficulty goes up or down with the strength of the quarry's odor, the number of creatures and the age of the trail: for each hour the trail is cold, the check suffers -2. Otherwise, the ability follows the tracking rules. Tracking by psionic scent ignores the effects of surface conditions and poor visibility.",
     "The scent is keen: all detection ranges double, and the tracking check gains +2.",
     "The senses short-circuit. The psi warrior is overwhelmed by the odors around him and cannot tell smells apart for 1d4 turns; every strong smell (his own included) leaves him nauseated, with -2 on attack rolls during that time. " + ALL),
    ("Vigor", PM, D, "Con", "4", None, "personal", "1", SELF,
     "The psi warrior fills with energy and gains 5 temporary hit points.",
     "The psi warrior fills with energy, gaining 5 temporary hit points. These points absorb damage before normal hit points and disappear when the power ends, without healing any wound. The duration is 1 round per level. Using the power again while an earlier use is still active only replaces the old temporary hit points (if any remain) with the new ones; they do not add up.",
     "The vigor is abundant: the psi warrior gains twice as many temporary hit points.",
     "The psi warrior's body rebels against the excess of energy. He gains no temporary hit points, suffers 1d6 points of damage from muscle spasms (no saving throw) and is exhausted, with -1 on attack rolls for 1d4 rounds. " + ALL),
    ("Sustenance", PM, D, "Con", "5", None, "personal", "1", SELF,
     "The psi warrior's body makes its own nourishment, enough for a day without food or water.",
     "The psi warrior can go a day without food and water. Each time he uses this power, his body makes enough solid and liquid nourishment to meet his needs for 24 hours. The power can be used again each day to keep up the effect, but it does not replace sleep or rest, and it does not heal wounds or remove hunger or thirst built up before it was used (he only stops building them up during that time).",
     "The body produces an excess of nutrients: the sustenance lasts 3 days instead of 1.",
     "The body makes the wrong substance. The psi warrior is bloated and nauseated for 1d4 turns, with -2 on attack rolls during that time, and receives no sustenance. " + ALL),
    ("Evade Burst", PM, D, "Con -2", "8+", None, "personal", "0", SELF,
     "Shedding a false ectoplasmic shell, the psi warrior escapes an area attack unharmed if he makes his saving throw.",
     "The psi warrior sheds a false ectoplasmic shell, which lets him slip out of the reach of a harmful effect. When he uses this power along with a successful saving throw against an attack that normally inflicts half damage on a successful save (such as a *fireball*, a dragon's breath or a lightning bolt), he suffers no damage.\n\nThe power can be used with an instant thought, fast enough to save him if he suddenly comes within reach of a dangerous effect. Using it does not take up his movement or attack, but it counts as the one power with a preparation time of 0 that he can use in the round. It can even be used when it is not his turn. It must be declared before the saving throw, and the PSPs are spent even if the saving throw fails.\n\n**Augment:** By spending 6 additional PSPs (14 PSPs in total), he suffers only half damage even if he fails the saving throw. The extra PSPs must be declared along with the power.",
     "The shell is perfect: the psi warrior gains the benefit of the augment (half damage on a failure) at no additional cost.",
     "The shell comes loose too late and wraps around the psi warrior. He suffers the full damage of the effect, with no saving throw, and is trapped in ectoplasm for 1d4 rounds (no movement and -2 to AC). " + ALLX),

    ("Dimension Hop", PP, D, "Int -2", "3+", None, "10 feet", "0", SELF,
     "The psi warrior vanishes and reappears up to 10 feet away, ready to act.",
     "With a soft tinkle, the psi warrior vanishes and reappears nearby. He moves instantly to an unoccupied space up to 10 feet away, within his line of sight. Unlike *dimensional door*, the hop causes no disorientation: he can act normally after reappearing. Using it does not take up his movement or attack, but it counts as the one power with a preparation time of 0 that he can use in the round.\n\n**Augment:** For every additional PSP spent when the power is used, he can move 5 feet farther, to a maximum of 30 feet (7 PSPs in total). " + EXTRA,
     "The hop is longer: the range doubles at no additional cost (20 feet, or up to 60 feet with the maximum augment).",
     "The hop fails, and the psi warrior reappears in a random direction (at the DM's discretion), up to 10 feet away, disoriented: he cannot act in the next round. " + ALLX),
    ("Burst", PP, D, "Int", "3", None, "personal", "0", SELF,
     "A burst of speed raises the psi warrior's movement rate by 4 for 1 round.",
     "This power increases the psi warrior's movement rate (MV) by 4. He can use it with an instant thought, fast enough to gain the benefit before he moves in his own round. Using it does not take up his movement or attack, but it counts as the one power with a preparation time of 0 that he can use in the round. It can only be used on his own turn. The duration is 1 round.",
     "The burst is explosive: the movement increase rises to +8 MV.",
     "The psi warrior's muscles lock for an instant: his movement rate drops by 4 during the round. " + ALL),
    ("Baleful Teleport", PP, S, "Wis -5", "20", None, "20 yards", "2", "1 corporeal creature",
     "The psi warrior scatters tiny portions of the target's body, inflicting 7d6 points of damage.",
     "By means of psychoportation, the psi warrior scatters tiny portions of the target's body, inflicting 7d6 points of damage. A successful saving throw vs. paralyzation, poison or death magic halves the damage. The power affects only corporeal creatures, and a creature protected by *Time/Space Anchor* is immune to its effects.",
     "The scattering is precise: the damage increases by 1d6 and the victim suffers -2 on the saving throw.",
     "The scattering runs out of control and the particles reassemble in the wrong place. He spends all the PSPs. Roll 1d6: on 1-3, the power strikes the psi warrior himself, who suffers half its damage (no saving throw); on 4-6, it strikes a random creature within 10 feet of the target (ally or not, picked by the DM), which suffers full damage (no saving throw). If there is no other creature nearby, the psi warrior suffers the 1-3 result."),
    ("Dimension Swap", PP, D, "Int -4", "5+", None, "20 yards", "1", "the psi warrior and 1 ally",
     "The psi warrior instantly trades places with an ally.",
     "The psi warrior instantly trades places with a designated ally within range. The power can only swap the psi warrior with an ally: he can never swap two allies without being part of the exchange himself. It affects creatures of Large size or smaller. The psi warrior and the ally take the objects they carry with them, but not other creatures. An ally who does not want to take part is entitled to a saving throw vs. spell, and the power fails if it succeeds.\n\n**Augment:** For every 2 additional PSPs spent when the power is used, it can affect an ally one size category larger, to a maximum of Gargantuan (9 PSPs in total). " + EXTRA,
     "The swap reaches farther: the range doubles (40 yards) at no additional cost.",
     "The swap gets scrambled and sends the psi warrior to the wrong place. He spends all the PSPs, including the extra ones. The intended ally is not affected, and the psi warrior trades places with a random target within range. Roll 1d6: on 1-3, it is a creature that is not an ally (enemy or neutral), picked by the DM; it gets no saving throw and is surprised for 1 round, but the psi warrior also arrives disoriented and loses initiative in the next round. On 4-6, it is an object of Large size or smaller, picked by the DM (a statue, a cart, a door, a pile of crates); it appears where the psi warrior was and may fall on or hit anyone nearby (1d6 points of damage, at the DM's discretion). If there is no valid target for the result, use the other one. If there is neither, he is only disoriented and suffers -2 on attack rolls in the next round."),
    ("Call Weaponry", PP, D, "Int", "3", None, "0", "1", "1 weapon",
     "The psi warrior calls a weapon out of thin air into his hand.",
     "The psi warrior calls a weapon \"out of nowhere\" into his hand (it is actually a real weapon from another place in space and time). He does not need to see or know the weapon: he cannot call a specific one, only name the type (long sword, short bow, warhammer or any other). If he calls a missile weapon, it comes with 3d6 nonmagical bolts, arrows or sling bullets, as appropriate. The weapon is made of common materials, suited to its type and to his size, and can be recognized by the astral glow it gives off.\n\nThe duration is 1 round per level, and he can end the power whenever he wishes. If he lets go of the weapon for 2 or more consecutive rounds, it automatically returns to where it came from.\n\nThe called weapon counts as a magical weapon for the purpose of striking creatures that can only be harmed by magical weapons (like a +1 weapon), but gives no bonus on attack and damage rolls.",
     "The weapon arrives in perfect condition: it gains +1 on attack and damage rolls.",
     "The weapon arrives defective, cracked or rusted: it suffers -2 on attack and damage rolls and may break with each hit (50% chance on the first hit, 75% on the second and 100% on the third). " + ALL),
    ("Wall Walker", PP, D, "Dex", "5", None, "personal", "1", SELF,
     "The psi warrior can walk on walls and ceilings at half his normal movement.",
     "The psi warrior can walk on vertical surfaces or even cross ceilings, with no climbing checks and no need of the climb walls skill. Because he must keep at least one foot on the wall or ceiling at all times, he cannot jump or run, and he moves at half his normal movement. He keeps his Dexterity bonus to Armor Class, if any, and his opponents gain no special bonus against him. The duration is 1 round per level.",
     "The psi warrior moves with a firmer step: he can move at three-quarters of his normal movement instead of half.",
     "The psi warrior's sense of \"down\" turns the wrong way. The power has no effect, and he spends all the PSPs. Roll 1d6: on 1-3, gravity pulls him up. He is thrown toward the ceiling, up to 10 feet high (or to the ceiling, if it is closer), and suffers 1d6 points of damage when he hits it. Then he falls back, suffering 1d6 more points of damage from the fall. If there is no ceiling within 30 feet, he rises 10 feet and suffers only the damage of the fall. On 4-6, gravity holds him to the surface where he was (usually the floor), with his feet stuck for 1d4 rounds. He cannot move or retreat, and loses his Dexterity bonus to AC until the effect ends."),
    ("Freedom of Movement, Psionic", PP, S, "Int -3", "16", None, "personal", "1", SELF,
     "The psi warrior moves and attacks normally despite magic or powers that would hold him back.",
     "This power works like the priest spell *freedom of movement* in the *Player's Handbook*, but affects only the psi warrior. For 1 turn per level, he can move and attack normally, even under the influence of spells or powers that usually impede movement, such as *hold person*, *slow*, *web* and similar effects. He can also move and attack normally underwater, even with slashing weapons, but the power does not let him breathe underwater.",
     "For the duration, the psi warrior also ignores the effects of difficult terrain (mud, deep snow, shallow quicksand), with no loss of movement.",
     "The power is reversed: for 1d4 rounds, the psi warrior's body is paralyzed as if under the effect of the *hold person* spell."),
    ("Duodimensional Weapon", PP, D, "Con", "8", None, "personal", "1", "1 slashing or piercing weapon wielded by the psi warrior",
     "One dimension of the psi warrior's weapon becomes thin as paper, improving its critical hit range.",
     "The psi warrior makes one dimension of the weapon he wields as flat and sharp as a sheet of paper, improving its ability to deal telling blows. The weapon's critical hit range goes from 20 to 19-20. This benefit does not add to other effects that improve the weapon's critical range (such as the *Keen Edge* power or a *keen* weapon): the best range always applies.\n\nThe weapon's third spatial dimension still exists, but is temporarily shifted to the Ethereal Plane. For this reason, the power has no effect against ethereal or incorporeal targets: the weapon still strikes normally (if it can harm them), but without the improved critical range.\n\nThe power can only be used on slashing or piercing weapons. The duration is 1 turn per level. If the psi warrior lets go of the weapon, the power ends.",
     "The edge is even finer: the critical hit range becomes 18-20.",
     "The weapon the psi warrior is trying to affect shatters, inflicting 1d4 points of damage on him."),
    ("Evade Attack", PP, D, "Dex", "8", None, "personal", "0", SELF,
     "A shimmering blue sphere turns aside the free attack an opponent would get when the psi warrior withdraws.",
     "A blue, translucent, shimmering sphere suddenly appears around the psi warrior, lasting only long enough to turn aside one attack. He distorts space and briefly creates this sphere, which deflects the free attack an opponent would make when he moves away from melee. When he uses the power as he moves out of an enemy's reach, he suffers no free attack and the opponent gains no attack bonus because of the movement. The power protects only against withdrawal movement and lasts only an instant. It can be used when it is not his turn, once per round.",
     "The sphere protects against all the attacks of opportunity the psi warrior would receive for moving past more than one adversary.",
     "Space folds the wrong way. The psi warrior is thrown 10 feet in a random direction (at the DM's discretion, preferably toward an enemy), loses the rest of the round's movement, and the opponent who was threatening him attacks with a +4 bonus. " + ALL),
    ("Inconstant Location", PP, S, "Dex -3", "24", None, "personal", "1", SELF,
     "The psi warrior flickers across the battlefield, teleporting at the start of each of his turns.",
     "The psi warrior's body seems to flicker, its outline vaguely blurred, as he vanishes and reappears across the battlefield. He teleports from one side to the other, making it hard for enemies to corner him. At the start of each of his turns, he can teleport to any other space to which he has line of sight, as long as it is no farther than he could move with one round's normal movement. He can take objects with him, as long as their weight does not exceed his maximum load. The transport is instantaneous and does not provoke free attacks from opponents around him. After teleporting, he can take his actions for the round normally. He does not have to change places every round, but the duration counts just the same. The duration is 10 rounds.",
     "The flickering is intense: the range of each teleport doubles, and the psi warrior gains +2 to AC in any round in which he teleports.",
     "The psi warrior's location becomes truly inconstant, and out of his control. For 1d4 rounds, at the start of each turn, the DM picks a random space within 30 feet and line of sight, and the psi warrior is teleported there, possibly into the middle of his enemies. He loses initiative in those rounds and cannot choose the destination. Then the power ends. " + ALL),
]


def slug(title):
    return "psi_warrior_" + re.sub(r"[^a-z0-9]+", "_", title.lower().replace("'", "")).strip("_")


def power(row):
    title, discipline, tier, raw, cost, maintenance, rng, prep, area, brief, effect, success, twenty = row
    m = re.fullmatch(r"(Wis|Int|Con|Dex)(?: (-\d+))?", raw)
    full = f"{effect}\n\nPower Score - {success}\n\n20 - {twenty}"
    first = cost.rstrip("+")
    return {
        "id": slug(title),
        "title": title,
        "wikiPageTitle": f"{title} (HomeBrew)",
        "redirectAliases": [],
        "discipline": discipline,
        "powerTier": tier,
        "exclusiveClasses": ["Psi Warrior"],
        "powerScore": {"raw": raw, "baseAbility": ABILITY[m.group(1)], "modifier": int(m.group(2) or 0)},
        "pspCost": {"initial": cost, "maintenance": maintenance or "na", "summary": f"{cost}/{maintenance}" if maintenance else cost},
        "tacticalCombat": None,
        "parameters": {"range": rng, "preparationTime": prep, "areaOfEffect": area, "prerequisites": []},
        "description": {
            "briefSummary": brief,
            "sections": {"effect": effect, "powerScoreRollResults": {"powerScoreSuccess": success, "criticalFailure20": twenty}},
            "fullText": full,
            "rawWikitext": "",
        },
        "sources": [{"book": "HomeBrew", "page": None}],
        "categories": ["Psionic Powers", f"{tier} Psionic Powers", f"{discipline} Psionic Powers", "HomeBrew Psionic Powers"],
    }


CONTENT = """**HomeBrew class**, adapted from the Psychic Warrior of D&D 3.5 to the *Complete Psionics Handbook*.

**Ability Requirements:** Strength 13, Intelligence 12, Wisdom 15, Constitution 11
**Prime Requisites:** Strength and Wisdom
**Races Allowed:** Human and half-elf; any other race with the DM's approval
**Alignment:** Any

The psi warrior is a fighter whose latent psionic talent was awakened by extreme physical and mental discipline. He casts no spells and studies no arcane lore: he manifests a limited number of psionic powers, almost always meant to strengthen his own body, his senses or his blows in combat.

The psi warrior belongs to the warrior group. He rolls d8 for hit points up to 9th level and gains 3 hit points per level after that. He uses the fighter's experience table, weapon and nonweapon proficiency slots (weapon specialization included), number of attacks per round, exceptional Strength, Constitution bonus, starting money and racial level limits. If his Strength and Wisdom are both 16 or more, he gains a 10% bonus to the experience points he earns. A psi warrior has no kits and cannot be multi-classed or dual-classed.

### Level Progression

| Level | THAC0 | Devotions | Sciences |
|---|---|---|---|
| 1 | 20 | 2 | — |
| 2 | 20 | 2 | — |
| 3 | 18 | 3 | 1 |
| 4 | 18 | 3 | 1 |
| 5 | 16 | 4 | 1 |
| 6 | 16 | 4 | 2 |
| 7 | 14 | 5 | 2 |
| 8 | 14 | 5 | 2 |
| 9 | 12 | 6 | 3 |
| 10 | 12 | 6 | 3 |
| 11 | 10 | 7 | 3 |
| 12 | 10 | 8 | 4 |
| 13 | 8 | 8 | 4 |
| 14 | 8 | 9 | 4 |
| 15 | 6 | 10 | 5 |
| 16 | 6 | 10 | 5 |
| 17 | 4 | 11 | 5 |
| 18 | 4 | 12 | 6 |
| 19 | 2 | 12 | 6 |
| 20 | 2 | 13 | 6 |

### Saving Throws

At each level, the better of the warrior and the psionicist saving throws.

| Level | Paralyzation, Poison or Death Magic | Rod, Staff or Wand | Petrification or Polymorph | Breath Weapon | Spell |
|---|---|---|---|---|---|
| 1-4 | 13 | 15 | 10 | 16 | 15 |
| 5-6 | 11 | 13 | 9 | 13 | 14 |
| 7-8 | 10 | 12 | 9 | 12 | 13 |
| 9-10 | 8 | 10 | 8 | 9 | 11 |
| 11-12 | 7 | 9 | 8 | 8 | 10 |
| 13-14 | 5 | 7 | 6 | 5 | 8 |
| 15-16 | 4 | 6 | 5 | 4 | 7 |
| 17+ | 3 | 5 | 4 | 4 | 6 |

### Psionic Powers

* The psi warrior chooses his powers only from the psi warrior list, in four disciplines, all open from 1st level: Clairsentience, Psychokinesis, Psychometabolism and Psychoportation. His powers have no prerequisites, he has no primary discipline, and the psionicist's rule of two devotions per science in each discipline does not apply.
* PSPs at 1st level: the base score for Wisdom, plus the modifiers for Intelligence and Constitution (*Complete Psionics Handbook*, Table 5). Each new level: 8 + the Wisdom modifier.
* He recovers PSPs in the same way as a psionicist, but never during combat.
* In one round he can use one normal power plus one power with a preparation time of 0. Devotions can never be combined.
* He has no defense modes and cannot have a wild talent.

### Benefits

* +1 on saving throws against mental and psionic attacks and charm effects.
* Psionic Detection as a free nonweapon proficiency.
* Nonweapon proficiencies of the General, Warrior and Psionicist groups at their normal slot cost; those of other groups cost one extra slot.

### Hindrances

* A psi warrior who wears armor heavier than studded leather loses access to his PSPs for that day. Shields are allowed; hide armor is not."""

RULE = {
    "id": "hb_ch01_psi_warrior",
    "book": "HB",
    "chapterNumber": 1,
    "chapterTitle": "Character Classes",
    "breadcrumbs": "HomeBrew > Character Classes > Psi Warrior",
    "topic": "Psi Warrior (HomeBrew)",
    "ruleType": "optional_rule",
    "summary": "A HomeBrew class of the warrior group: a fighter with a limited number of psionic powers that strengthen his body, his senses and his blows.",
    "content": CONTENT,
    "tables": [],
    "relatedRuleIds": ["cpsih_ch01_psionic_strength_points", "cpsih_ch02_power_checks"],
    "relatedSpells": [],
    "relatedMagicItems": [],
    "searchKeywords": ["psi warrior", "psychic warrior", "homebrew", "psionics", "warrior", "PSP"],
}


def upsert(records, new):
    at = {r["id"]: i for i, r in enumerate(records)}
    changed = 0
    for r in new:
        if r["id"] not in at:
            records.append(r)
            changed += 1
        elif records[at[r["id"]]] != r:
            records[at[r["id"]]] = r
            changed += 1
    return changed


def main():
    dry = "--dry-run" in sys.argv
    for path, new in ((RULES, [RULE]), (POWERS, [power(p) for p in POWER_LIST])):
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        changed = upsert(data, new)
        print(f"{os.path.basename(path)}: {changed} registros novos ou mudados")
        if changed and not dry:
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(json.dumps(data, indent=2, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
