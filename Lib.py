loot_tiers = {
    "junk": {
        "Tree Branch": {"points": 0},
        "Seaweed": {"points": 1},
        "Rusty Can": {"points": 1},
    },
    "common": {
        "Crucian Carp": {"points": 5},
        "Roach": {"points": 6},
        "Common Carp": {"points": 10}
    },
    "uncommon": {
        "Perch": {"points": 18},
        "Bream": {"points": 22},
        "Rainbow Trout": {"points": 28}
    },
    "rare": {
        "European Eel": {"points": 55},
        "Northern Pike": {"points": 65},
        "Atlantic Salmon": {"points": 80}
    },
    "epic": {
        "Beluga Sturgeon": {"points": 160},
        "Giant Wels Catfish": {"points": 220},
        "Blue Shark": {"points": 300}
    },
    "legendary": {
        "Golden Koi": {"points": 600},
        "Great White Shark": {"points": 900},
        "Giant Manta Ray": {"points": 1200}
    },
    "mythic": {
        "Ancient Leviathan": {"points": 3000},
        "Abyssal Kraken": {"points": 5000}
    }
}

tier_labels = {
    "junk": "[JUNK]",
    "common": "[COMMON]",
    "uncommon": "[UNCOMMON]",
    "rare": "[RARE]",
    "epic": "[EPIC]",
    "legendary": "[LEGENDARY]",
    "mythic": "[MYTHIC]"
}

rods = {
    "stick": {
        "name": "Old Wooden Stick",
        "price": 0,
        "tier_weights": {
            "junk": 35, "common": 48, "uncommon": 15, "rare": 2, "epic": 0, "legendary": 0, "mythic": 0
        }
    },
    "bamboo": {
        "name": "Bamboo Rod",
        "price": 50,
        "tier_weights": {
            "junk": 20, "common": 45, "uncommon": 25, "rare": 8, "epic": 2, "legendary": 0, "mythic": 0
        }
    },
    "fiberglass": {
        "name": "Fiberglass Rod",
        "price": 140,
        "tier_weights": {
            "junk": 10, "common": 35, "uncommon": 35, "rare": 15, "epic": 5, "legendary": 0, "mythic": 0
        }
    },
    "iron": {
        "name": "Reinforced Iron Rod",
        "price": 350,
        "tier_weights": {
            "junk": 5, "common": 25, "uncommon": 35, "rare": 25, "epic": 9, "legendary": 1, "mythic": 0
        }
    },
    "carbon": {
        "name": "Carbon Fiber Rod",
        "price": 800,
        "tier_weights": {
            "junk": 2, "common": 18, "uncommon": 30, "rare": 32, "epic": 15, "legendary": 3, "mythic": 0
        }
    },
    "golden": {
        "name": "Gilded Gold Rod",
        "price": 1800,
        "tier_weights": {
            "junk": 1, "common": 10, "uncommon": 22, "rare": 35, "epic": 24, "legendary": 7, "mythic": 1
        }
    },
    "diamond": {
        "name": "Diamond Encrusted Rod",
        "price": 4000,
        "tier_weights": {
            "junk": 0, "common": 5, "uncommon": 15, "rare": 30, "epic": 32, "legendary": 15, "mythic": 3
        }
    },
    "abyssal": {
        "name": "Abyssal Void Rod",
        "price": 10000,
        "tier_weights": {
            "junk": 0, "common": 0, "uncommon": 5, "rare": 20, "epic": 38, "legendary": 28, "mythic": 9
        }
    }
}