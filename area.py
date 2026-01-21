"""
Area module for Samamon game.
Defines different locations where players can explore and find creatures.
"""

AREAS = {
    "grasslands": {
        "name": "Verdant Grasslands",
        "description": "Rolling green hills filled with wild creatures. A peaceful place perfect for beginning trainers.",
        "creatures": ["Flamby", "Aquillo", "Verdant"],
        "min_level": 3,
        "max_level": 7,
    },
    "mountain": {
        "name": "Rocky Mountains",
        "description": "Towering peaks where rock and flying creatures make their home. The air is thin here.",
        "creatures": ["Rockster", "Zephyros", "Frostbite"],
        "min_level": 8,
        "max_level": 15,
    },
    "volcano": {
        "name": "Burning Volcano",
        "description": "A blazing hot volcano where fire creatures thrive. Only experienced trainers dare enter.",
        "creatures": ["Flamby", "Rockster"],
        "min_level": 15,
        "max_level": 25,
    },
    "lake": {
        "name": "Crystal Lake",
        "description": "A serene lake with crystal clear waters. Water and ice creatures inhabit these depths.",
        "creatures": ["Aquillo", "Frostbite"],
        "min_level": 5,
        "max_level": 12,
    },
    "forest": {
        "name": "Whispering Forest",
        "description": "A dense forest filled with ancient trees. Grass and ghost creatures lurk in the shadows.",
        "creatures": ["Verdant", "Spectra", "Shadowfang"],
        "min_level": 6,
        "max_level": 14,
    },
    "thunderplains": {
        "name": "Thunder Plains",
        "description": "Open plains constantly struck by lightning. Electric creatures gather here to absorb power.",
        "creatures": ["Voltix", "Zephyros"],
        "min_level": 10,
        "max_level": 18,
    },
    "ruins": {
        "name": "Ancient Ruins",
        "description": "Mysterious ruins from a forgotten civilization. Psychic and ghost creatures are drawn to this place.",
        "creatures": ["Mindus", "Spectra"],
        "min_level": 12,
        "max_level": 20,
    },
    "darkwoods": {
        "name": "Dark Woods",
        "description": "A foreboding forest where sunlight barely penetrates. Dark and ghost creatures rule here.",
        "creatures": ["Shadowfang", "Spectra"],
        "min_level": 13,
        "max_level": 22,
    },
}


def get_area_info(area_name: str) -> dict:
    """Get information about a specific area."""
    return AREAS.get(area_name, None)


def list_all_areas() -> list:
    """Get a list of all available areas."""
    return list(AREAS.keys())
