# Hangman Deluxe 🎮

A modern desktop Hangman game built with Python and Tkinter featuring multiple categories, difficulty levels, achievements, leaderboards, save/resume functionality, themes, timers, and score tracking.

---

## Features

### 🎯 Gameplay

* Classic Hangman word guessing game
* Multiple categories:

  * Technology
  * Animals
  * Sports
  * Countries
* Difficulty levels:

  * Easy
  * Medium
  * Hard
* Real-time score system
* Hint system with penalties
* Visual Hangman progress display

### ⏱ Timer System

* Adjustable game timer (30–120 seconds)
* Countdown timer during gameplay
* Automatic loss when time runs out

### 💾 Save & Resume

* Save game progress at any time
* Resume previously saved games
* Automatic save file detection

### 🏆 Leaderboard

* Top scores tracking
* Win/loss records
* Category and difficulty information
* Date and time history

### 🎖 Achievements

Unlock achievements such as:

* First Win
* 3-Game Win Streak
* Perfect Game
* No-Hint Victory
* Fast Completion

### 📊 Statistics

* Games Played
* Wins
* Losses
* Win Rate
* Best Score
* Current Streak
* Total Score

### 🎨 Themes

* Dark Mode
* Light Mode

### 🔊 Sound Effects

* Correct guess sound
* Incorrect guess sound
* Optional sound toggle

---

## Screenshots

Add screenshots here after uploading them.

```text
screenshots/
├── start_screen.png
├── gameplay.png
├── leaderboard.png
└── achievements.png
```

Example:

```markdown
![Start Screen](screenshots/start_screen.png)
![Gameplay](screenshots/gameplay.png)
```

---

## Requirements

* Python 3.8+
* Tkinter (usually included with Python)

### Windows Sound Support

The game uses the built-in `winsound` module for sound effects on Windows.

On non-Windows systems, the game will run normally without sound effects.

---

## Installation

### Clone the Repository

```bash
git clone https://github.com/your-username/hangman-deluxe.git
cd hangman-deluxe
```

### Run the Game

```bash
python hangman.py
```

---

## Project Structure

```text
hangman-deluxe/
│
├── hangman.py
├── README.md
```

---

## How to Play

1. Launch the game.
2. Enter your player name.
3. Select:

   * Category
   * Difficulty
   * Theme
   * Timer duration
4. Click **Play**.
5. Guess letters one at a time.
6. Use hints if needed.
7. Avoid too many incorrect guesses before the Hangman is completed.
8. Win by revealing the entire word.

---

## Scoring System

| Action          | Score |
| --------------- | ----- |
| Correct Guess   | +10   |
| Incorrect Guess | -5    |
| Use Hint        | -2    |
| Win Bonus       | +50   |

---

## Save System

The game stores player data in JSON files:

* `leaderboard.json`
* `savegame.json`
* `settings.json`
* `achievements.json`
* `stats.json`

These files are automatically created inside the `data/` directory.

---

## Future Improvements

* On-screen A–Z keyboard
* Multiplayer mode
* Daily challenges
* More word categories
* SQLite database support
* Animated graphics
* Online leaderboard
* Custom word packs

---

## Contributing

Contributions are welcome.

1. Fork the repository.
2. Create a feature branch.

```bash
git checkout -b feature/new-feature
```

3. Commit your changes.

```bash
git commit -m "Add new feature"
```

4. Push to GitHub.

```bash
git push origin feature/new-feature
```

5. Open a Pull Request.

---

## License

This project is licensed under the MIT License.

---

## Author
pavish
Developed with Python and Tkinter.
