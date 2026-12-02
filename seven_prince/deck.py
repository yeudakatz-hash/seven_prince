from random import shuffle

def create_deck():
    specials = {11: "J", 12: "Q", 13: "K"}
    deck = []
    for i in range(1, 14): 
        for j in ("♥", "♦" , "♠" , "♣"):
            if specials.get(i) != None:
                deck.append((specials.get(i), j))
            else: 
                deck.append((i, j))
    shuffle(deck)        
    return deck

