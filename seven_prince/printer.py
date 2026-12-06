



def print_start(cards, top):
    name = input(f"""
============================================
Name?> """)
    print_start_part_two(cards, top)
    return name


def print_start_part_two(cards, top):
    print(f"""
Your cards
[0] {cards[0]} | [1] ? | [2] ? | [3] {cards[3]}
Top discard: {top}
============================================
""")
    
    
def print_menu():
    choose = int(input(f"""
============================================
1. Draw from deck
2. Take top discard
3. End game
Choice?> 
"""))
    return choose



def print_menu_one():
    choose = int(input("""
1. Discard this card
2. Replace one of your cards
Choice?> 
"""))
    return choose


def print_end():
    pass