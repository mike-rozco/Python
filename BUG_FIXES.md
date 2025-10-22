# Blackjack Bug Fixes - Side-by-Side Comparison

This document shows each bug in your original code with the fix.

---

## Bug #1: Bet Never Assigned to bet_amount

### ❌ Original Code (Lines 33-40)
```python
while True:
    try:
        bet = int(input("Please enter your bet: "))
        break
    except ValueError:
        print("That was not a valid bet. Please enter a number.")

# Later at line 85:
if answer.lower() == 'y':
    bet_amount *= 2  # bet_amount is still 0!
```

### ✅ Fixed Code
```python
while True:
    try:
        bet_amount = int(input(f"Enter your bet (Available: ${player_money}): $"))
        if bet_amount <= 0:
            print("Bet must be positive!")
        elif bet_amount > player_money:
            print(f"You only have ${player_money}!")
        else:
            break
    except ValueError:
        print("Please enter a valid number.")

# Now bet_amount has the correct value everywhere
```

**Why this matters:** Your game was always betting $0, so money never changed!

---

## Bug #2: Variables Not Initialized

### ❌ Original Code (Line 55-62)
```python
if player_hand[0].split()[0] == player_hand[1].split()[0]:
    answer = input("Would you like to split? (Y/N) ")
    if answer.lower() == 'y':
        bet_amount2 = bet_amount  # bet_amount is 0, remember?
        player_hand2 = []
        player_hand = player_hand[0]  # This makes it a STRING!
        player_hand.append(deal_card(deck))  # Can't append to string!
```

### ✅ Fixed Code
```python
# Initialize at start of round
player_hand2 = []
bet_amount2 = 0
has_split = False

# Later, in split logic:
if can_split(player_hand) and player_money >= bet_amount * 2:
    if ask_yes_no("Would you like to split?"):
        has_split = True
        player_hand, player_hand2 = split_hand(player_hand, deck)
        bet_amount2 = bet_amount
```

**Why this matters:** Code would crash when trying to append to a string.

---

## Bug #3: Undefined Variable References

### ❌ Original Code (Lines 88-92)
```python
# player_hand2 might not exist if user didn't split!
if calculate_hand(player_hand2) == 9 or calculate_hand(player_hand2) == 10:
    answer = input("Would you like to double down? (Y/N) ")
```

### ✅ Fixed Code
```python
# Only check second hand if we actually split
if has_split:
    if can_double_down(player_hand2) and player_money >= bet_amount2 * 2:
        if ask_yes_no("Would you like to double down on your second hand?"):
            bet_amount2 *= 2
            hit(deck, player_hand2)
```

**Why this matters:** Code crashes with "NameError: player_hand2 not defined".

---

## Bug #4: Score/Money Updates Outside Loop

### ❌ Original Code (Lines 138-150)
```python
while game_over == False and player_money > 0:
    # ... game logic ...

# THESE ARE OUTSIDE THE LOOP!
if player_win == True:
    player_money += bet_amount  # Only executes once at end
    player_score += 1
else:
    player_money -= bet_amount
    dealer_score += 1
```

### ✅ Fixed Code
```python
while player_money > 0:
    # ... game logic ...

    # INSIDE THE LOOP, after comparing hands:
    result1 = compare_hands(player_hand, dealer_hand)
    player_money, player_total_wins, dealer_total_wins = update_money_and_score(
        result1, bet_amount, player_money, player_total_wins, dealer_total_wins
    )

    if has_split:
        result2 = compare_hands(player_hand2, dealer_hand)
        player_money, player_total_wins, dealer_total_wins = update_money_and_score(
            result2, bet_amount2, player_money, player_total_wins, dealer_total_wins
        )
```

**Why this matters:** Scores and money only counted the last round, not all rounds!

---

## Bug #5: Local Variables Don't Propagate

### ❌ Original Code (Lines 232-246)
```python
def check_blackjack(player_hand, dealer_hand):
    if calculate_hand(player_hand) == 21 and calculate_hand(dealer_hand) == 21:
        print("Tie. Push.")
        tie = True  # This is a LOCAL variable!
        return True
    elif calculate_hand(player_hand) == 21:
        print("You have blackjack. You win!")
        player_win = True  # This is also LOCAL!
        return True
```

### ✅ Fixed Code
```python
def check_blackjack(player_hand, dealer_hand):
    """Check for blackjack. Returns result string or None."""
    player_bj = calculate_hand(player_hand) == 21
    dealer_bj = calculate_hand(dealer_hand) == 21

    if player_bj and dealer_bj:
        print("Both have blackjack! It's a tie.")
        return 'tie'  # Return the RESULT
    elif player_bj:
        print("BLACKJACK! You win!")
        return 'player_win'  # Return the RESULT
    elif dealer_bj:
        print("Dealer has blackjack. You lose.")
        return 'dealer_win'  # Return the RESULT

    return None  # No blackjack

# In main():
result = check_blackjack(player_hand, dealer_hand)
if result:
    player_money, wins, losses = update_money_and_score(
        result, bet_amount, player_money, wins, losses
    )
```

**Why this matters:** Setting `player_win = True` in a function doesn't affect the variable in main()!

---

## Bug #6: Import Inside Function

### ❌ Original Code (Lines 183-187)
```python
def shuffle_deck(deck):
    import random  # Don't import inside functions!
    random.shuffle(deck)
    return deck
```

### ✅ Fixed Code
```python
# At top of file:
import random

def shuffle_deck(deck):
    """Shuffle the deck randomly."""
    random.shuffle(deck)
    return deck
```

**Why this matters:** Imports should be at the top of the file for clarity and efficiency.

---

## Bug #7: Global Variables

### ❌ Original Code
```python
game_over = False  # Global variable

def main():
    while game_over == False:  # Reading global
        # ...
        if something:
            game_over = True  # Trying to set global (doesn't work!)
```

### ✅ Fixed Code
```python
# No global variable needed!

def main():
    player_money = 1000

    while player_money > 0:  # Local variable
        # ...
        if not play_again():  # Just break from loop
            break
```

**Why this matters:** Global variables make code harder to understand and debug.

---

## Bug #8: Dealer Hits on 17

### ❌ Original Code (Lines 109-110)
```python
while calculate_hand(dealer_hand) <= 17:
    hit(deck, dealer_hand)
```

### ⚠️ Technically Works, But Incorrect

This makes the dealer hit ON 17, but standard blackjack rules say dealer stands on 17.

### ✅ Fixed Code
```python
while calculate_hand(dealer_hand) < 17:  # Hit on 16 or less
    hit(deck, dealer_hand)
```

**Why this matters:** Dealer should stand on 17, not hit.

---

## Bug #9: Split Logic Broken

### ❌ Original Code (Lines 60-62)
```python
player_hand = player_hand[0]  # This is now a STRING: "Ace of Hearts"
player_hand.append(deal_card(deck))  # ERROR: Can't append to string!
player_hand2.append(player_hand[1])  # ERROR: player_hand[1] doesn't exist!
```

### ✅ Fixed Code
```python
def split_hand(hand, deck):
    """Split a hand into two hands."""
    hand1 = [hand[0]]  # First card in a LIST
    hand2 = [hand[1]]  # Second card in a LIST

    # Deal second card to each hand
    hand1.append(deal_card(deck))
    hand2.append(deal_card(deck))

    return hand1, hand2

# In main:
player_hand, player_hand2 = split_hand(player_hand, deck)
```

**Why this matters:** Need to keep hands as lists, not convert to strings!

---

## Bug #10: Bust Detection

### ❌ Original Code (Lines 95-106)
```python
while calculate_hand(player_hand) < 21:
    answer = input("Would you like to hit? (Y/N) ")
    if answer.lower() == 'y':
        hit(deck, player_hand)
    else:
        break

    if calculate_hand(player_hand) > 21:  # This check is INSIDE the loop
        print("You busted. You lose.")
        game_over = True  # But this doesn't stop the game!
        break
```

**Issue:** Setting `game_over = True` doesn't actually do anything here.

### ✅ Fixed Code
```python
def player_turn(deck, hand, hand_name="your hand"):
    """Handle player's turn."""
    while calculate_hand(hand) < 21:
        if ask_yes_no(f"Would you like to hit on {hand_name}?"):
            hit(deck, hand)
            print(f"\n{hand_name.capitalize()}:")
            display_hand(hand)
            print(f"Value: {calculate_hand(hand)}\n")

            if calculate_hand(hand) > 21:
                print(f"{hand_name.capitalize()} busted!")
                break  # Exit the loop
        else:
            print(f"Standing on {hand_name}.")
            break

    return hand

# The bust is then handled in compare_hands():
if player_score > 21:
    print(f"\n{hand_name} busted. You lose!")
    return 'dealer_win'
```

**Why this matters:** Cleaner separation of concerns - player_turn handles hitting, compare_hands handles determining winner.

---

## Summary of Key Learning Points

1. **Variable Scope:** Variables set inside functions are local unless returned
2. **Return Values:** Functions should return results, not set globals
3. **Initialization:** Always initialize variables before use
4. **Data Types:** Be careful not to convert lists to strings accidentally
5. **Loop Placement:** Make sure updates happen inside loops, not after
6. **Input Validation:** Always validate user input (amount, range, etc.)
7. **Imports:** Put imports at top of file
8. **Testing:** Test each feature as you build it

---

## Testing Checklist

After fixing these bugs, test:

- [ ] Money changes correctly when you win/lose
- [ ] Money changes correctly when you tie
- [ ] Scores update every round
- [ ] Can split successfully
- [ ] Can double down on both hands when split
- [ ] Can't bet more money than you have
- [ ] Dealer stands on 17
- [ ] Bust detection works
- [ ] Can play multiple rounds
- [ ] Game ends when out of money

---

Good luck with the fixes! These are common mistakes that everyone makes when learning Python. The important thing is understanding WHY they're bugs and how to fix them.
