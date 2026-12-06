from .calculate_cards import *
import random

def computer_turn(computer_cards, cards, discard, open_index):
    if len(open_index) == 4 and calc_all_cards(computer_cards) < 5:
        return True
    garbage_val = calc_one_card(discard[-1])
    has_closed = len(open_index) < 4
    max_open = max(calc_one_card(computer_cards[i]) for i in open_index)
    if garbage_val in ( 0, 1) and (has_closed or garbage_val < max_open):
        chosen_card = discard.pop()
    else:
        chosen_card = cards.pop()
    max_idx = max(open_index, key= lambda i: calc_one_card(computer_cards[i]))
        
    
    
    