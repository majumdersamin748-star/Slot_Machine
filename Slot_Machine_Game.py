import random

class SlotMachine:
    def __init__(self, balance=100):
        self.balance = balance
        self.symbols = ["🍒", "🍋", "🔔", "⭐", "💎"]

    def spin(self, bet):
        if bet > self.balance or bet <= 0:
            return "Invalid bet amount."

        
        self.balance -= bet

        
        reels = [random.choice(self.symbols) for _ in range(3)]
        print(" | ".join(reels))

        
        if reels[0] == reels[1] == reels[2]:
            winnings = bet * 10
            self.balance += winnings
            return f"Jackpot! All match. You win {winnings}. Balance: {self.balance}"
        elif reels[0] == reels[1] or reels[1] == reels[2] or reels[0] == reels[2]:
            winnings = bet * 2
            self.balance += winnings
            return f"Two match! You win {winnings}. Balance: {self.balance}"
        else:
            return f"No match. You lost {bet}. Balance: {self.balance}"

    def get_balance(self):
        return self.balance


def play_game():
    machine = SlotMachine(balance=100)
    print("🎰 Welcome to the Slot Machine Game!")
    print(f"Your starting balance is {machine.get_balance()}")

    while machine.get_balance() > 0:
        print("\nBalance:", machine.get_balance())
        bet = int(input("Enter your bet (0 to quit): "))
        if bet == 0:
            print("You walked away with", machine.get_balance())
            break
        result = machine.spin(bet)
        print(result)

    if machine.get_balance() <= 0:
        print("Game over! You ran out of money.")



play_game()
