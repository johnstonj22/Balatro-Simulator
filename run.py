import deck
import play_blind
import joker

class Run:
    def __init__(self, ante=1, blind="Small Blind", money=0, max_discards=3, max_hand_size=8, max_jokers=5):
        """
        Initialize a run in Balatro-style tracking.
        """
        self.ante = ante
        self.blind = blind  # "Small Blind", "Big Blind", "Boss Blind"
        self.money = money
        self.max_discards = max_discards
        self.discards_left = max_discards

        self.max_hand_size = max_hand_size
        self.hands_left = 5  # d efault hands per blind

        self.max_jokers = max_jokers
        self.jokers = []

        self.deck = None  # Deck object
        self.hand = None  # Hand object

        self.consumables = {
            "vouchers": [],
            "tarots": [],
            "planet": [],
            "spectral": [],
        }

    def set_deck(self, deck):
        self.deck = deck

    def set_hand(self, hand):
        if len(hand.cards) > self.max_hand_size:
            raise ValueError("Hand exceeds maximum size.")
        self.hand = hand
        self.discards_left = self.max_discards

    def discard_cards(self, indices):
        if not self.hand:
            raise ValueError("No hand has been set.")
        if len(indices) > self.discards_left:
            raise ValueError("Not enough discards remaining.")
        discarded = self.hand.discard(indices)
        self.discards_left -= len(indices)
        return discarded

    def draw_to_full_hand(self):
        if not self.deck or not self.hand:
            raise ValueError("Deck or hand not initialized.")
        while len(self.hand.cards) < self.max_hand_size:
            drawn = self.deck.draw(1)
            self.hand.add_card(drawn[0])

    def play_hand(self):
        if self.hands_left <= 0:
            raise ValueError("No hands left for this blind.")
        self.hands_left -= 1

    def reset_hands_left(self, count=5):
        self.hands_left = count

    def add_money(self, amount):
        self.money += amount

    def spend_money(self, amount):
        if amount > self.money:
            raise ValueError("Not enough money.")
        self.money -= amount

    def advance_blind(self, new_blind):
        self.blind = new_blind

    def advance_ante(self):
        self.ante += 1

    def reset_discards(self):
        self.discards_left = self.max_discards

    def add_consumable(self, category, name):
        if category not in self.consumables:
            raise ValueError(f"Invalid category: {category}")
        self.consumables[category].append(name)

    def add_joker(self, joker):
        if len(self.jokers) >= self.max_jokers:
            raise ValueError("Maximum number of jokers reached.")
        self.jokers.append(joker)

    def remove_joker(self, joker):
        if joker in self.jokers:
            self.jokers.remove(joker)

    def __repr__(self):
        return (f"Run(Ante={self.ante}, Blind={self.blind}, Money={self.money}, "
                f"Discards Left={self.discards_left}, Hands Left={self.hands_left}, "
                f"Jokers={len(self.jokers)}/{self.max_jokers}, "
                f"Deck Size={self.deck.size() if self.deck else 0}, "
                f"Hand={self.hand})")
