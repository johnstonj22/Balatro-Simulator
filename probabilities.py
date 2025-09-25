import itertools
import random
from collections import Counter

def has_pair(cards):
    rank_counts = Counter(card.rank for card in cards)
    return any(count >= 2 for count in rank_counts.values())

def best_discard_for_pair(hand, deck, simulations=1000):
    """
    Returns a tuple: (pair_probability, kept_cards, discarded_cards)
    Picks cards to keep that have the most matching ranks in the deck.
    """
    hand_size = len(hand)
    max_discards = min(5, hand_size)
    best_prob = 0
    best_kept = []
    best_discarded = []

    # Count how many cards of each rank are left in the deck
    deck_rank_counts = Counter(card.rank for card in deck.contents())

    # Map each card in the hand to how many matches are left in the deck
    card_match_counts = [(i, card, deck_rank_counts[card.rank]) for i, card in enumerate(hand)]

    # Try all discard sizes from 1 to max
    for discard_count in range(1, max_discards + 1):
        keep_count = hand_size - discard_count

        # Sort cards by number of matching ranks remaining
        sorted_cards = sorted(card_match_counts, key=lambda x: -x[2])
        kept_entries = sorted_cards[:keep_count]
        discard_entries = sorted_cards[keep_count:]

        kept_cards = [entry[1] for entry in kept_entries]
        discarded_cards = [entry[1] for entry in discard_entries]

        # Simulate draws
        hits = 0
        for _ in range(simulations):
            sim_deck = deck.copy_deck().contents()
            drawn = random.sample(sim_deck, discard_count)
            simulated_hand = kept_cards + drawn
            if has_pair(simulated_hand):
                hits += 1

        prob = hits / simulations
        if prob > best_prob:
            best_prob = prob
            best_kept = kept_cards
            best_discarded = discarded_cards

    return (best_prob, best_kept, best_discarded)

def has_three_of_a_kind(cards):
    rank_counts = Counter(card.rank for card in cards)
    return any(count >= 3 for count in rank_counts.values())

def best_discard_for_three_of_a_kind(hand, deck, simulations=1000):
    """
    Returns (probability, kept_cards, discarded_cards)
    Determines the best discard strategy to maximize the chance of forming a Three of a Kind,
    accounting for hand size, pairs, and valid matches in deck.
    """
    hand_size = len(hand)
    max_discards = 5
    min_kept = hand_size - max_discards
    best_prob = 0
    best_kept = []
    best_discarded = []

    # counter creates a dictionary where each rank is the key and the count is the value
    deck_rank_counts = Counter(card.rank for card in deck.contents())
    hand_rank_counts = Counter(card.rank for card in hand)

    # ✅ Filter pairs that have at least 1 matching card left in the deck
    pairs_or_better = [(rank, count) for rank, count in hand_rank_counts.items()
                       if count >= 2 and deck_rank_counts[rank] > 0]

    # Sort pairs by how many matching cards remain
    pairs_sorted = sorted(pairs_or_better, key=lambda x: deck_rank_counts[x[0]], reverse=True)

    candidate_keep_sets = []

    # ✅ Option 1: Keep top 1, 2, or 3 pairs (only valid ones)
    for pair_count in range(1, min(4, len(pairs_sorted) + 1)):
        ranks_to_keep = {rank for rank, _ in pairs_sorted[:pair_count]}
        kept = [card for card in hand if card.rank in ranks_to_keep]
        # Pad if needed
        if len(kept) < min_kept:
            remaining = [card for card in hand if card not in kept]
            singleton_scores = sorted(
                [c for c in remaining if deck_rank_counts[c.rank] > 0],
                key=lambda c: deck_rank_counts[c.rank],
                reverse=True
            )
            kept.extend(singleton_scores[:min_kept - len(kept)])
        discarded = [card for card in hand if card not in kept]
        candidate_keep_sets.append((kept, discarded))

    # ✅ Option 2: Keep singleton with ≥2 matches in deck
    singleton_cards = [(card, deck_rank_counts[card.rank]) for card in hand
                       if hand_rank_counts[card.rank] == 1 and deck_rank_counts[card.rank] >= 2]

    if singleton_cards:
        best_singleton = max(singleton_cards, key=lambda x: x[1])[0]
        kept = [best_singleton]
        # Pad if needed
        remaining = [card for card in hand if card != best_singleton]
        pad = sorted(
            [c for c in remaining if deck_rank_counts[c.rank] > 0],
            key=lambda c: deck_rank_counts[c.rank],
            reverse=True
        )
        kept.extend(pad[:max(0, min_kept - len(kept))])
        discarded = [card for card in hand if card not in kept]
        candidate_keep_sets.append((kept, discarded))

    # ✅ Option 3: Discard everything (if hand size ≥ 5)
    if hand_size >= 5:
        candidate_keep_sets.append(([], hand[:]))

    # 🔁 Simulate all candidate keep/discard sets
    for kept_cards, discarded_cards in candidate_keep_sets:
        num_draws = len(discarded_cards)
        if num_draws > max_discards:
            continue  # invalid

        hits = 0
        for _ in range(simulations):
            sim_deck = deck.copy_deck().contents()
            drawn = random.sample(sim_deck, num_draws)
            final_hand = kept_cards + drawn
            if has_three_of_a_kind(final_hand):
                hits += 1

        prob = hits / simulations
        if prob > best_prob:
            best_prob = prob
            best_kept = kept_cards
            best_discarded = discarded_cards

    return (best_prob, best_kept, best_discarded)
