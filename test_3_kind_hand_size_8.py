import random
from collections import Counter
from card import Card
from deck import Deck

# ----------------------------------------
# Utility: Check for 3-of-a-kind in a hand
# ----------------------------------------
def has_three_of_a_kind(cards):
    return any(count >= 3 for count in Counter(card.rank for card in cards).values())

# ----------------------------------------
# Utility: Make a pair from a given rank
# ----------------------------------------
def make_pair(rank):
    return [Card(rank, 'S'), Card(rank, 'H')]

# ----------------------------------------
# Utility: Pick best singleton from trimmed cards
# ----------------------------------------
def get_best_singleton_from_trimmed(trimmed_cards, deck, exclude_ranks):
    deck_rank_counts = Counter(card.rank for card in deck)

    # Rank candidates that are not in excluded set
    candidates = []
    for card in trimmed_cards:
        if card.rank not in exclude_ranks:
            candidates.append((deck_rank_counts[card.rank], card))

    if candidates:
        # Get card with most matching rank remaining in deck
        return max(candidates, key=lambda x: x[0])[1]

    # Fallback if no good matches
    return random.choice(trimmed_cards) if trimmed_cards else None


# ----------------------------------------
# Build partial deck & return singleton
# ----------------------------------------
def build_partial_deck(size, exclude_cards):
    deck = Deck()
    deck.generate_standard_deck()

    for card in exclude_cards:
        deck.remove_card(card)

    all_remaining = deck.contents()
    random.shuffle(all_remaining)

    final_deck_cards = all_remaining[:size]
    trimmed_out = all_remaining[size:]

    singleton = get_best_singleton_from_trimmed(trimmed_out, final_deck_cards, exclude_ranks=[card.rank for card in exclude_cards])
    return Deck(final_deck_cards), singleton

# ----------------------------------------
# Simulate one trial of drawing for 3-of-a-kind
# ----------------------------------------
def simulate_strategy(kept_cards_template, deck_size):
    deck, singleton = build_partial_deck(deck_size, kept_cards_template)

    kept = kept_cards_template.copy()
    if len(kept) == 2 and singleton:
        kept.append(singleton)

    num_draws = 8 - len(kept)
    if num_draws > deck.size():
        return False

    drawn = random.sample(deck.contents(), num_draws)
    final_hand = kept + drawn
    return has_three_of_a_kind(final_hand)

# ----------------------------------------
# Run sweep across deck sizes
# ----------------------------------------
def sweep_deck_sizes(simulations=10000):
    ranks = ['4', '7', 'J']
    kept_1_base = make_pair(ranks[0])
    kept_2 = make_pair(ranks[0]) + make_pair(ranks[1])
    kept_3 = make_pair(ranks[0]) + make_pair(ranks[1]) + make_pair(ranks[2])

    print("DeckSize | 1Pair(5)     | 2Pair(4)     | 3Pair(2)")
    print("---------|--------------|--------------|-------------")

    for deck_size in range(44, 4, -1):
        hits_1 = hits_2 = hits_3 = 0

        for _ in range(simulations):
            if simulate_strategy(kept_1_base, deck_size):
                hits_1 += 1
            if simulate_strategy(kept_2, deck_size):
                hits_2 += 1
            if simulate_strategy(kept_3, deck_size):
                hits_3 += 1

        prob1 = hits_1 / simulations
        prob2 = hits_2 / simulations
        prob3 = hits_3 / simulations

        print(f"{deck_size:>8} | {prob1:>10.2%} | {prob2:>10.2%} | {prob3:>9.2%}")

# 🟢 To run:
sweep_deck_sizes()
