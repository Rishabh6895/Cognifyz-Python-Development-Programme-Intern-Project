import random

def guessing_game():
    a = int(input("Enter the lower bound of the range: "))
    b = int(input("Enter the upper bound of the range: "))
    secret_number = random.randint(a, b)
    attempts = 0
    print("Welcome to the Guessing Game!")
    print("I have selected a number between",a,"and",b,"Can you guess it?")
    while True:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1
            if guess < secret_number:
                print("Low! Try again.")
            elif guess > secret_number:
                print("High! Try again.")
            else:
                print("Congratulations! You guessed the number", secret_number, "in", attempts, "attempts.")
                break 
        except ValueError:
            print("Please enter a valid integer.")

if __name__ == "__main__":
    guessing_game()