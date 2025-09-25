import random
from collections import Counter
from card import Card
from deck import Deck
import pandas as pd

def generate_matching_cards(rank, count, exclude=[]):
    suits = ['S', 'H', 'D', 'C']
    return [Card(rank, suit) for suit in suits if Card(rank, suit) not in exclude][:count]

def get_best_singleton_from_trimmed(trimmed_out, deck_cards, exclude_ranks=[]):
    deck_rank_counts = Counter(card.rank for card in deck_cards)
    candidates = []
    for card in trimmed_out:
        if card.rank not in exclude_ranks:
            candidates.append((deck_rank_counts[card.rank], card))
    if not candidates:
        return None
    candidates.sort(reverse=True, key=lambda x: x[0])
    return candidates[0][1]

def build_partial_deck(deck_size, kept_cards):
    deck = Deck()
    deck.generate_standard_deck()
    for card in kept_cards:
        deck.remove_card(card)
    all_remaining = deck.cards
    random.shuffle(all_remaining)
    final_deck_cards = all_remaining[:deck_size]
    trimmed_out = all_remaining[deck_size:]
    return final_deck_cards, trimmed_out

def has_three_of_a_kind(starting_cards, drawn_cards):
    total = starting_cards + drawn_cards
    counts = Counter(card.rank for card in total)
    return any(count >= 3 for count in counts.values())

def sweep_hand_and_deck_sizes_all_discards():
    all_results = []
    debug_log = []  # For storing detailed simulation info
    ranks = '23456789TJQKA'

    for hand_size in range(8, 15):
        max_deck_size = 52 - hand_size
        for deck_size in range(max_deck_size, 4, -1):
            for discards in range(5, 0, -1):
                cards_to_keep = hand_size - discards
                if cards_to_keep <= 0:
                    continue

                num_pairs = cards_to_keep // 2
                singleton_count = 1 if cards_to_keep % 2 == 1 else 0
                selected_ranks = ranks[:num_pairs]
                kept = []

                for i in range(num_pairs):
                    kept += generate_matching_cards(selected_ranks[i], 2)

                label = f'{num_pairs}Pair' + ('+1' if singleton_count == 1 else '')
                success = 0

                for i in range(10000):
                    partial_deck, trimmed = build_partial_deck(deck_size, kept)
                    working_kept = kept[:]

                    if singleton_count == 1:
                        singleton = get_best_singleton_from_trimmed(
                            trimmed_out=trimmed,
                            deck_cards=partial_deck,
                            exclude_ranks=[card.rank for card in kept]
                        )
                        if singleton:
                            working_kept.append(singleton)

                    draw_count = hand_size - len(working_kept)
                    drawn = partial_deck[:draw_count]
                    full_hand = working_kept + drawn
                    is_success = has_three_of_a_kind(working_kept, drawn)
                    if is_success:
                        success += 1

                    # Store debug info for every 1000th simulation
                    if i % 1000 == 0:
                        debug_log.append({
                            'HandSize': hand_size,
                            'DeckSize': deck_size,
                            'Discards': discards,
                            'Strategy': label,
                            'KeptCards': ','.join(str(c) for c in working_kept),
                            'DeckAfterKept': ','.join(str(c) for c in partial_deck),
                            'DrawnCards': ','.join(str(c) for c in drawn),
                            'FinalHand': ','.join(str(c) for c in full_hand),
                            'Success': is_success
                        })

                result_row = {
                    'HandSize': hand_size,
                    'DeckSize': deck_size,
                    'Discards': discards,
                    'KeptCards': cards_to_keep,
                    'Strategy': label,
                    'SuccessRate': round((success / 10000) * 100, 2)
                }
                all_results.append(result_row)

    # Save debug logs
    pd.DataFrame(debug_log).to_csv("debug_simulation_log.csv", index=False)
    print("🐞 Debug data saved to 'debug_simulation_log.csv'")
    pd.DataFrame(all_results).to_csv("deck_sweep_summary.csv", index=False)
    print("📊 Summary data saved to 'deck_sweep_summary.csv'")

    return pd.DataFrame(all_results)


'''
version 2

def sweep_hand_and_deck_sizes_all_discards():
    all_results = []
    ranks = '23456789TJQKA'

    for hand_size in range(8, 15):  # Hand sizes 8 to 14
        max_deck_size = 52 - hand_size
        for deck_size in range(max_deck_size, 4, -1):  # Down to deck size of 5
            for discards in range(5, 0, -1):
                cards_to_keep = hand_size - discards
                if cards_to_keep <= 0:
                    continue

                num_pairs = cards_to_keep // 2
                singleton_count = 1 if cards_to_keep % 2 == 1 else 0
                selected_ranks = ranks[:num_pairs]

                kept = []
                for i in range(num_pairs):
                    kept += generate_matching_cards(selected_ranks[i], 2)

                label = f'{num_pairs}Pair' + ('+1' if singleton_count == 1 else '')
                success = 0

                for _ in range(10000):
                    if _ == 0:
                        print(f"HandSize: {hand_size}, DeckSize: {deck_size}, Strategy: {label}")

                    partial_deck, trimmed = build_partial_deck(deck_size, kept)
                    working_kept = kept[:]

                    if singleton_count == 1:
                        singleton = get_best_singleton_from_trimmed(
                            trimmed_out=trimmed,
                            deck_cards=partial_deck,
                            exclude_ranks=[card.rank for card in kept]
                        )
                        if singleton:
                            working_kept.append(singleton)

                    draw_count = hand_size - len(working_kept)
                    drawn = partial_deck[:draw_count]
                    if has_three_of_a_kind(working_kept, drawn):
                        success += 1

                result_row = {
                    'HandSize': hand_size,
                    'DeckSize': deck_size,
                    'Discards': discards,
                    'KeptCards': cards_to_keep,
                    'Strategy': label,
                    'SuccessRate': round((success / 10000) * 100, 2)
                }
                all_results.append(result_row)

    return pd.DataFrame(all_results)

# Run the test
df = sweep_hand_and_deck_sizes_all_discards()
df.to_csv("deck_sweep_results_3_kind_standard_52_card_run_2.csv", index=False)
print("✅ Results saved to 'deck_sweep_results.csv'")
'''

'''
version 1
import random
from collections import Counter
from card import Card
from deck import Deck
import pandas as pd

def generate_matching_cards(rank, count, exclude=[]):
    suits = ['S', 'H', 'D', 'C']
    return [Card(rank, suit) for suit in suits if Card(rank, suit) not in exclude][:count]

def get_best_singleton_from_trimmed(trimmed_out, deck_cards, exclude_ranks=[]):
    deck_rank_counts = Counter(card.rank for card in deck_cards)
    candidates = []
    for card in trimmed_out:
        if card.rank not in exclude_ranks:
            candidates.append((deck_rank_counts[card.rank], card))
    if not candidates:
        return None
    candidates.sort(reverse=True, key=lambda x: x[0])
    return candidates[0][1]

def build_partial_deck(deck_size, kept_cards):
    deck = Deck()
    deck.generate_standard_deck()
    for card in kept_cards:
        deck.remove_card(card)
    all_remaining = deck.cards
    random.shuffle(all_remaining)
    final_deck_cards = all_remaining[:deck_size]
    trimmed_out = all_remaining[deck_size:]
    return final_deck_cards, trimmed_out

def has_three_of_a_kind(starting_cards, drawn_cards):
    total = starting_cards + drawn_cards
    counts = Counter(card.rank for card in total)
    return any(count >= 3 for count in counts.values())

def sweep_hand_and_deck_sizes_custom():
    all_results = []
    ranks = '23456789TJQKA'

    hand_strategies = {
        8:  [('1Pair+1', 2, 1), ('2Pair', 4, 0), ('3Pair', 6, 0)],
        9:  [('2Pair', 4, 0), ('3Pair', 6, 0), ('4Pair', 8, 0)],
        10: [('2Pair+1', 4, 1), ('3Pair', 6, 0), ('4Pair', 8, 0)],
        11: [('3Pair', 6, 0), ('4Pair', 8, 0), ('5Pair', 10, 0)],
        12: [('3Pair+1', 6, 1), ('4Pair', 8, 0), ('5Pair', 10, 0)],
        13: [('4Pair', 8, 0), ('5Pair', 10, 0), ('6Pair', 12, 0)],
        14: [('4Pair+1', 8, 1), ('5Pair', 10, 0), ('6Pair', 12, 0)],
    }

    for hand_size, strategies in hand_strategies.items():
        max_deck_size = 52 - hand_size
        for deck_size in range(max_deck_size, 4, -1):
            sim_counts = {'HandSize': hand_size, 'DeckSize': float(deck_size)}
            for label, pair_cards, singleton_count in strategies:
                total_needed_ranks = (pair_cards // 2) + singleton_count
                selected_ranks = ranks[:total_needed_ranks]
                kept = []

                for i in range(pair_cards // 2):
                    kept += generate_matching_cards(selected_ranks[i], 2)

                success = 0
                for _ in range(10000):
                    if _ == 0:
                        print(f"hand size: {hand_size}, strategy: {label}, deck size: {deck_size}")
                    partial_deck, trimmed = build_partial_deck(deck_size, kept)
                    working_kept = kept[:]

                    if singleton_count == 1:
                        singleton = get_best_singleton_from_trimmed(
                            trimmed_out=trimmed,
                            deck_cards=partial_deck,
                            exclude_ranks=[card.rank for card in kept]
                        )
                        if singleton:
                            working_kept.append(singleton)

                    draw_count = hand_size - len(working_kept)
                    drawn = partial_deck[:draw_count]
                    if has_three_of_a_kind(working_kept, drawn):
                        success += 1

                sim_counts[label] = round((success / 10000) * 100, 2)
            all_results.append(sim_counts)

    return pd.DataFrame(all_results)

df = sweep_hand_and_deck_sizes_custom()
df.to_csv("deck_sweep_results.csv", index=False)
print("✅ Results saved to 'deck_sweep_results.csv'")
'''