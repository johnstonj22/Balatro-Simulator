from random import randint
import test_3_kind_hand_size_8

deck = test_3_kind_hand_size_8.generate_standard_deck()

discard_1_pairs = 0
discard_2_pairs = 0
discard_3_pairs = 0
discard_4_pairs = 0
discard_5_pairs = 0
possible_cards = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]

def check_for_pair(hand):



for i in range(1000):
    temp_deck = deck.copy()
    pair = False
    deck = []
    hand = []
    for j in range(13):
        for k in range(4):
            deck.append(possible_cards[j])
    for card in range(8):
        added = False
        while not added:
            cur_card = possible_cards[randint(0,12)]
            if cur_card not in hand:
                hand.append(cur_card)
                deck.remove(cur_card)
                added = True
    hand.pop()
    hand.append(deck[randint(0,43)])
    for type in possible_cards:
        if hand.count(type) > 1:
            pair = True
    if pair == True:
        discard_1_pairs += 1

for i in range(1000):
    pair = False
    deck = []
    hand = []
    for j in range(13):
        for k in range(4):
            deck.append(possible_cards[j])
    for card in range(8):
        added = False
        while not added:
            cur_card = possible_cards[randint(0,12)]
            if cur_card not in hand:
                hand.append(cur_card)
                deck.remove(cur_card)
                added = True
    for j in range(2):
        hand.pop()
    for j in range(2):
        ran_num = randint(0,43-j)
        hand.append(deck[ran_num])
        deck.pop(ran_num)
    for type in possible_cards:
        if hand.count(type) > 1:
            pair = True
    if pair == True:
        discard_2_pairs += 1


for i in range(1000):
    pair = False
    deck = []
    hand = []
    for j in range(13):
        for k in range(4):
            deck.append(possible_cards[j])
    for card in range(8):
        added = False
        while not added:
            cur_card = possible_cards[randint(0,12)]
            if cur_card not in hand:
                hand.append(cur_card)
                deck.remove(cur_card)
                added = True
    for j in range(3):
        hand.pop()
    for j in range(3):
        ran_num = randint(0,43-j)
        hand.append(deck[ran_num])
        deck.pop(ran_num)
    for type in possible_cards:
        if hand.count(type) > 1:
            pair = True
    if pair == True:
        discard_3_pairs += 1


for i in range(1000):
    pair = False
    deck = []
    hand = []
    for j in range(13):
        for k in range(4):
            deck.append(possible_cards[j])
    for card in range(8):
        added = False
        while not added:
            cur_card = possible_cards[randint(0,12)]
            if cur_card not in hand:
                hand.append(cur_card)
                deck.remove(cur_card)
                added = True
    for j in range(4):
        hand.pop()
    for j in range(4):
        ran_num = randint(0,43-j)
        hand.append(deck[ran_num])
        deck.pop(ran_num)
    for type in possible_cards:
        if hand.count(type) > 1:
            pair = True
    if pair == True:
        discard_4_pairs += 1


for i in range(1000):
    pair = False
    deck = []
    hand = []
    for j in range(13):
        for k in range(4):
            deck.append(possible_cards[j])
    for card in range(8):
        added = False
        while not added:
            cur_card = possible_cards[randint(0,12)]
            if cur_card not in hand:
                hand.append(cur_card)
                deck.remove(cur_card)
                added = True
    for j in range(5):
        hand.pop()
    for j in range(5):
        ran_num = randint(0,43-j)
        hand.append(deck[ran_num])
        deck.pop(ran_num)
    for type in possible_cards:
        if hand.count(type) > 1:
            pair = True
    if pair == True:
        discard_5_pairs += 1
        
print(f"number of pairs from 1 discard {discard_1_pairs}")
print(f"number of pairs from 2 discards {discard_2_pairs}")
print(f"number of pairs from 3 discards {discard_3_pairs}")
print(f"number of pairs from 4 discards {discard_4_pairs}")
print(f"number of pairs from 5 discards {discard_5_pairs}")