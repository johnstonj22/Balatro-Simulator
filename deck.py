from card import Card
import copy
import random

class Deck:
    def __init__(self, cards=None):
        """
        Initialize the deck with an optional list of Card objects.
        If no cards are provided, the deck starts empty.
        """
        self.cards = cards[:] if cards else []

    def __repr__(self):
        return f"Deck({len(self.cards)} cards)"

    def add_card(self, card):
        """Add a single Card object to the deck (allows duplicates)."""
        self.cards.append(card)

    def add_cards(self, new_cards):
        """Add a list of Card objects to the deck."""
        self.cards.extend(new_cards)

    def remove_card(self, card):
        """Remove one copy of a Card from the deck (if present)."""
        if card in self.cards:
            self.cards.remove(card)

    def copy_deck(self):
        # Use deepcopy so that each Card is cloned as well
        return Deck(copy.deepcopy(self.cards))
    
    def draw(self, n=1):
        """Draw n cards randomly (without replacement)."""
        if n > len(self.cards):
            raise ValueError("Not enough cards in the deck to draw.")
        draw = random.sample(self.cards, n)
        for card in draw:
            self.cards.remove(card)
        return draw

    def shuffle(self):
        """Shuffle the deck in place."""
        random.shuffle(self.cards)

    def size(self):
        return len(self.cards)

    def contents(self):
        """Return a copy of the list of cards (do not modify directly)."""
        return self.cards[:]
    
    def generate_standard_deck(self):
        ranks = [str(n) for n in range(2, 11)] + ["J", "Q", "K", "A"]
        suits = ["S", "H", "D", "C"]  # Spades, Hearts, Diamonds, Clubs
        self.cards = [Card(rank, suit) for rank in ranks for suit in suits]

    def generate_random(self, total_cards):
        """Generate a random deck and store it in self.cards."""
        ranks = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
        suits = ['♠', '♥', '♦', '♣']
        all_possible_cards = [Card(rank, suit) for rank in ranks for suit in suits]
        # Sample with replacement (duplicates allowed, as in Balatro)
        self.cards = [random.choice(all_possible_cards) for _ in range(total_cards)]