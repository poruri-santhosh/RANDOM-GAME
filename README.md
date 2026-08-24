# 🎯 Guess the Number Game

A simple **Python console game** where the computer randomly chooses a number between **1 and 100**, and the player tries to guess it.

The program gives hints after every guess and counts the number of attempts taken to find the correct number.

## 🚀 Features

* 🎲 Randomly generates a number between 1 and 100
* ⌨️ Accepts user guesses from the console
* 📈 Displays **"Too low!"** when the guess is smaller
* 📉 Displays **"Too high!"** when the guess is larger
* 🎉 Displays a success message when the correct number is guessed
* 🔢 Counts the number of attempts
* ❌ Handles invalid inputs using `try-except`

## 🛠️ Technologies Used

* **Python**
* `random` module
* `while` loop
* `if-elif-else`
* `try-except`
* User input handling

## 📂 Project Structure

```text
guess-number-game/
│
├── guess_number.py
└── README.md
```

## ▶️ How to Run

### 1. Clone the repository

```bash
git clone https://github.com/your-username/guess-number-game.git
```

### 2. Navigate to the project folder

```bash
cd guess-number-game
```

### 3. Run the Python program

```bash
python guess_number.py
```

## 🎮 How to Play

1. Start the program.
2. The computer randomly selects a number between **1 and 100**.
3. Enter your guess.
4. The game provides a hint:

   * 📈 **Too low!** → Try a larger number.
   * 📉 **Too high!** → Try a smaller number.
5. Continue guessing until you find the number.
6. The game displays the total number of attempts.

### Example

```text
🎯 GUESS THE NUMBER GAME
I'm thinking of a number between 1 and 100!

Enter your guess: 50
📈 Too low!

Enter your guess: 75
📉 Too high!

Enter your guess: 63
🎉 Correct! You won in 3 attempts!
```

## 🧠 Concepts Practiced

This project is useful for beginners learning Python because it demonstrates:

* Variables
* Random number generation
* User input
* Type conversion
* Infinite `while` loops
* Conditional statements
* Exception handling
* Counters
* `break` statements

## 🔮 Future Improvements

Possible features that can be added later:

* Add difficulty levels
* Limit the number of attempts
* Add a scoring system
* Add replay functionality
* Provide different number ranges
* Create a GUI version using Tkinter
* Store high scores

## 👨‍💻 Author

**Poruri Jayakara Santhosh Vardhan**

---

⭐ If you enjoyed this beginner Python project, consider giving the repository a star!
