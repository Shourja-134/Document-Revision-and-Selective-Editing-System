# Number Guessing Game

A simple command-line Number Guessing Game written in Python. The computer randomly selects a number between 1 and 100, and the player has 5 attempts to guess it correctly.

## Features

- Generates a random target integer between `1` and `100`.
- Limits the player to **5 valid attempts**.
- **Input Validation:**
  - Catches non-integer inputs (`ValueError`) and prompts the user again without using an attempt.
  - Checks that guesses are within the `1–100` range without using an attempt for out-of-range numbers.
- Provides instant feedback after each guess (`Too Low!` or `Too High!`).
- Displays a win message with the guessed number or a lose message revealing the secret number.

## How to Run

### Prerequisites
- Python 3.x installed on your system.

### Steps
1. Save the game code in a file named `number_guessing_game.py`.
2. Open your terminal or command prompt and navigate to the folder containing the file.
3. Run the script using:
   ```bash
   python number_guessing_game.py

   ## Flowchart

![Number Guessing Game Flowchart](Flowchart_Number_Guessing.png)
