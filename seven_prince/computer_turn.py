from .calculate_cards import *
import random

def computer_turn(computer_cards, cards, discard, open_index):
    if len(open_index) == 4 and calc_all_cards(computer_cards) <= 5:
        return True
    garbage_val = calc_one_card(discard[-1])
    has_closed = len(open_index) < 4
    max_open = max(calc_one_card(computer_cards[i]) for i in open_index)
    if garbage_val in ( 0, 1) and (has_closed or garbage_val < max_open):
        choosen_card = discard.pop()
    else:
        choosen_card = deck.pop()
    max_idx = max(open_index, key= lambda i: calc_one_card(computer_cards[i]))
        
    elif garbage[0] in (0, 1) and (garbage[0] < max([c[0] for c in computer_cards]) or len(list_open_computer) < 4):
        max_card = max(c for c in computer_cards) 
        if garbage < max_card:
            max_card, garbage = garbage, max_card
        else:
            if 2 not in list_open_computer:
                computer_cards[1], garbage = garbage, computer_cards[1]
            elif 3 not in list_open_computer:
                computer_cards[2], garbage = garbage, computer_cards[2]
    else:
        pass
    #אחרי אליף לעשות משתנה שיחזיק מאיפה לעשות את ההחלפה
    
    
    
    
def stage1():
