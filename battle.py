"""
Battle module for Samamon game.
Handles battle mechanics between creatures.
"""

import random
from typing import Tuple, Optional
from creature import Creature, Move


class Battle:
    """Represents a battle between two creatures."""
    
    def __init__(self, player_creature: Creature, opponent_creature: Creature, is_wild: bool = True):
        self.player_creature = player_creature
        self.opponent_creature = opponent_creature
        self.is_wild = is_wild
        self.turn = 0
        
    def calculate_damage(self, attacker: Creature, defender: Creature, move: Move) -> int:
        """Calculate damage dealt by a move."""
        # Check if move hits
        if random.randint(1, 100) > move.accuracy:
            return 0
        
        # Basic damage formula
        base_damage = move.power
        attack_ratio = attacker.attack / max(1, defender.defense)
        damage = int(base_damage * attack_ratio * random.uniform(0.85, 1.0))
        
        # Ensure at least 1 damage if hit
        return max(1, damage)
    
    def player_attack(self, move: Move) -> Tuple[bool, str]:
        """Player creature attacks opponent."""
        damage = self.calculate_damage(self.player_creature, self.opponent_creature, move)
        
        if damage == 0:
            message = f"{self.player_creature.name} used {move.name} but it missed!"
        else:
            self.opponent_creature.take_damage(damage)
            message = f"{self.player_creature.name} used {move.name}! Dealt {damage} damage!"
            
            if not self.opponent_creature.is_alive():
                message += f"\n{self.opponent_creature.name} fainted!"
                return True, message
        
        return False, message
    
    def opponent_attack(self) -> Tuple[bool, str]:
        """Opponent creature attacks player."""
        if not self.opponent_creature.moves:
            # If no moves, use a basic tackle
            from creature import MOVES
            move = MOVES["tackle"]
        else:
            move = random.choice(self.opponent_creature.moves)
        
        damage = self.calculate_damage(self.opponent_creature, self.player_creature, move)
        
        if damage == 0:
            message = f"{self.opponent_creature.name} used {move.name} but it missed!"
        else:
            self.player_creature.take_damage(damage)
            message = f"{self.opponent_creature.name} used {move.name}! Dealt {damage} damage!"
            
            if not self.player_creature.is_alive():
                message += f"\n{self.player_creature.name} fainted!"
                return True, message
        
        return False, message
    
    def attempt_catch(self, catch_rate: float = 0.3) -> Tuple[bool, str]:
        """Attempt to catch the wild creature."""
        if not self.is_wild:
            return False, "You can't catch a trainer's creature!"
        
        # Calculate catch chance based on HP
        hp_factor = 1 - (self.opponent_creature.hp / self.opponent_creature.max_hp)
        catch_chance = catch_rate + (hp_factor * 0.4)
        
        # Add some randomness
        shake_count = 0
        for _ in range(3):
            if random.random() < catch_chance:
                shake_count += 1
            else:
                break
        
        if shake_count == 3:
            return True, f"Gotcha! {self.opponent_creature.name} was caught!"
        else:
            messages = [
                f"Oh no! {self.opponent_creature.name} broke free!",
                f"Almost had it! {self.opponent_creature.name} escaped!",
                f"So close! {self.opponent_creature.name} got away!"
            ]
            return False, random.choice(messages)
    
    def run_away(self) -> Tuple[bool, str]:
        """Attempt to run from battle."""
        if not self.is_wild:
            return False, "You can't run from a trainer battle!"
        
        # Speed-based escape chance
        speed_factor = self.player_creature.speed / max(1, self.opponent_creature.speed)
        escape_chance = 0.5 * speed_factor
        
        if random.random() < min(escape_chance, 0.95):
            return True, "You successfully ran away!"
        else:
            return False, "Couldn't get away!"
