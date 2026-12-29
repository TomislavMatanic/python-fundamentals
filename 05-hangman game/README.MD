# Hangman Game in Python

A classic command-line interface (CLI) implementation of **Hangman** in Python. Inspired by the traditional word-guessing game that dates back to Victorian times, the player tries to uncover a secret word one letter at a time before running out of chances.

## How It Works

The program picks a secret word from a predefined list and displays blanks (`_`) for each letter. On each turn, the player enters a letter:
* **Correct guess:** Reveals the letter in all matching positions.
* **Incorrect guess:** Records the wrong attempt and renders the next stage of the Hangman drawing.

