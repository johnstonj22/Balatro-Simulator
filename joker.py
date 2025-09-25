class Joker:
    def __init__(self, name, edition=None, effect_timing=None, effect_target=None, effect_type=None):
        self.name = name
        self.edition = edition
        self.effect_timing = effect_timing
        self.effect_target = effect_target
        self.effect_type = effect_type

        # Optional passive bonuses or internal state
        self.chips = 0
        self.mult = 0
        self.hand_counter = 0  # e.g., for jokers like “Misprint” or “Observer”
        self.discount_counter = 0
        self.money_counter = 0

    def copy(self):
        j = Joker(
            name=self.name,
            edition=self.edition,
            effect_timing=self.effect_timing,
            effect_target=self.effect_target,
            effect_type=self.effect_type
        )
        j.chips = self.chips
        j.mult = self.mult
        return j

    def played_affect(self, card, scorehand):
        # Default: no change to individual card
        return 

    def retrigger_count(self, card, scorehand):
        # Default: no retrigger
        return 0

    def apply_pre_scoring(self, played_cards, hand_type, scorehand):
        # Optional override for "pre" scoring effects
        pass

    def apply_held_card(self, held_card, scorehand):
        # Optional override for held-card scoring
        pass

    def apply(self, scorehand):
        # Optional override for post-scoring
        pass
