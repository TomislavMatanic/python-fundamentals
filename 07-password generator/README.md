# Password Generator (CLI)

A lightweight command-line password generator written in Python that builds customizable, cryptographically secure passwords.

## Features

- **Custom Length:** Choose any password length (minimum 4 characters).
- **Character Controls:** Toggle uppercase letters, lowercase letters, digits, and symbols on or off.
- **Guaranteed Variety:** Ensures at least one character from every selected category appears in the final password.
- **Input Validation:** Handles invalid numbers, lengths that are too short, and empty character selections gracefully.
- **Secure Randomness:** Uses Python's built-in `secrets` module rather than standard pseudo-random generators.
