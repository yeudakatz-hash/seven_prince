

def calc_all_cards(cards):
    val = {7: 0, "j": 0, "Q": 12, "K": 13}
    total = 0
    for card in cards:
        total += calc_one_card(card)
        
        
        

        
        
        
def calc_one_card(card):
    val = {"A": 1, 7: 0, "j": 0, "Q": 12, "K": 13}
    if val.get(card[0]) is None:
        return card[0]
    else:
        return val.get(card[0])