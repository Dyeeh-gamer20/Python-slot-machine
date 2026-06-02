import random

MAX_LINES = 3
MAX_BET = 100
MIN_BET = 1

ROWS = 3
COLS = 3

symbols_count = {
    "A" : 2,
    "B" : 4,
    "C" : 6,
    "D" : 8
}

symbols_value = {
    "A" : 5,
    "B" : 4,
    "C" : 3,
    "D" : 2
}


def check_winnings(columns, lines, bet, values):
    winnings = 0
    winning_lines = []

    for line in range(lines):
        symbol = columns[0][line]

        for column in columns:
            symbol_to_check = column[line]

            if symbol != symbol_to_check:
                break
        else:
            winnings += values[symbol] * bet
            winning_lines.append(line + 1)

    return winnings, winning_lines


def get_slot_machine_spin(rows, cols, symbols):
    all_symbols = []

    for symbol, symbol_count in symbols.items():
        for _ in range(symbol_count):
            all_symbols.append(symbol)

    columns = []
    for _ in range(cols):
        column = []
        current_symbols = all_symbols[:]

        for _ in range(rows):
            value = random.choice(current_symbols)
            current_symbols.remove(value)
            column.append(value)

        columns.append(column)

    return columns

def print_slot_machine(columns):
    for row in range(len(columns[0])):
        for i, column in enumerate(columns):
            if i != len(columns) - 1:
                print(column[row], end=" |")
            else:
                print(column[row], end="")
        print()


def deposit():
    while True:
        try:
            amount = float(input("Enter the amount you want to deposit: $"))
            
            if amount > 0:
                return amount
            else:
                print("Amount must be a positive number.")

        except ValueError:
            print("Invalid input. Please enter a valid number.")

def get_number_of_lines():
    while True:
        lines = input("Enter the number of lines to bet on (1- {MAX_LINES}): ")

        try:
            lines = int(lines)

            if 1 <= lines <= MAX_LINES:
                return lines
            else:
                print(f"Invalid input. Please enter a number between 1 and {MAX_LINES}.")

        except ValueError:
            print("Invalid input. Please enter a valid number.")

def get_bet():
    while True:
        bet = input("Enter the amount you want to bet on each line: $")

        try:
            bet = float(bet)

            if MIN_BET <= bet <= MAX_BET:
                return bet
            else:
                print(F"Invalid input.Please enter a number between ${MIN_BET} and ${MAX_BET}.")

        except ValueError:
            print("Invalid input. Please enter a valid number.")


def spin(balance):
    lines = get_number_of_lines()
    while True:
        bet = get_bet()
        total_bet = bet * lines

        if total_bet > balance:
            print(f"You do not have enough balance to bet that amount. Your current balance is ${balance:.2f}.")
        else:
            break

    slot = get_slot_machine_spin(ROWS, COLS, symbols_count)
    print_slot_machine(slot)

    winnings, winning_lines = check_winnings(slot, lines, bet, symbols_value)
    print(f" You won ${winnings:.2f}.")
    print(f"You won on lines: {','.join(str(line) for line in winning_lines)}")
    return winnings - total_bet



def main():
    balance =deposit()
    while True:
        print(f"Current balance is ${balance:.2f}")
        answer = input("Press enter to play (q to quit).")

        if answer.lower() == "q":
            break
        balance += spin(balance)

    print(f"You left with ${balance:.2f}")


main()