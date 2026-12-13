import random
from util import write_print, write_input

def main():
    number = random.randint(1, 100)
    write_print("Welcome to Guess The Number. ")
    write_print("I am thinking of a number from 1 to 100. \n")

    guesses = 0
    while True:
        valid = False
        while not valid:
            guess = write_input("Enter your guess: ")
            if not guess.isdecimal():
                write_print("That is not a valid guess! ")
            else:
                valid = True
        guesses += 1

        guessed_number = int(guess)
        if guessed_number > number:
            write_print("That is too high! \n")
        elif guessed_number < number:
            write_print("That is too low! \n")
        else:
            write_print("That is correct! \n")
            break

    write_print("Congratulations, you got the number in", guesses, "guesses. ")

if __name__ == "__main__":
    main()
