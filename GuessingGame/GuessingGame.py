import random

def display_heading():
    print("Guess the number!\n")

def play_game(limit):

    secret_number = random.randint(1, limit)

    tries = 0
    while True:
        try:
            user_guess = int(input("Your guess: "))
            tries += 1

            if user_guess == secret_number:
                print(f"Your guessed it in {tries} tries. \n")
                break
            elif user_guess > secret_number:
                print("Too High.")
            else:
                print("Too low.")
        except ValueError:
            print("Please enter a valid number.")

def main():
    display_heading()

    while True:
        try:
            limit = int(input("Enter the limit: "))
            play_game(limit)

            play_again = input("Would you like to play again? (y/n): ")
            if play_again.lower() == 'n':
                print("\nBye!")
                input("Press any key to continue . . .")
                break
        except ValueError:
                print("Please enter a valid number.")

if __name__ == "__main__":
    main()