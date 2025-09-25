class BaseHands:
    def __init__(self):
        self.hands = {
    "High Card": {
        "level": 1, "base_chips": 5, "base_mult": 1,
        "chips_per_level": 10, "mult_per_level": 1
    },
    "Pair": {
        "level": 1, "base_chips": 10, "base_mult": 2,
        "chips_per_level": 15, "mult_per_level": 1
    },
    "Two Pair": {
        "level": 1, "base_chips": 20, "base_mult": 2,
        "chips_per_level": 20, "mult_per_level": 1
    },
    "Three of a Kind": {
        "level": 1, "base_chips": 30, "base_mult": 3,
        "chips_per_level": 20, "mult_per_level": 2
    },
    "Straight": {
        "level": 1, "base_chips": 30, "base_mult": 4,
        "chips_per_level": 30, "mult_per_level": 3
    },
    "Flush": {
        "level": 1, "base_chips": 35, "base_mult": 4,
        "chips_per_level": 15, "mult_per_level": 2
    },
    "Full House": {
        "level": 1, "base_chips": 40, "base_mult": 4,
        "chips_per_level": 25, "mult_per_level": 2
    },
    "Four of a Kind": {
        "level": 1, "base_chips": 60, "base_mult": 7,
        "chips_per_level": 30, "mult_per_level": 3
    },
    "Straight Flush": {
        "level": 1, "base_chips": 100, "base_mult": 8,
        "chips_per_level": 40, "mult_per_level": 4
    },
    "Five of a Kind": {
        "level": 1, "base_chips": 120, "base_mult": 12,
        "chips_per_level": 35, "mult_per_level": 3
    },
    "Flush House": {
        "level": 1, "base_chips": 140, "base_mult": 14,
        "chips_per_level": 40, "mult_per_level": 4
    },
    "Flush Five": {
        "level": 1, "base_chips": 160, "base_mult": 16,
        "chips_per_level": 50, "mult_per_level": 3
    }
}


    def level_up(self, hand_type):
        """
        Increases the level of the hand and recalculates its effective values.
        """
        if hand_type in self.hands:
            self.hands[hand_type]["level"] += 1

    def copy(self):
        new_copy = BaseHands()
        new_copy.hands = {k: v.copy() for k, v in self.hands.items()}
        return new_copy


    def base_score(self, hand_type):
        """
        Returns (chips, mult) for the given hand type.
        At level 1, no bonuses are applied.
        At level ≥ 2, bonuses are applied as (level - 1) × per-level values.
        """
        data = self.hands[hand_type]
        level = data["level"]
        chips = data["base_chips"]
        mult = data["base_mult"]
        if level > 1:
            chips += (level - 1) * data["chips_per_level"]
            mult += (level - 1) * data["mult_per_level"]
        return chips, mult