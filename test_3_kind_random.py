import random
from collections import Counter
import pandas as pd
from deck import Deck
from card import Card
from typing import Any

# === Configuration ===
HAND_SIZES = list(range(8, 15))  # You can expand this range as needed
SIMULATIONS_PER_CONFIG = 10000
STARTING_DECK_SIZE = 80  # Standard deck size
MIN_DECK_SIZE = 5

# === Utility functions ===
def has_three_of_a_kind(full_hand):
    counts = Counter(card.rank for card in full_hand)
    return any(c >= 3 for c in counts.values())

def choose_optimal_kept(deck_cards, cards_to_keep):
    rank_counts = Counter(card.rank for card in deck_cards)
    sorted_ranks = [rank for rank, _ in rank_counts.most_common()]

    kept = []
    used_cards = set()
    num_pairs = cards_to_keep // 2
    singleton_needed = cards_to_keep % 2 == 1

    # Add pairs
    for rank in sorted_ranks:
        added = 0
        for card in deck_cards:
            if card.rank == rank and card not in used_cards:
                kept.append(card)
                used_cards.add(card)
                added += 1
                if added == 2:
                    break
        if len(kept) >= num_pairs * 2:
            break

    # Add singleton if needed
    if singleton_needed:
        for rank in sorted_ranks:
            if rank in [c.rank for c in kept]:
                continue  # Ensure singleton rank is not already in kept cards
            for card in deck_cards:
                if card.rank == rank and card not in used_cards:
                    kept.append(card)
                    used_cards.add(card)
                    break
            if len(kept) == cards_to_keep:
                break

    return kept

def run_simulation(deck_size, hand_size, cards_to_keep):
    success = 0
    for _ in range(SIMULATIONS_PER_CONFIG):
        # Step 1: Create full 80-card deck
        full_deck = Deck()
        full_deck.generate_random(80)
        all_cards = full_deck.cards[:]

        # Step 2: Choose optimal kept cards from full 80-card pool
        kept = choose_optimal_kept(all_cards, cards_to_keep)

        # Step 3: Remove kept cards from the deck
        remaining_deck = [c for c in all_cards if c not in kept]

        # Step 4: Trim the remaining deck down to the desired deck size
        if len(remaining_deck) > deck_size:
            trimmed_deck = random.sample(remaining_deck, deck_size)
        else:
            trimmed_deck = remaining_deck  # If already at or below target size

        # Step 5: Draw the rest of the hand from the trimmed deck
        draw_count = hand_size - len(kept)
        if draw_count < 0 or draw_count > len(trimmed_deck):
            continue

        draw = random.sample(trimmed_deck, draw_count)
        full_hand = kept + draw

        # Step 6: Evaluate result
        if has_three_of_a_kind(full_hand):
            success += 1

    return round((success / SIMULATIONS_PER_CONFIG) * 100, 2)

def sweep_discard_strategies():
    results = []
    for hand_size in HAND_SIZES:
        for deck_size in range(STARTING_DECK_SIZE - hand_size, MIN_DECK_SIZE - 1, -1):
            for discards in range(5, 0, -1):
                cards_to_keep = hand_size - discards
                print(f"hand size: {hand_size}, cards kept: {cards_to_keep}, discards: {discards}, deck size: {deck_size}")
                if cards_to_keep <= 0:
                    continue
                row: dict[str, Any] = {
                    'HandSize': hand_size,
                    'DeckSize': deck_size,
                    'Discards': discards,
                    'KeptCards': cards_to_keep
                }
                probability = run_simulation(deck_size, hand_size, cards_to_keep)
                label = f'{cards_to_keep}Kept'
                row[label] = probability
                results.append(row)

    df = pd.DataFrame(results)
    df.to_csv("random_deck_discard_sweep_3_kind.csv", index=False)
    print("✅ Results saved to 'random_deck_discard_sweep.csv'")
    return df



# Run the sweep
sweep_discard_strategies()
