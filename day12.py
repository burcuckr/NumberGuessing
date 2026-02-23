import random

def game(turns):
    num = random.randint(1, 100)
    print("Welcome to Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100.")
    while turns > 0:
        print(f"You have {turns} attempts remaining.")
        guess = int(input("Make a guess: "))

        if guess == num:
            print("You won!")
            return
        elif guess > num:
            print("Too High.")
        else:
            print("Too Low.")

        turns -= 1
        print("Guess Again.")

    print("You've run out of guesses, you lose.")
difficulty = input("Choose a difficulty. Type 'easy' or 'hard': ")
if difficulty == "easy":
    game(10)
elif difficulty == "hard":
    game(5)
else:
    print("Wrong choice!")