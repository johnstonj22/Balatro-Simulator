class Card:
    def __init__(self, rank, suit, edition=None, seal=None, enhancement=None):
        """
        rank: '2' to '10', 'J', 'Q', 'K', 'A'
        suit: 'S', 'H', 'D', 'C'
        edition: 'Gold', 'Holographic', 'Polychrome', etc.
        seal: 'Red', 'Blue', 'Gold', etc.
        enhancement: 'Steel', 'Mult', 'Chips', etc.
        """
        self.rank = rank
        self.suit = suit
        self.edition = edition
        self.seal = seal
        self.enhancement = enhancement
        self.chips = self._calculate_chips()

    def _calculate_chips(self):
        """Returns chip value based on card rank."""
        if self.rank in {'J', 'Q', 'K'}:
            return 10
        elif self.rank == 'A':
            return 11
        else:
            return int(self.rank)  # handles '2' to '10'

    def __repr__(self):
        tags = []
        if self.edition:
            tags.append(f"Edition={self.edition}")
        if self.seal:
            tags.append(f"Seal={self.seal}")
        if self.enhancement:
            tags.append(f"Enh={self.enhancement}")
        tag_str = f" [{', '.join(tags)}]" if tags else ""
        return f"{self.rank}{self.suit}{tag_str}"

    def __eq__(self, other):
        return (
            isinstance(other, Card)
            and self.rank == other.rank
            and self.suit == other.suit
            and self.edition == other.edition
            and self.seal == other.seal
            and self.enhancement == other.enhancement
        )

    def __hash__(self):
        return hash((self.rank, self.suit, self.edition, self.seal, self.enhancement))

    def copy(self):
        new_card = Card(self.rank, self.suit, self.edition, self.seal, self.enhancement)
        return new_card
