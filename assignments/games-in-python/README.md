
# 📘 Assignment: Hangman Game

## 🎯 Objective

Build a complete Hangman word-guessing game using Python strings, loops, conditionals, and user input.

## 📝 Tasks

### 🛠️ Set Up the Game

#### Description
Create a Python program that prepares a list of possible words and randomly selects one for the player to guess.

#### Requirements
Completed program should:

- Store at least 5 words in a list.
- Use Python's `random` module to select a word.
- Convert the selected word to lowercase.
- Create a blank display for the word using underscores, with one underscore per letter.
- Track the number of incorrect guesses remaining.

### 🛠️ Implement Letter Guessing

#### Description
Allow the player to enter guesses and update the displayed word when a guess is correct.

#### Requirements
Completed program should:

- Ask the player to enter one letter at a time.
- Display the player's progress in `_ _ _` format.
- Reveal every matching letter after a correct guess.
- Reduce the remaining attempts after an incorrect guess.
- Handle repeated guesses by asking the player to enter a new letter.
- Accept input regardless of letter case.

### 🛠️ Complete the Game Loop

#### Description
Continue the game until the player reveals the word or runs out of attempts.

#### Requirements
Completed program should:

- Use a loop to keep accepting guesses until the game is over.
- Display a win message and the complete word when the player guesses it.
- Display a lose message and the hidden word when attempts run out.
- Stop the game after a win or a loss.
