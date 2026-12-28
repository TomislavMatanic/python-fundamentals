# Number Guessing Game in Python

A simple command-line interface (CLI) game written in Python where the player tries to guess a randomly generated number between 1 and 100 within a limited number of attempts.

## Game Rules

* **Range:** The computer selects a random integer between **1 and 100**.
* **Attempts:** You have a maximum of **7 valid attempts** to find the correct number.
* **Hints:** 
  * If your guess is lower than the secret number, the program displays **"Too Low"**.
  * If your guess is higher than the secret number, the program displays **"Too High"**.
* **Input Validation:** Entering non-numeric values or numbers outside the 1–100 range will prompt an error message and **will not** count against your remaining attempts.
* **Winning & Losing:** You win immediately upon guessing the exact number. If all 7 attempts are used without a correct guess, the game ends and reveals the secret number.

