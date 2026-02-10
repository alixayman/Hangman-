# 🕹️ Hangman Game (Python)

A fully featured **terminal-based Hangman game** written in Python.
Includes multiple difficulties, categories, score tracking, hint support, and smart word management to avoid repetition.

---

## ✨ Features

* 🎯 **Three difficulty levels**

  * Easy
  * Medium
  * Hard

* 📂 **Multiple categories per difficulty**

  * Animals, Food, Nature, Objects, Places, Technology, People, Society

* 🔁 **No repeated words**

  * Words are tracked per **difficulty + category** and never reused in the same session.

* 💡 **Hint system**

  * One hint per round (`#`) reveals a random unrevealed letter.

* 📊 **Score tracking**

  * Total games played
  * Wins and losses

* 🎨 **ASCII Hangman art**

  * Visual feedback for incorrect guesses.

* 🧼 **Clean, Pythonic code**

  * Follows PEP 8 naming conventions
  * Refactored to avoid duplication

---



## ▶️ Getting Started

### Requirements

* Python **3.10 or higher**
  (`match-case` is used)

### Run the Game

```bash
python main.py
```

Make sure `main.py` and `words.py` are in the same directory.

---

## 🎮 How to Play

1. Select a **difficulty**:

   * `[1] Easy`
   * `[2] Medium`
   * `[3] Hard`

2. Choose a **category** for that difficulty.

3. Guess letters:

   * Enter **one letter at a time**
   * Press `#` once per round to reveal a hint letter

4. You have **6 incorrect attempts** before losing the round.

5. After each round, choose whether to play again.

---

## 🧠 Game Rules

* Only single alphabetical characters are accepted.
* Duplicate guesses are rejected.
* Each round allows **only one hint**.
* When all words in a category are used, you must choose another category.
* Words never repeat within the same session for the same category and difficulty.

---

## 🏗️ Design Highlights

* **Dictionary-driven menus**
  Easy to extend with new categories or difficulties.

* **Efficient word tracking**
  `set` usage guarantees fast lookup and no duplicates.

* **Safe word handling**
  Lists are copied to prevent accidental modification of source data.

* **Modular structure**
  Each responsibility is handled by a dedicated function.

---


## 📸 Preview

```
*********
 o
/|\
/ \
*********
Category: Animals | Difficulty: Hard
_ _ _ _ _ _ _ _ _
Remaining attempts: 1
```

---


