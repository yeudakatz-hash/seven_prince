

def dealer(cards):
    player_cards = []
    computer_cards = []
    for i in range(4):
        player_cards.append(cards.pop())
        computer_cards.append(cards.pop())
    return player_cards, computer_cards, cards