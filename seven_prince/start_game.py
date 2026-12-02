from .deal import dealer
from .deck import create_deck
from .printer import *
from .validations import validate_name


def start():
    deck = create_deck()
    player_cards, computer_cards, cards = dealer(deck)
    name = validate_name()
    print_start(name, player_cards , cards.pop())