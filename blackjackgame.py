import random

# Function to create a deck of cards
def create_deck():
    suits = ['Hearts', 'Diamonds', 'Clubs', 'Spades']
    ranks = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
    deck = [f'{rank} of {suit}' for suit in suits for rank in ranks]
    random.shuffle(deck)
    return deck

# Calculate hand value
def calculate_hand(hand):
    value = 0
    ace_count = 0
    for card in hand:
        rank = card.split()[0]
        if rank in ['J', 'Q', 'K']:
            value += 10
        elif rank == 'A':
            value += 11
            ace_count += 1
        else:
            value += int(rank)
    while value > 21 and ace_count:
        value -= 10
        ace_count -= 1
    return value

# Display hands
def show_hands(player_hand, dealer_hand, reveal_dealer=False):
    print("\nPlayer's hand:", player_hand, "Value:", calculate_hand(player_hand))
    if reveal_dealer:
        print("Dealer's hand:", dealer_hand, "Value:", calculate_hand(dealer_hand))
    else:
        print("Dealer's hand: [", dealer_hand[0], ", ? ]")

# Main game function
def blackjack():
    print("Welcome to Blackjack!")
    money = 100  # Starting money

    while money > 0:
        print(f"\nYou have ${money}")
        # Take bet
        while True:
            try:
                bet = int(input("Enter your bet: $"))
                if 0 < bet <= money:
                    break
                else:
                    print("Invalid bet amount.")
            except:
                print("Enter a valid number.")

        deck = create_deck()
        player_hand = [deck.pop(), deck.pop()]
        dealer_hand = [deck.pop(), deck.pop()]

        # Player turn
        while True:
            show_hands(player_hand, dealer_hand)
            if calculate_hand(player_hand) == 21:
                print("Blackjack! Let's see the dealer...")
                break
            move = input("Do you want to [hit] or [stand]? ").lower()
            if move == 'hit':
                player_hand.append(deck.pop())
                if calculate_hand(player_hand) > 21:
                    show_hands(player_hand, dealer_hand, reveal_dealer=True)
                    print("You busted! Dealer wins.")
                    money -= bet
                    break
            elif move == 'stand':
                break
            else:
                print("Invalid input.")

        # Dealer turn (only if player didn't bust)
        if calculate_hand(player_hand) <= 21:
            while calculate_hand(dealer_hand) < 17:
                dealer_hand.append(deck.pop())
            show_hands(player_hand, dealer_hand, reveal_dealer=True)

            player_value = calculate_hand(player_hand)
            dealer_value = calculate_hand(dealer_hand)

            if dealer_value > 21 or player_value > dealer_value:
                print(f"You win ${bet}!")
                money += bet
            elif player_value < dealer_value:
                print(f"Dealer wins! You lose ${bet}.")
                money -= bet
            else:
                print("It's a tie! Bet returned.")

        # Check if player wants to continue
        if money <= 0:
            print("You're out of money! Game over.")
            break
        again = input("\nDo you want to play another round? [yes/no] ").lower()
        if again != 'yes':
            print(f"You leave with ${money}. Thanks for playing!")
            break

if __name__ == "__main__":
    blackjack()
