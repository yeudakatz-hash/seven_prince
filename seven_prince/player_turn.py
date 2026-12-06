from .printer import *

####צריכה גם לקבל את הפח
def player_turn(player_cards, cards, discard, open_player_cards):
    print([p if i in open_player_cards else "?" for i, p in enumerate(player_cards)])
    choose = print_menu()
    if choose == 1:
        drew = cards.pop()
        print(f"You drew: {drew}")
        choose = print_menu_one()
        if choose == 1:
            discard.append(drew)
        elif choose == 2:
            card_to_change = int(input("Which card do you want to replace (0-3)?> "))
            print(f"You discarded: {player_cards[card_to_change]}")
            discard.append(player_cards[card_to_change])
            player_cards[card_to_change] = drew 
            if card_to_change not in open_player_cards: open_player_cards.append(card_to_change)           
            print("============================================")
    elif choose == 2:
        drew = cards.pop()
        card_to_change = int(input("Which card do you want to replace (0-3)?> "))
        print(f"You discarded: {player_cards[card_to_change]}")
        discard.append(player_cards[card_to_change])
        player_cards[card_to_change] = drew 
        if card_to_change not in open_player_cards: open_player_cards.append(card_to_change)           
      
        print("============================================")
    elif choose == 3:
        return True
    #הפעלת פונקציה שתיקח את הקלפים של שני השחקנים ותבדוק אותם
    print([p if i in open_player_cards else "?" for i, p in enumerate(player_cards)])

    return False
