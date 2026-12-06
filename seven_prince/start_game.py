from .deal import dealer
from .deck import create_deck
from .printer import *
from .validations import validate_name
from .player_turn import *
from .computer_turn import *





def start():
    deck = create_deck()
    player_cards, computer_cards, cards = dealer(deck)
    discard = []
    discard.append(cards.pop())
    # name = validate_name()
    name = print_start(player_cards , discard)
    turns()    
    
def turns():
    player_turn()
    computer_turn()
    