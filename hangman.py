import random


# The game randomly chooses one word from this list.
WORDS = [
    "python",
    "hangman",
    "console",
    "challenge",
    "computer",
    "keyboard",
    "function",
    "variable",
]

# Each item below is a picture of the hangman.
# We show a later picture every time the player makes a wrong guess.
HANGMAN_STAGES = [
    r"""
      =====
      |   |
          |
          |
          |
          |
    =========
    """,
    r"""
      =====
      |   |
      O   |
          |
          |
          |
    =========
    """,
    r"""
      =====
      |   |
      O   |
      |   |
          |
          |
    =========
    """,
    r"""
      =====
      |   |
      O   |
     /|   |
          |
          |
    =========
    """,
    r"""
      =====
      |   |
      O   |
     /|\  |
          |
          |
    =========
    """,
    r"""
      =====
      |   |
      O   |
     /|\  |
     /    |
          |
    =========
    """,
    r"""
      =====
      |   |
      O   |
     /|\  |
     / \  |
          |
    =========
    """,
]


def mask_word(secret_word, guessed_letters):
    """Return the secret word with unguessed letters hidden."""
    # The loop checks each letter in the secret word.
    # A guessed letter is shown; every other letter is hidden.
    return " ".join(
        letter if letter in guessed_letters else "_"
        for letter in secret_word
    )


def get_guess(guessed_letters):
    """Prompt until the player enters a new, single alphabetic letter."""
    while True:
        # Ask the player to type a letter.
        # strip() removes spaces, and lower() makes uppercase letters lowercase.
        guess = input("Enter a letter: ").strip().lower()

        # Stop the player from entering a word, number, or symbol.
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter one alphabetic letter.")
        # The set of guessed letters helps us reject duplicate guesses.
        elif guess in guessed_letters:
            print(f"You already guessed '{guess}'. Try a different letter.")
        else:
            return guess


def play_game():
    # Choose a secret word and create an empty set for previous guesses.
    secret_word = random.choice(WORDS)
    guessed_letters = set()
    incorrect_guesses = 0
    max_mistakes = 6

    print("Hangman Word Guessing Game")
    print(mask_word(secret_word, guessed_letters))

    # Keep asking for guesses until the player reaches six mistakes.
    while incorrect_guesses < max_mistakes:
        guess = get_guess(guessed_letters)
        # Remember this guess so the player cannot use it again.
        guessed_letters.add(guess)

        # A wrong guess adds one mistake and moves to the next picture.
        if guess not in secret_word:
            incorrect_guesses += 1

        # Show the current picture, word progress, and mistake count.
        print(HANGMAN_STAGES[incorrect_guesses])
        print(f"Word: {mask_word(secret_word, guessed_letters)}")
        print(f"Guessed letters: {', '.join(sorted(guessed_letters))}")
        print(f"Mistakes: {incorrect_guesses}/{max_mistakes}")

        # The player wins when every letter in the secret word was guessed.
        if all(letter in guessed_letters for letter in secret_word):
            print(f"\nCongratulations! You guessed the word: {secret_word}")
            return

    # This part runs only after the player used all six mistakes.
    print(f"\nGame over! The word was: {secret_word}")


# This block starts the game when hangman.py is run directly.
if __name__ == "__main__":
    play_game()
