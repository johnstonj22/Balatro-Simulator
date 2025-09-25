import itertools
import score_hand
import base_hands

class PlayBlind:
    def __init__(self, deck, blind, hand_size, jokers, base_hands):
        self.deck = deck
        self.blind = blind
        self.jokers = jokers
        self.hand_size = hand_size
        self.base_hands = base_hands
        self.hand = self.deck.draw(self.hand_size)
        print(self.hand)

    def __repr__(self):
        return f"PlayBlind({len(self.hand)} cards: {', '.join(str(c) for c in self.hand)})"


    def remove_cards(self, old_cards):
        for card in old_cards:
            self.hand.remove(card)

    def draw(self, n):
        if len(self.hand) + n > self.hand_size:
            raise ValueError(f"Drawing would exceed {self.hand_size}-card limit.")
        drawn = self.deck.draw(n)
        self.hand.extend(drawn)

    def hand_reset(self):
        self.hand.clear()

    def get_all_play_and_hold_combinations(self):
        max_playable = min(5, len(self.hand))
        results = []
        for play_size in range(1, max_playable + 1):
            for play_combo in itertools.combinations(self.hand, play_size):
                play_list = list(play_combo)
                held_cards = [card for card in self.hand if card not in play_list]
                results.append((play_list, held_cards))
        return results

    def copy_play_blind(self):
        return PlayBlind(self.deck, self.blind, hand_size=self.hand_size, jokers=self.jokers, base_hands=self.base_hands)

    def best_hands(self):
        best_by_type = {}
        for played, held in self.get_all_play_and_hold_combinations():
            hand_score = score_hand.ScoreHand(
                played_cards=played,
                held_cards=held,
                jokers=self.jokers,
                blind=self.blind,
                base_hands=self.base_hands
            )
            score, hand_type = hand_score.final_score(), hand_score.base_hand_type
            if hand_type not in best_by_type or score > best_by_type[hand_type][0]:
                best_by_type[hand_type] = (score, played, held)

        return best_by_type