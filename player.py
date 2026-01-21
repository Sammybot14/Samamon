"""
Player module for Samamon game.
Manages player state, inventory, and creature party.
"""

from typing import List, Optional
from creature import Creature


class Player:
    """Represents the player in the game."""
    
    def __init__(self, name: str):
        self.name = name
        self.party: List[Creature] = []
        self.storage: List[Creature] = []
        self.potions = 3
        self.samaballs = 5  # Items used to catch creatures
        self.current_area = "grasslands"
        
    def add_creature(self, creature: Creature) -> bool:
        """Add a creature to the player's party or storage."""
        if len(self.party) < 6:
            self.party.append(creature)
            return True
        else:
            self.storage.append(creature)
            return False
    
    def get_active_creature(self) -> Optional[Creature]:
        """Get the first alive creature in the party."""
        for creature in self.party:
            if creature.is_alive():
                return creature
        return None
    
    def has_alive_creatures(self) -> bool:
        """Check if player has any creatures that can battle."""
        return any(c.is_alive() for c in self.party)
    
    def heal_party(self):
        """Heal all creatures in the party."""
        for creature in self.party:
            creature.full_heal()
    
    def use_potion(self, creature: Creature) -> bool:
        """Use a potion to heal a creature."""
        if self.potions <= 0:
            return False
        
        self.potions -= 1
        creature.heal(20)
        return True
    
    def use_samaball(self) -> bool:
        """Use a Samaball (decrements count)."""
        if self.samaballs <= 0:
            return False
        
        self.samaballs -= 1
        return True
    
    def switch_creature(self, index: int) -> Optional[Creature]:
        """Switch to a different creature in the party."""
        if 0 <= index < len(self.party) and self.party[index].is_alive():
            # Move creature to front of party
            creature = self.party.pop(index)
            self.party.insert(0, creature)
            return creature
        return None
    
    def __repr__(self):
        return f"Player: {self.name} | Party: {len(self.party)}/6 | Potions: {self.potions} | Samaballs: {self.samaballs}"
