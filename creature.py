"""
Creature module for Samamon game.
Defines the Creature class and available creature types.
"""

import random
from typing import List, Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from area import AREAS


class Move:
    """Represents a move that a creature can use in battle."""
    
    def __init__(self, name: str, move_type: str, power: int, accuracy: int = 100):
        self.name = name
        self.type = move_type
        self.power = power
        self.accuracy = accuracy
    
    def __repr__(self):
        return f"{self.name} ({self.type}, Power: {self.power})"


class Creature:
    """Represents a Samamon creature."""
    
    def __init__(self, name: str, creature_type: str, level: int = 5, 
                 max_hp: int = None, attack: int = None, defense: int = None, 
                 speed: int = None, moves: List[Move] = None):
        self.name = name
        self.creature_type = creature_type
        self.level = level
        
        # Base stats (can be customized or use defaults)
        self.max_hp = max_hp or (20 + level * 5)
        self.hp = self.max_hp
        self.attack = attack or (5 + level * 2)
        self.defense = defense or (5 + level * 2)
        self.speed = speed or (5 + level)
        
        # Moves
        self.moves = moves or []
        
    def is_alive(self) -> bool:
        """Check if creature is still able to battle."""
        return self.hp > 0
    
    def take_damage(self, damage: int):
        """Apply damage to the creature."""
        self.hp = max(0, self.hp - damage)
    
    def heal(self, amount: int):
        """Heal the creature."""
        self.hp = min(self.max_hp, self.hp + amount)
    
    def full_heal(self):
        """Fully restore HP."""
        self.hp = self.max_hp
    
    def add_move(self, move: Move):
        """Add a move to the creature's moveset."""
        if len(self.moves) < 4:
            self.moves.append(move)
    
    def __repr__(self):
        return f"{self.name} (Lv.{self.level}) - {self.creature_type} - HP: {self.hp}/{self.max_hp}"


# Available moves in the game
MOVES = {
    "tackle": Move("Tackle", "Normal", 40),
    "ember": Move("Ember", "Fire", 40),
    "splash": Move("Splash", "Water", 40),
    "vine_whip": Move("Vine Whip", "Grass", 45),
    "gust": Move("Gust", "Flying", 40),
    "rock_throw": Move("Rock Throw", "Rock", 50, 90),
    "thunder_shock": Move("Thunder Shock", "Electric", 40),
    "ice_shard": Move("Ice Shard", "Ice", 40),
    "shadow_ball": Move("Shadow Ball", "Ghost", 50),
    "psychic": Move("Psychic", "Psychic", 50),
    "bite": Move("Bite", "Dark", 45),
    "quick_attack": Move("Quick Attack", "Normal", 35),
    "flame_burst": Move("Flame Burst", "Fire", 55, 90),
    "water_pulse": Move("Water Pulse", "Water", 50),
}


# Creature species templates
CREATURE_SPECIES = {
    "Flamby": {
        "type": "Fire",
        "base_moves": ["tackle", "ember"],
        "description": "A small flame creature with a fiery tail"
    },
    "Aquillo": {
        "type": "Water",
        "base_moves": ["tackle", "splash"],
        "description": "A water-dwelling creature with flowing fins"
    },
    "Verdant": {
        "type": "Grass",
        "base_moves": ["tackle", "vine_whip"],
        "description": "A plant-like creature covered in leaves"
    },
    "Zephyros": {
        "type": "Flying",
        "base_moves": ["quick_attack", "gust"],
        "description": "A swift bird-like creature that soars through the sky"
    },
    "Rockster": {
        "type": "Rock",
        "base_moves": ["tackle", "rock_throw"],
        "description": "A sturdy stone creature with incredible defense"
    },
    "Voltix": {
        "type": "Electric",
        "base_moves": ["quick_attack", "thunder_shock"],
        "description": "An electric creature that crackles with energy"
    },
    "Frostbite": {
        "type": "Ice",
        "base_moves": ["tackle", "ice_shard"],
        "description": "A cold creature covered in frost and ice"
    },
    "Spectra": {
        "type": "Ghost",
        "base_moves": ["shadow_ball"],
        "description": "A mysterious ghostly creature from another realm"
    },
    "Mindus": {
        "type": "Psychic",
        "base_moves": ["psychic"],
        "description": "A psychic creature with powerful mental abilities"
    },
    "Shadowfang": {
        "type": "Dark",
        "base_moves": ["bite", "quick_attack"],
        "description": "A dark creature that lurks in shadows"
    },
}


def create_creature(species: str, level: int = 5, nickname: str = None) -> Optional[Creature]:
    """Create a new creature based on species template."""
    if species not in CREATURE_SPECIES:
        return None
    
    template = CREATURE_SPECIES[species]
    creature_name = nickname or species
    
    # Get base moves
    moves = [MOVES[move_name] for move_name in template["base_moves"] if move_name in MOVES]
    
    # Create creature with type-specific stats
    creature_type = template["type"]
    
    # Type-specific stat modifiers
    stat_modifiers = {
        "Fire": {"attack": 1.2, "defense": 0.9},
        "Water": {"defense": 1.1, "hp": 1.1},
        "Grass": {"defense": 1.2, "hp": 0.9},
        "Flying": {"speed": 1.3, "defense": 0.8},
        "Rock": {"defense": 1.4, "speed": 0.7},
        "Electric": {"speed": 1.2, "attack": 1.1},
        "Ice": {"defense": 1.1, "attack": 1.0},
        "Ghost": {"speed": 1.1, "defense": 0.9},
        "Psychic": {"attack": 1.2, "speed": 1.1},
        "Dark": {"attack": 1.3, "defense": 0.8},
    }
    
    modifiers = stat_modifiers.get(creature_type, {})
    
    base_hp = 20 + level * 5
    base_attack = 5 + level * 2
    base_defense = 5 + level * 2
    base_speed = 5 + level
    
    hp = int(base_hp * modifiers.get("hp", 1.0))
    attack = int(base_attack * modifiers.get("attack", 1.0))
    defense = int(base_defense * modifiers.get("defense", 1.0))
    speed = int(base_speed * modifiers.get("speed", 1.0))
    
    return Creature(
        name=creature_name,
        creature_type=creature_type,
        level=level,
        max_hp=hp,
        attack=attack,
        defense=defense,
        speed=speed,
        moves=moves
    )


def create_wild_creature(area_name: str = "grasslands") -> Creature:
    """Create a random wild creature appropriate for the area."""
    # Import here to avoid circular dependency at module load time
    import area as area_module
    
    if area_name in area_module.AREAS:
        area_data = area_module.AREAS[area_name]
        species = random.choice(area_data["creatures"])
        level = random.randint(area_data["min_level"], area_data["max_level"])
    else:
        # Default
        species = random.choice(list(CREATURE_SPECIES.keys()))
        level = random.randint(3, 7)
    
    return create_creature(species, level)
