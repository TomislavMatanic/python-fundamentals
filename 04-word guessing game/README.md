# Word Guessing Game in Python

A classic command-line interface (CLI) word guessing game built in Python. This project demonstrates core programming concepts including random selection, `while`/`for` loops, conditional statements, and string manipulation.

## How It Works

The program randomly selects a secret word from a predefined list and masks its letters using underscores (`_`). The player guesses one character at a time to uncover the hidden word before running out of attempts.

## Features & Logic

* **Random Word Selection:** Picks a word at random from a built-in list using Python's `random` module.
* **Hidden Word Display:** Tracks guessed letters and dynamically displays the current progress (e.g., `p _ t h _ n`).
* **Attempt Tracking:** Correct guesses reveal all matching positions of that letter in the word, while incorrect guesses deduct from the player's remaining chances.
* **Win/Loss Conditions:** The loop continues until either all characters in the word are revealed (Win) or the remaining attempts drop to zero (Loss).

