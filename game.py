"""
Samamon - A Pokemon-like creature catching and battling game.

Main game module that runs the game loop and handles user interaction.
"""

import random
import sys
from typing import Optional

from creature import create_creature, create_wild_creature, CREATURE_SPECIES
from area import AREAS, get_area_info, list_all_areas
from battle import Battle
from player import Player


class Game:
    """Main game class that manages the game state and loop."""
    
    def __init__(self):
        self.player: Optional[Player] = None
        self.in_battle = False
        self.running = True
        
    def start(self):
        """Start the game."""
        self.display_title()
        self.create_player()
        self.choose_starter()
        self.main_loop()
    
    def display_title(self):
        """Display game title and introduction."""
        print("=" * 60)
        print("                        SAMAMON")
        print("          A Creature Catching and Battling Adventure")
        print("=" * 60)
        print("\nWelcome to the world of Samamon!")
        print("In this world, mysterious creatures called Samamon roam free.")
        print("Your goal is to catch and train these creatures!")
        print()
    
    def create_player(self):
        """Create the player character."""
        name = input("What is your name, trainer? ").strip()
        if not name:
            name = "Trainer"
        
        self.player = Player(name)
        print(f"\nWelcome, {self.player.name}! Your adventure begins now!\n")
    
    def choose_starter(self):
        """Let player choose their starter creature."""
        print("Professor Oak: Hello! Let me give you your first Samamon!")
        print("\nChoose your starter creature:")
        print("1. Flamby (Fire) - A small flame creature with a fiery tail")
        print("2. Aquillo (Water) - A water-dwelling creature with flowing fins")
        print("3. Verdant (Grass) - A plant-like creature covered in leaves")
        
        while True:
            choice = input("\nEnter your choice (1-3): ").strip()
            
            if choice == "1":
                starter = create_creature("Flamby", level=5)
                break
            elif choice == "2":
                starter = create_creature("Aquillo", level=5)
                break
            elif choice == "3":
                starter = create_creature("Verdant", level=5)
                break
            else:
                print("Invalid choice. Please enter 1, 2, or 3.")
        
        self.player.add_creature(starter)
        print(f"\nYou received {starter.name}!")
        print(f"{starter}\n")
    
    def main_loop(self):
        """Main game loop."""
        print("Type 'help' for a list of commands.\n")
        
        while self.running:
            try:
                self.display_status()
                command = input("> ").strip().lower()
                self.process_command(command)
            except KeyboardInterrupt:
                print("\n\nThanks for playing Samamon!")
                break
            except Exception as e:
                print(f"Error: {e}")
    
    def display_status(self):
        """Display current player status."""
        area = AREAS[self.player.current_area]
        print(f"\n--- {area['name']} ---")
        active = self.player.get_active_creature()
        if active:
            print(f"Active Creature: {active}")
        print(f"Potions: {self.player.potions} | Samaballs: {self.player.samaballs}")
    
    def process_command(self, command: str):
        """Process user commands."""
        if command in ["help", "h", "?"]:
            self.show_help()
        elif command in ["explore", "e"]:
            self.explore()
        elif command in ["party", "p"]:
            self.show_party()
        elif command in ["travel", "t"]:
            self.travel()
        elif command in ["heal", "rest"]:
            self.heal_party()
        elif command in ["status", "s"]:
            self.show_detailed_status()
        elif command in ["areas", "a"]:
            self.show_areas()
        elif command in ["quit", "q", "exit"]:
            self.running = False
            print("\nThanks for playing Samamon!")
        else:
            print("Unknown command. Type 'help' for available commands.")
    
    def show_help(self):
        """Show available commands."""
        print("\n=== COMMANDS ===")
        print("explore (e)  - Explore current area to find wild Samamon")
        print("party (p)    - View your Samamon party")
        print("travel (t)   - Travel to a different area")
        print("areas (a)    - List all available areas")
        print("heal (rest)  - Rest and heal your party")
        print("status (s)   - View detailed status")
        print("help (h)     - Show this help message")
        print("quit (q)     - Exit the game")
        print()
    
    def explore(self):
        """Explore the current area and potentially encounter a wild creature."""
        print("\nYou venture into the wild...")
        
        # Random encounter chance
        if random.random() < 0.7:  # 70% encounter rate
            wild_creature = create_wild_creature(self.player.current_area)
            print(f"\nA wild {wild_creature.name} appeared!")
            print(f"{wild_creature}\n")
            self.start_battle(wild_creature)
        else:
            print("Nothing appeared this time. Try exploring again!")
    
    def start_battle(self, opponent: "Creature"):
        """Start a battle with a wild creature."""
        active = self.player.get_active_creature()
        
        if not active:
            print("You have no creatures able to battle!")
            return
        
        battle = Battle(active, opponent, is_wild=True)
        
        while active.is_alive() and opponent.is_alive():
            print(f"\n{active.name}: {active.hp}/{active.max_hp} HP")
            print(f"{opponent.name}: {opponent.hp}/{opponent.max_hp} HP")
            print("\nWhat will you do?")
            print("1. Fight")
            print("2. Catch")
            print("3. Item")
            print("4. Run")
            
            choice = input("> ").strip()
            
            if choice == "1":
                # Fight
                self.battle_fight(battle)
            elif choice == "2":
                # Try to catch
                self.battle_catch(battle)
                if not opponent.is_alive():
                    break
            elif choice == "3":
                # Use item
                self.battle_item(battle)
            elif choice == "4":
                # Run
                success, message = battle.run_away()
                print(f"\n{message}")
                if success:
                    break
            else:
                print("Invalid choice.")
                continue
            
            # Opponent's turn if still alive
            if opponent.is_alive() and active.is_alive():
                _, message = battle.opponent_attack()
                print(f"\n{message}")
        
        # Battle end
        if not active.is_alive():
            print(f"\n{active.name} fainted! You need to heal your party!")
            if not self.player.has_alive_creatures():
                print("All your creatures have fainted! Returning to Grasslands...")
                self.player.current_area = "grasslands"
                self.player.heal_party()
        elif not opponent.is_alive() and opponent not in [c for c in self.player.party]:
            print(f"\n{opponent.name} fainted!")
    
    def battle_fight(self, battle: Battle):
        """Handle the fight action in battle."""
        active = battle.player_creature
        
        if not active.moves:
            print("Your creature has no moves!")
            return
        
        print("\nChoose a move:")
        for i, move in enumerate(active.moves, 1):
            print(f"{i}. {move}")
        
        choice = input("> ").strip()
        
        try:
            move_index = int(choice) - 1
            if 0 <= move_index < len(active.moves):
                move = active.moves[move_index]
                _, message = battle.player_attack(move)
                print(f"\n{message}")
            else:
                print("Invalid move choice.")
        except ValueError:
            print("Invalid input.")
    
    def battle_catch(self, battle: Battle):
        """Handle the catch action in battle."""
        if not self.player.use_samaball():
            print("\nYou don't have any Samaballs left!")
            return
        
        print(f"\nYou threw a Samaball at {battle.opponent_creature.name}!")
        success, message = battle.attempt_catch()
        print(message)
        
        if success:
            if self.player.add_creature(battle.opponent_creature):
                print(f"{battle.opponent_creature.name} was added to your party!")
            else:
                print(f"{battle.opponent_creature.name} was sent to storage (party full)!")
            # Mark as caught by setting HP to 0 so battle ends
            battle.opponent_creature.hp = 0
    
    def battle_item(self, battle: Battle):
        """Handle the item action in battle."""
        print("\nItems:")
        print(f"1. Potion (x{self.player.potions}) - Restore 20 HP")
        print("2. Cancel")
        
        choice = input("> ").strip()
        
        if choice == "1":
            if self.player.use_potion(battle.player_creature):
                print(f"\nUsed a Potion! {battle.player_creature.name} recovered 20 HP!")
            else:
                print("\nYou don't have any Potions!")
        # No opponent turn for using item
    
    def show_party(self):
        """Display the player's party."""
        print("\n=== YOUR PARTY ===")
        if not self.player.party:
            print("Your party is empty!")
        else:
            for i, creature in enumerate(self.player.party, 1):
                status = "FAINTED" if not creature.is_alive() else "OK"
                print(f"{i}. {creature} [{status}]")
                print(f"   Type: {creature.creature_type} | ATK: {creature.attack} | DEF: {creature.defense} | SPD: {creature.speed}")
                if creature.moves:
                    print(f"   Moves: {', '.join([m.name for m in creature.moves])}")
        print()
    
    def travel(self):
        """Travel to a different area."""
        print("\n=== AVAILABLE AREAS ===")
        areas = list_all_areas()
        
        for i, area_name in enumerate(areas, 1):
            area = AREAS[area_name]
            current = " (Current)" if area_name == self.player.current_area else ""
            print(f"{i}. {area['name']}{current}")
            print(f"   {area['description']}")
            print(f"   Creatures: {', '.join(area['creatures'])} (Lv.{area['min_level']}-{area['max_level']})")
        
        choice = input("\nEnter area number (or 0 to cancel): ").strip()
        
        try:
            area_index = int(choice) - 1
            if 0 <= area_index < len(areas):
                self.player.current_area = areas[area_index]
                area = AREAS[self.player.current_area]
                print(f"\nYou traveled to {area['name']}!")
            elif choice == "0":
                print("Cancelled.")
            else:
                print("Invalid area number.")
        except ValueError:
            print("Invalid input.")
    
    def heal_party(self):
        """Heal the player's party."""
        print("\nYou rest and heal your party...")
        self.player.heal_party()
        print("All your Samamon are now fully healed!")
        
        # Restore some items
        self.player.potions = min(self.player.potions + 2, 5)
        self.player.samaballs = min(self.player.samaballs + 3, 10)
        print("Some items were also restored!")
    
    def show_detailed_status(self):
        """Show detailed player status."""
        print("\n=== PLAYER STATUS ===")
        print(f"Name: {self.player.name}")
        print(f"Current Area: {AREAS[self.player.current_area]['name']}")
        print(f"Party Size: {len(self.player.party)}/6")
        print(f"Storage: {len(self.player.storage)} creatures")
        print(f"Potions: {self.player.potions}")
        print(f"Samaballs: {self.player.samaballs}")
        print()
    
    def show_areas(self):
        """Show all available areas."""
        print("\n=== ALL AREAS ===")
        for area_name, area in AREAS.items():
            current = " (Current)" if area_name == self.player.current_area else ""
            print(f"\n{area['name']}{current}")
            print(f"  {area['description']}")
            print(f"  Creatures: {', '.join(area['creatures'])}")
            print(f"  Level Range: {area['min_level']}-{area['max_level']}")


def main():
    """Main entry point for the game."""
    game = Game()
    game.start()


if __name__ == "__main__":
    main()
