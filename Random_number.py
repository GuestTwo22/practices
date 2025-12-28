import random

def number_guessing(max_number, max_attempts):
    ai_num = random.randint(1, max_number)
    attempts = 0

    while attempts < max_attempts:
        try:
            guess = int(input(f"Pick a number from 1–{max_number}: "))
            attempts += 1

            if guess < 1 or guess > max_number:
                print(f"Number must be between 1 and {max_number}.")
                continue

            if guess == ai_num:
                print(f"Congratulations! You guessed the number {ai_num}.")
                print(f"Total attempts: {attempts}")
                return
            else:
                print("Try again.")

        except ValueError:
            attempts += 1
            print("Integers only!")

    print(f"Game over! The number was {ai_num}.")


def gamemode():
    while True:
        try:
            choice = int(input(
                "\nPick a difficulty:\n"
                "1 - Easy (1–10, 9 tries)\n"
                "2 - Medium (1–25, 6 tries)\n"
                "3 - Hard (1–50, 4 tries)\n"
                "Choice: "
            ))

            if choice == 1:
                number_guessing(10, 9)
            elif choice == 2:
                number_guessing(25, 6)
            elif choice == 3:
                number_guessing(50, 4)
            else:
                print("Invalid choice.")
                continue

            play_again = input("Play again? (y/n): ").lower()
            if play_again != 'y':
                break

        except ValueError:
            print("Only numbers from 1 to 3.")

gamemode()