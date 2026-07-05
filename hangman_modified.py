import random


# Create a list of words that the game can choose from.
WORDS = ["python", "coding", "tiger", "planet", "rocket"]

# Store all Hangman stages as ASCII art strings.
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
""",
]


def display_hangman(incorrect_guesses):
    """Print the current hangman drawing based on wrong guesses."""
    stage = min(incorrect_guesses, len(HANGMAN_PICS) - 1)
    print("Hangman Status")
    print(HANGMAN_PICS[stage])


def display_word(secret_word, guessed_letters):
    """Show the word with guessed letters revealed and blanks for others."""
    displayed_word = []
    for letter in secret_word:
        if letter in guessed_letters:
            displayed_word.append(letter)
        else:
            displayed_word.append("_")
    return " ".join(displayed_word)


def format_guessed_letters(guessed_letters):
    """Return a neat string for the guessed letters list."""
    if not guessed_letters:
        return "None"
    return ", ".join(guessed_letters)


def get_guess(guessed_letters):
    """Ask the player for a valid single-letter guess."""
    while True:
        guess = input("Guess a letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter only ONE alphabet letter.")
            return None

        if guess in guessed_letters:
            print("You already guessed that letter!")
            return None

        return guess


def play_game():
    """Run one full game of Hangman."""
    secret_word = random.choice(WORDS)
    guessed_letters = []
    incorrect_guesses = 0
    lives_remaining = 6

    print("==================================================")
    print("                HANGMAN GAME")
    print("==================================================")
    print()

    while lives_remaining > 0:
        current_display = display_word(secret_word, guessed_letters)
        if "_" not in current_display:
            break

        display_hangman(incorrect_guesses)
        print("Word:")
        print(current_display)
        print()
        print(f"Lives Remaining:\n{lives_remaining}")
        print(f"Guessed Letters:\n{format_guessed_letters(guessed_letters)}")
        print("-----------------------------------")

        guess = get_guess(guessed_letters)
        if guess is None:
            print()
            continue

        guessed_letters.append(guess)

        if guess in secret_word:
            print("✓ Correct guess!")
        else:
            incorrect_guesses += 1
            lives_remaining -= 1
            print("✗ Incorrect! One life lost.")

        print()

    if "_" not in display_word(secret_word, guessed_letters):
        print("🎉 Congratulations!")
        print(f"You guessed the word: {secret_word}")
    else:
        display_hangman(incorrect_guesses)
        print("💀 Game Over!")
        print(f"The correct word was: {secret_word}")


def main():
    """Start the game and offer replay after each round."""
    while True:
        play_game()
        print()

        while True:
            replay = input("Would you like to play again? (Y/N): ").strip().upper()
            if replay in {"Y", "N"}:
                break
            print("Please enter Y or N.")

        if replay == "N":
            print("==================================================")
            print("Thanks for playing Hangman!")
            print("==================================================")
            break


if __name__ == "__main__":
    main()
