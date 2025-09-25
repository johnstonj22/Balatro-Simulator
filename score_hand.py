
import base_hands
from collections import Counter
from typing import List
from card import Card


class ScoreHand:
    def __init__(self, played_cards: List[Card], held_cards: List[Card], jokers, blind, base_hands):
        self.played_cards = played_cards
        self.held_cards = held_cards
        self.jokers = jokers
        self.blind = blind
        self.base_hands = base_hands
        self.base_hand_type = self.classify_hand()
        self.base_chips, self.base_mult = self.base_hands.base_score(self.base_hand_type)
        self.final_chips = self.base_chips
        self.final_mult = self.base_mult
 # Phase 1: Jokers or effects that modify the entire hand before scoring
        #self.pre_scoring()

        # Phase 2: Score played cards left-to-right (including retriggers per card)
        self.score_played_cards()

        # Phase 3: Score held cards (can include retriggers, jokers, and enhancements)
        #self.score_held_cards()

        # Phase 4: Final multipliers, joker effects, deck/consumable effects
        #self.resolve_jokers()


    
    def final_score(self):
        return self.final_chips * self.final_mult

    def classify_hand(self):
        """
        Classify played_cards following Balatro wiki rules:
        prioritizing higher-value hands first.
        """
        cards = self.played_cards
        num = len(cards)
        if num == 1:
            return "High Card"
        ranks = [card.rank for card in cards]
        suits = [card.suit for card in cards]
        rc = Counter(ranks)
        sc = Counter(suits)

        # Numeric mapping with Ace high and low
        val_map = {'2':2,'3':3,'4':4,'5':5,'6':6,'7':7,'8':8,'9':9,'10':10,
                'J':11,'Q':12,'K':13,'A':14}
        nums = sorted(val_map[r] for r in ranks)

        is_flush = len(sc) == 1
        is_straight = (num == len(set(nums)) and(max(nums) - min(nums) == num - 1))
        # Ace-low straight (A-2-3-4-5)
        if set(nums) == {14,2,3,4,5}:
            is_straight = True

        counts = sorted(rc.values())
        # Now check in order of hierarchy:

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

        # For smaller or other match types:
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

    def get_scoring_cards(self):
        val_map = {'2':2,'3':3,'4':4,'5':5,'6':6,'7':7,'8':8,'9':9,'10':10,
                   'J':11,'Q':12,'K':13,'A':14}
        if self.base_hand_type == "High Card":
            return [max(self.played_cards, key=lambda c: val_map[c.rank])]

        rank_counts = Counter(card.rank for card in self.played_cards)
        if self.base_hand_type == "Pair":
            pair_rank = next(rank for rank, count in rank_counts.items() if count == 2)
            return [card for card in self.played_cards if card.rank == pair_rank]

        if self.base_hand_type == "Two Pair":
            pair_ranks = [rank for rank, count in rank_counts.items() if count == 2]
            return [card for card in self.played_cards if card.rank in pair_ranks]

        if self.base_hand_type == "Three of a Kind":
            trip_rank = next(rank for rank, count in rank_counts.items() if count == 3)
            return [card for card in self.played_cards if card.rank == trip_rank]

        if self.base_hand_type == "Four of a Kind":
            quad_rank = next(rank for rank, count in rank_counts.items() if count == 4)
            return [card for card in self.played_cards if card.rank == quad_rank]

        return self.played_cards

    def score_card_with_retriggers(self, card):
        retrigger_limit = self.get_retrigger_count_on_play(card)
        for _ in range(retrigger_limit + 1):  # original + retriggers
            self.score_single_card(card)

    def score_single_card(self, card):
        self.final_chips += card.chips
        # Enhancements
        if card.enhancement == "Chips":
            self.final_chips += 30
        elif card.enhancement == "Mult":
            self.final_mult += 4
        elif card.enhancement == "Glass":
            self.final_mult *= 2
        # Seals
        # Editions
        if card.edition == "Foil":
            self.final_chips += 50
        elif card.edition == "Holographic":
            self.final_mult += 10
        elif card.edition == "Polychrome":
            self.final_mult *= 1.5

        # Apply jokers in order
        for joker in self.jokers:
            if joker.effect_timing == "on_play":
                joker.played_affect(card, self)
        # Apply blind effects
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
    '''
    def score_held(self):
        for joker in self.jokers:
            if joker.effect_timing == "on_hand":
                self.apply_joker(joker)

    def score_posts(self):
        for joker in self.jokers:
            if joker.effect_timing == "post_score":
                self.apply_joker(joker)

        if self.blind:
            self.blind.modify_final_score(self)
    '''