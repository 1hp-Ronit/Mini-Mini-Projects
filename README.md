# Mini-Mini-Projects

Seven small Python programs, one file each, all run from the terminal. Exercises, not a library.

| File | What it does |
| --- | --- |
| `Guess_the_number.py` | number guessing with easy (10 chances) and hard (5) modes |
| `Hangman.py` | hangman with a random word pulled from `wonderwords` |
| `Password_generator.py` | builds a password from a chosen number of letters, digits and symbols |
| `Rock, Paper, Scissors.py` | best-of-N against the computer, with ASCII hands |
| `Caesar_Cypher.py` | encode and decode with a shift |
| `Coffee_Machine.py` | vending machine: menu, coin input, change, resource and takings report |
| `miles_to_kms.py` | Tkinter window that converts miles to kilometres as you type |

```bash
python3 Guess_the_number.py
python3 "Rock, Paper, Scissors.py"
```

Only `Hangman.py` needs a package (`pip install wonderwords`); the rest are standard library. `miles_to_kms.py` needs a display.
