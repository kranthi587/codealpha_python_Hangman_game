import random

WORDS = ["python", "banana", "laptop", "orange", "planet"]
MAX_WRONG = 6


def get_display_word(secret_word, guessed_letters):
    return " ".join([ch if ch in guessed_letters else "_" for ch in secret_word])


def hangman():
    secret_word = random.choice(WORDS)
    guessed_letters = set()
    wrong_guesses = 0

    print("Welcome to Hangman!")
    print("You have 6 incorrect guesses.\n")

    while True:
        display = get_display_word(secret_word, guessed_letters)
        print("Word:", display)
        print("Wrong guesses left:", MAX_WRONG - wrong_guesses)
        print()

        if "_" not in display:
            print("You won! The word was:", secret_word)
            break

        if wrong_guesses >= MAX_WRONG:
            print("You lost! The word was:", secret_word)
            break

        guess = input("Enter a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.\n")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter.\n")
            continue

        guessed_letters.add(guess)

        if guess in secret_word:
            print("Correct!\n")
        else:
            wrong_guesses += 1
            print("Wrong!\n")


hangman()
