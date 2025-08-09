import random

HANGMAN_PICS = [
    """
     +---+
     |   |
         |
         |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
         |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
     |   |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|   |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    /    |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    / \\  |
         |
    =========
    """
]

words = ["suburb", "anvil", "fruit", "planet", "house"]

word = random.choice(words)
guessed_letters = []
attempts_left = 6

display_word = ["_" for _ in word]

print("Welcome to Hangman!")
print(HANGMAN_PICS[0])
print("Guess the word:", " ".join(display_word))

while attempts_left > 0 and "_" in display_word:
    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single alphabet letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("Good guess!")
        for i, letter in enumerate(word):
            if letter == guess:
                display_word[i] = guess
    else:
        attempts_left -= 1
        print(f"Wrong guess! Attempts left: {attempts_left}")

    print(HANGMAN_PICS[6 - attempts_left])
    print("Current word:", " ".join(display_word))

if "_" not in display_word:
    print("Congratulations! You guessed the word:", word)
else:
    print("Out of attempts! The word was:", word)
