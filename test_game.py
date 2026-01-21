"""
Unit tests for Samamon game components.
"""

import unittest
from creature import Creature, Move, create_creature, CREATURE_SPECIES
from battle import Battle
from player import Player
from area import AREAS, get_area_info


class TestCreature(unittest.TestCase):
    """Test creature functionality."""
    
    def test_creature_creation(self):
        """Test creating a creature."""
        creature = Creature("TestMon", "Fire", level=5)
        self.assertEqual(creature.name, "TestMon")
        self.assertEqual(creature.creature_type, "Fire")
        self.assertEqual(creature.level, 5)
        self.assertTrue(creature.is_alive())
    
    def test_creature_damage(self):
        """Test creature taking damage."""
        creature = Creature("TestMon", "Fire", level=5, max_hp=50)
        creature.take_damage(20)
        self.assertEqual(creature.hp, 30)
        self.assertTrue(creature.is_alive())
        
        creature.take_damage(35)
        self.assertEqual(creature.hp, 0)
        self.assertFalse(creature.is_alive())
    
    def test_creature_heal(self):
        """Test creature healing."""
        creature = Creature("TestMon", "Fire", level=5, max_hp=50)
        creature.take_damage(30)
        creature.heal(15)
        self.assertEqual(creature.hp, 35)
        
        creature.full_heal()
        self.assertEqual(creature.hp, 50)
    
    def test_create_creature_from_species(self):
        """Test creating creature from species template."""
        creature = create_creature("Flamby", level=5)
        self.assertIsNotNone(creature)
        self.assertEqual(creature.creature_type, "Fire")
        self.assertTrue(len(creature.moves) > 0)


class TestMove(unittest.TestCase):
    """Test move functionality."""
    
    def test_move_creation(self):
        """Test creating a move."""
        move = Move("Test Attack", "Normal", 40, 100)
        self.assertEqual(move.name, "Test Attack")
        self.assertEqual(move.type, "Normal")
        self.assertEqual(move.power, 40)
        self.assertEqual(move.accuracy, 100)


class TestBattle(unittest.TestCase):
    """Test battle mechanics."""
    
    def test_battle_creation(self):
        """Test creating a battle."""
        creature1 = create_creature("Flamby", level=5)
        creature2 = create_creature("Aquillo", level=5)
        battle = Battle(creature1, creature2)
        
        self.assertIsNotNone(battle)
        self.assertTrue(battle.is_wild)
    
    def test_damage_calculation(self):
        """Test damage calculation."""
        creature1 = create_creature("Flamby", level=10)
        creature2 = create_creature("Aquillo", level=5)
        battle = Battle(creature1, creature2)
        
        if creature1.moves:
            damage = battle.calculate_damage(creature1, creature2, creature1.moves[0])
            self.assertGreaterEqual(damage, 0)
    
    def test_catch_attempt(self):
        """Test catching mechanism."""
        creature1 = create_creature("Flamby", level=5)
        creature2 = create_creature("Aquillo", level=5)
        battle = Battle(creature1, creature2, is_wild=True)
        
        # Reduce opponent HP for better catch chance
        creature2.take_damage(creature2.max_hp - 5)
        
        success, message = battle.attempt_catch(catch_rate=1.0)  # 100% catch rate for test
        self.assertIsInstance(success, bool)
        self.assertIsInstance(message, str)


class TestPlayer(unittest.TestCase):
    """Test player functionality."""
    
    def test_player_creation(self):
        """Test creating a player."""
        player = Player("Ash")
        self.assertEqual(player.name, "Ash")
        self.assertEqual(len(player.party), 0)
        self.assertGreater(player.potions, 0)
        self.assertGreater(player.samaballs, 0)
    
    def test_add_creature_to_party(self):
        """Test adding creatures to party."""
        player = Player("Ash")
        creature = create_creature("Flamby", level=5)
        
        result = player.add_creature(creature)
        self.assertTrue(result)
        self.assertEqual(len(player.party), 1)
    
    def test_party_limit(self):
        """Test party size limit."""
        player = Player("Ash")
        
        # Add 6 creatures
        for i in range(6):
            creature = create_creature("Flamby", level=5)
            player.add_creature(creature)
        
        self.assertEqual(len(player.party), 6)
        
        # 7th creature should go to storage
        creature = create_creature("Flamby", level=5)
        result = player.add_creature(creature)
        self.assertFalse(result)
        self.assertEqual(len(player.storage), 1)
    
    def test_use_potion(self):
        """Test using a potion."""
        player = Player("Ash")
        creature = create_creature("Flamby", level=5)
        creature.take_damage(20)
        
        initial_potions = player.potions
        result = player.use_potion(creature)
        
        self.assertTrue(result)
        self.assertEqual(player.potions, initial_potions - 1)
    
    def test_use_samaball(self):
        """Test using a Samaball."""
        player = Player("Ash")
        initial_balls = player.samaballs
        
        result = player.use_samaball()
        self.assertTrue(result)
        self.assertEqual(player.samaballs, initial_balls - 1)


class TestArea(unittest.TestCase):
    """Test area functionality."""
    
    def test_get_area_info(self):
        """Test getting area information."""
        area = get_area_info("grasslands")
        self.assertIsNotNone(area)
        self.assertIn("name", area)
        self.assertIn("creatures", area)
    
    def test_all_areas_have_creatures(self):
        """Test that all areas have creatures defined."""
        for area_name, area in AREAS.items():
            self.assertGreater(len(area["creatures"]), 0)
            self.assertIn("min_level", area)
            self.assertIn("max_level", area)


if __name__ == "__main__":
    unittest.main()
