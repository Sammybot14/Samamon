#!/usr/bin/env python3
"""
Demo script for Samamon game.
Shows off the main features of the game.
"""

from creature import create_creature, CREATURE_SPECIES, MOVES
from player import Player
from battle import Battle
from area import AREAS

print("=" * 60)
print("                   SAMAMON DEMO")
print("=" * 60)
print()

# Demo 1: Creature System
print("=== CREATURE SYSTEM ===")
print(f"\nTotal Creature Species: {len(CREATURE_SPECIES)}")
print(f"Total Moves: {len(MOVES)}")
print()

print("Sample Creatures:")
for species_name in list(CREATURE_SPECIES.keys())[:3]:
    creature = create_creature(species_name, level=10)
    print(f"  - {creature}")
    print(f"    Stats: ATK {creature.attack} | DEF {creature.defense} | SPD {creature.speed}")
    print(f"    Moves: {', '.join([m.name for m in creature.moves])}")
    print()

# Demo 2: Area System
print("\n=== AREA SYSTEM ===")
print(f"\nTotal Areas: {len(AREAS)}")
print("\nSample Areas:")
for area_name in list(AREAS.keys())[:3]:
    area = AREAS[area_name]
    print(f"  - {area['name']}")
    print(f"    {area['description']}")
    print(f"    Creatures: {', '.join(area['creatures'])}")
    print(f"    Level Range: {area['min_level']}-{area['max_level']}")
    print()

# Demo 3: Battle System
print("\n=== BATTLE SYSTEM ===")
player_creature = create_creature("Flamby", level=10)
opponent_creature = create_creature("Aquillo", level=10)

print(f"\nBattle: {player_creature.name} vs {opponent_creature.name}")
print(f"  {player_creature.name}: {player_creature.hp}/{player_creature.max_hp} HP")
print(f"  {opponent_creature.name}: {opponent_creature.hp}/{opponent_creature.max_hp} HP")

battle = Battle(player_creature, opponent_creature, is_wild=True)

if player_creature.moves:
    move = player_creature.moves[0]
    _, message = battle.player_attack(move)
    print(f"\n  {message}")
    print(f"  {opponent_creature.name}: {opponent_creature.hp}/{opponent_creature.max_hp} HP remaining")

# Demo 4: Catching System
print("\n\n=== CATCHING SYSTEM ===")
print(f"\nAttempting to catch {opponent_creature.name}...")
success, message = battle.attempt_catch(catch_rate=0.6)
print(f"  {message}")
print(f"  Success: {success}")

# Demo 5: Player System
print("\n\n=== PLAYER SYSTEM ===")
player = Player("Demo Trainer")
print(f"\n{player}")

# Add some creatures
for species in ["Flamby", "Aquillo", "Verdant"]:
    creature = create_creature(species, level=5)
    player.add_creature(creature)

print(f"\nParty Size: {len(player.party)}/6")
print("\nParty Members:")
for i, creature in enumerate(player.party, 1):
    print(f"  {i}. {creature}")

# Demo 6: Game Features
print("\n\n=== GAME FEATURES ===")
features = [
    "✓ 10 unique creature types with different stats and abilities",
    "✓ 8 diverse areas to explore",
    "✓ Turn-based battle system",
    "✓ Creature catching mechanics",
    "✓ Party management (up to 6 creatures)",
    "✓ Item system (Potions and Samaballs)",
    "✓ Level-based difficulty scaling",
    "✓ Type-based stat modifiers",
    "✓ Move accuracy and power system",
    "✓ HP-based catch rate calculations"
]

print()
for feature in features:
    print(feature)

print("\n" + "=" * 60)
print("To play the game, run: python game.py")
print("=" * 60)
