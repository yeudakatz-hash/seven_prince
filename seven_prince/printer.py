



def print_start(name, cards, top):
    name = input(f"""
============================================
Name: {name}""")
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
    choose = input(f"""
============================================
1. Draw from deck
2. Take top discard
3. End game
Choice?> 
""")
    return choose