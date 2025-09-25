
class ScoreHand:
    def __init__(self, played_cards, held_cards, jokers, blind, ante, base_hands):
        self.played_cards = played_cards
        self.held_cards = held_cards
        self.jokers = jokers
        self.blind = blind
        self.ante = ante
        self.base_hands = base_hands
        self.base_hand_type = self.classify_hand()
        self.base_chips, self.base_mult = self.base_hands.base_score(self.base_hand_type)
        self.final_chips = self.base_chips
        self.final_mult = self.base_mult
        self.score_played_cards()

    def final_score(self):
        return self.final_chips * self.final_mult

    def classify_hand(self):
        cards = self.played_cards
        num = len(cards)
        if num == 1:
            return "High Card"
        ranks = [card.rank for card in cards]
        suits = [card.suit for card in cards]
        rc = Counter(ranks)
        sc = Counter(suits)
        val_map = {'2':2,'3':3,'4':4,'5':5,'6':6,'7':7,'8':8,'9':9,'10':10,
                   'J':11,'Q':12,'K':13,'A':14}
        nums = sorted(val_map[r] for r in ranks)
        is_flush = len(sc) == 1
        is_straight = (num == len(set(nums)) and(max(nums) - min(nums) == num - 1))
        if set(nums) == {14,2,3,4,5}:
            is_straight = True
        counts = sorted(rc.values())
        if num == 5:
            if is_flush and counts[-1] == 5:
                return "Flush Five"
            if is_flush and counts == [2,3]:
                return "Flush House"
            if is_flush and is_straight:
                return "Straight Flush"
            if counts[-1] == 4:
                return "Four of a Kind"
            if counts == [2,3]:
                return "Full House"
            if is_flush:
                return "Flush"
            if is_straight:
                return "Straight"
        if counts and counts[-1] == 5:
            return "Five of a Kind"
        if counts and counts[-1] == 4:
            return "Four of a Kind"
        if counts.count(2) >= 2:
            return "Two Pair"
        if counts[-1] == 3:
            return "Three of a Kind"
        if counts[-1] == 2:
            return "Pair"
        return "High Card"

    def score_played_cards(self):
        self.final_chips = self.base_chips
        self.final_mult = self.base_mult
        scoring_cards = self.get_scoring_cards()
        for card in scoring_cards:
            self.score_card_with_retriggers(card)

    

    def score_card_with_retriggers(self, card):
        retrigger_limit = self.get_retrigger_count_on_play(card)
        for _ in range(retrigger_limit + 1):
            self.score_single_card(card)

    def score_single_card(self, card):
        self.final_chips += card.chips
        if card.enhancement == "Chips":
            self.final_chips += 30
        elif card.enhancement == "Mult":
            self.final_mult += 4
        elif card.enhancement == "Glass":
            self.final_mult *= 2
        if card.edition == "Foil":
            self.final_chips += 50
        elif card.edition == "Holographic":
            self.final_mult += 10
        elif card.edition == "Polychrome":
            self.final_mult *= 1.5
        for joker in self.jokers:
            if joker.effect_timing == "on_play":
                joker.played_affect(card, self)
        if self.blind:
            pass

    def get_retrigger_count_on_play(self, card):
        retriggers = 0
        if card.seal == "Red":
            retriggers += 1
        for joker in self.jokers:
            if joker.effect_timing == "on_play":
                retriggers += joker.retrigger_count(card, self)
        return retriggers

    def get_retrigger_count_on_held(self, card):
        retriggers = 0
        if card.seal == "Red":
            retriggers += 1
        for joker in self.jokers:
            if joker.effect_timing == "on_held":
                retriggers += joker.retrigger_count(card, self)
        return retriggers
