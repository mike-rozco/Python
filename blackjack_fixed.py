"""
Blackjack Game - Fixed Version
A terminal-based Blackjack game with betting, splitting, and doubling down.
"""

import random

# Game constants
SUITS = ['Hearts', 'Diamonds', 'Spades', 'Clubs']
RANKS = ['Ace', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight',
         'Nine', 'Ten', 'Jack', 'Queen', 'King']
VALUES = {
    'Ace': [1, 11], 'Two': 2, 'Three': 3, 'Four': 4, 'Five': 5,
    'Six': 6, 'Seven': 7, 'Eight': 8, 'Nine': 9, 'Ten': 10,
    'Jack': 10, 'Queen': 10, 'King': 10
}


def main():
    """Main game loop."""
    player_money = 1000
    round_number = 0
    player_total_wins = 0
    dealer_total_wins = 0

    print("=" * 50)
    print("Welcome to Blackjack!")
    print("=" * 50)

    while player_money > 0:
        round_number += 1
        print(f"\n{'=' * 50}")
        print(f"Round {round_number} | Your Money: ${player_money}")
        print("=" * 50)

        # Initialize deck and hands
        deck = initialize_deck()
        deck = shuffle_deck(deck)
        player_hand = []
        dealer_hand = []

        # Get bet from player
        bet_amount = get_bet(player_money)

        # Deal initial hands
        deal_initial_hands(deck, player_hand, dealer_hand)

        # Show hands
        print("\nYour hand:")
        display_hand(player_hand)
        print(f"Value: {calculate_hand(player_hand)}\n")

        print("Dealer's hand:")
        print(dealer_hand[0])
        print("[Hidden Card]\n")

        # Check for immediate blackjacks
        result = check_blackjack(player_hand, dealer_hand)
        if result:
            print("\nDealer's hand:")
            display_hand(dealer_hand)
            player_money, player_total_wins, dealer_total_wins = update_money_and_score(
                result, bet_amount, player_money, player_total_wins, dealer_total_wins
            )
            if not play_again():
                break
            continue

        # Check for split opportunity
        has_split = False
        if can_split(player_hand) and player_money >= bet_amount * 2:
            if ask_yes_no("Would you like to split?"):
                has_split = True
                player_hand, player_hand2 = split_hand(player_hand, deck)
                bet_amount2 = bet_amount

                print("\nYour first hand:")
                display_hand(player_hand)
                print(f"Value: {calculate_hand(player_hand)}\n")

                print("Your second hand:")
                display_hand(player_hand2)
                print(f"Value: {calculate_hand(player_hand2)}\n")

        # Check for double down on first hand
        if can_double_down(player_hand) and player_money >= bet_amount * 2:
            if ask_yes_no("Would you like to double down on your first hand?"):
                bet_amount *= 2
                hit(deck, player_hand)
                print("\nYour hand after double down:")
                display_hand(player_hand)
                print(f"Value: {calculate_hand(player_hand)}\n")
        else:
            # Normal hit/stand for first hand
            player_hand = player_turn(deck, player_hand, "your hand")

        # Handle second hand if split
        if has_split:
            if can_double_down(player_hand2) and player_money >= bet_amount2 * 2:
                if ask_yes_no("Would you like to double down on your second hand?"):
                    bet_amount2 *= 2
                    hit(deck, player_hand2)
                    print("\nYour second hand after double down:")
                    display_hand(player_hand2)
                    print(f"Value: {calculate_hand(player_hand2)}\n")
            else:
                player_hand2 = player_turn(deck, player_hand2, "your second hand")

        # Dealer's turn
        print("\nDealer reveals hidden card...")
        print("Dealer's hand:")
        display_hand(dealer_hand)
        print(f"Value: {calculate_hand(dealer_hand)}\n")

        dealer_hand = dealer_turn(deck, dealer_hand)

        # Compare hands and update money for first hand
        print("\n" + "=" * 50)
        print("RESULTS")
        print("=" * 50)
        result1 = compare_hands(player_hand, dealer_hand, "Your first hand" if has_split else "Your hand")
        player_money, player_total_wins, dealer_total_wins = update_money_and_score(
            result1, bet_amount, player_money, player_total_wins, dealer_total_wins
        )

        # Compare second hand if split
        if has_split:
            result2 = compare_hands(player_hand2, dealer_hand, "Your second hand")
            player_money, player_total_wins, dealer_total_wins = update_money_and_score(
                result2, bet_amount2, player_money, player_total_wins, dealer_total_wins
            )

        # Show updated stats
        print(f"\nYour money: ${player_money}")
        print(f"Your wins: {player_total_wins} | Dealer wins: {dealer_total_wins}")

        if player_money <= 0:
            print("\n" + "=" * 50)
            print("You're out of money! Thanks for playing!")
            print("=" * 50)
            break

        if not play_again():
            break

    # Final stats
    print("\n" + "=" * 50)
    print("GAME OVER - Final Stats")
    print("=" * 50)
    print(f"Rounds played: {round_number}")
    print(f"Final money: ${player_money}")
    print(f"Your wins: {player_total_wins}")
    print(f"Dealer wins: {dealer_total_wins}")
    print(f"Ties: {round_number - player_total_wins - dealer_total_wins}")
    print("\nThanks for playing!")


def initialize_deck():
    """Create a standard 52-card deck."""
    deck = []
    for suit in SUITS:
        for rank in RANKS:
            card = f"{rank} of {suit}"
            deck.append(card)
    return deck


def shuffle_deck(deck):
    """Shuffle the deck randomly."""
    random.shuffle(deck)
    return deck


def deal_card(deck):
    """Deal one card from the top of the deck."""
    return deck.pop(0)


def calculate_hand(hand):
    """
    Calculate the value of a hand, handling Aces intelligently.

    Args:
        hand: List of card strings

    Returns:
        Integer value of the hand
    """
    hand_value = 0
    ace_count = 0

    # First, add all non-Ace cards
    for card in hand:
        rank = card.split()[0]
        if rank == 'Ace':
            ace_count += 1
        else:
            hand_value += VALUES[rank]

    # Now add Aces, using 11 when possible
    for _ in range(ace_count):
        if hand_value + 11 <= 21:
            hand_value += 11
        else:
            hand_value += 1

    return hand_value


def display_hand(hand):
    """Display all cards in a hand."""
    for card in hand:
        print(f"  {card}")


def hit(deck, hand):
    """Add a card to a hand."""
    card = deal_card(deck)
    hand.append(card)
    return hand


def deal_initial_hands(deck, player_hand, dealer_hand):
    """Deal initial two cards to player and dealer."""
    player_hand.append(deal_card(deck))
    dealer_hand.append(deal_card(deck))
    player_hand.append(deal_card(deck))
    dealer_hand.append(deal_card(deck))


def check_blackjack(player_hand, dealer_hand):
    """
    Check if either player has blackjack.

    Returns:
        'tie', 'player_win', 'dealer_win', or None
    """
    player_bj = calculate_hand(player_hand) == 21
    dealer_bj = calculate_hand(dealer_hand) == 21

    if player_bj and dealer_bj:
        print("Both have blackjack! It's a tie.")
        return 'tie'
    elif player_bj:
        print("BLACKJACK! You win!")
        return 'player_win'
    elif dealer_bj:
        print("Dealer has blackjack. You lose.")
        return 'dealer_win'

    return None


def compare_hands(player_hand, dealer_hand, hand_name="Your hand"):
    """
    Compare player hand to dealer hand.

    Returns:
        'player_win', 'dealer_win', or 'tie'
    """
    player_score = calculate_hand(player_hand)
    dealer_score = calculate_hand(dealer_hand)

    print(f"\n{hand_name}:")
    display_hand(player_hand)
    print(f"Value: {player_score}")

    print(f"\nDealer's hand:")
    display_hand(dealer_hand)
    print(f"Value: {dealer_score}")

    if player_score > 21:
        print(f"\n{hand_name} busted. You lose!")
        return 'dealer_win'
    elif dealer_score > 21:
        print(f"\nDealer busted. You win!")
        return 'player_win'
    elif player_score == dealer_score:
        print(f"\nTie. Push.")
        return 'tie'
    elif player_score > dealer_score:
        print(f"\nYou win!")
        return 'player_win'
    else:
        print(f"\nYou lose.")
        return 'dealer_win'


def player_turn(deck, hand, hand_name="your hand"):
    """
    Handle player's turn (hit or stand).

    Args:
        deck: The deck to draw from
        hand: The player's hand
        hand_name: Name to display for this hand

    Returns:
        The updated hand
    """
    while calculate_hand(hand) < 21:
        if ask_yes_no(f"Would you like to hit on {hand_name}?"):
            hit(deck, hand)
            print(f"\n{hand_name.capitalize()}:")
            display_hand(hand)
            print(f"Value: {calculate_hand(hand)}\n")

            if calculate_hand(hand) > 21:
                print(f"{hand_name.capitalize()} busted!")
                break
        else:
            print(f"Standing on {hand_name}.")
            break

    return hand


def dealer_turn(deck, hand):
    """
    Handle dealer's turn (must hit on 16 or less, stand on 17+).

    Args:
        deck: The deck to draw from
        hand: The dealer's hand

    Returns:
        The updated hand
    """
    while calculate_hand(hand) < 17:
        print("Dealer hits...")
        hit(deck, hand)
        display_hand(hand)
        print(f"Value: {calculate_hand(hand)}\n")

    if calculate_hand(hand) > 21:
        print("Dealer busted!")
    else:
        print("Dealer stands.")

    return hand


def can_split(hand):
    """Check if a hand can be split (two cards of same rank)."""
    if len(hand) != 2:
        return False
    rank1 = hand[0].split()[0]
    rank2 = hand[1].split()[0]
    return rank1 == rank2


def split_hand(hand, deck):
    """
    Split a hand into two hands.

    Args:
        hand: The original hand (must have 2 cards of same rank)
        deck: The deck to deal new cards from

    Returns:
        Tuple of (first_hand, second_hand)
    """
    hand1 = [hand[0]]
    hand2 = [hand[1]]

    # Deal second card to each hand
    hand1.append(deal_card(deck))
    hand2.append(deal_card(deck))

    return hand1, hand2


def can_double_down(hand):
    """Check if doubling down is allowed (hand value 9, 10, or 11)."""
    value = calculate_hand(hand)
    return value in [9, 10, 11] and len(hand) == 2


def get_bet(player_money):
    """
    Get a valid bet from the player.

    Args:
        player_money: How much money the player has

    Returns:
        Integer bet amount
    """
    while True:
        try:
            bet = int(input(f"Enter your bet (Available: ${player_money}): $"))
            if bet <= 0:
                print("Bet must be positive!")
            elif bet > player_money:
                print(f"You only have ${player_money}!")
            else:
                return bet
        except ValueError:
            print("Please enter a valid number.")


def update_money_and_score(result, bet_amount, player_money, player_wins, dealer_wins):
    """
    Update money and win counters based on result.

    Args:
        result: 'player_win', 'dealer_win', or 'tie'
        bet_amount: Amount bet on this hand
        player_money: Current player money
        player_wins: Current player win count
        dealer_wins: Current dealer win count

    Returns:
        Tuple of (new_player_money, new_player_wins, new_dealer_wins)
    """
    if result == 'player_win':
        player_money += bet_amount
        player_wins += 1
    elif result == 'dealer_win':
        player_money -= bet_amount
        dealer_wins += 1
    # ties don't change money or scores

    return player_money, player_wins, dealer_wins


def ask_yes_no(question):
    """
    Ask a yes/no question.

    Args:
        question: The question to ask

    Returns:
        True for yes, False for no
    """
    while True:
        answer = input(f"{question} (Y/N): ").strip().lower()
        if answer in ['y', 'yes']:
            return True
        elif answer in ['n', 'no']:
            return False
        else:
            print("Please answer Y or N.")


def play_again():
    """Ask if player wants to play another round."""
    return ask_yes_no("\nWould you like to play again?")


if __name__ == "__main__":
    main()
