import random
from word_data import THEMES

class HangmanStage:
    def __init__(self, theme, wordle_word=None):
        self.theme = theme
        self.word = self._select_compatible_word(wordle_word)
        self.guessed_letters = set()
        self.incorrect_guesses = []
        self.max_incorrect = 6
        self.won = False
        
        # Hangman drawing stages
        self.hangman_stages = [
            """
   +---+
   |   |
       |
       |
       |
       |
=========
""",
            """
   +---+
   |   |
   O   |
       |
       |
       |
=========
""",
            """
   +---+
   |   |
   O   |
   |   |
       |
       |
=========
""",
            """
   +---+
   |   |
   O   |
  /|   |
       |
       |
=========
""",
            """
   +---+
   |   |
   O   |
  /|\\  |
       |
       |
=========
""",
            """
   +---+
   |   |
   O   |
  /|\\  |
  /    |
       |
=========
""",
            """
   +---+
   |   |
   O   |
  /|\\  |
  / \\  |
       |
=========
"""
        ]
    
    def _select_compatible_word(self, wordle_word):
        """Select a hangman word that shares at least one letter with the wordle word"""
        available_words = THEMES[self.theme]["hangman_words"]
        
        if wordle_word is None:
            return random.choice(available_words)
        
        # Find words that share at least one letter with the wordle word
        compatible_words = []
        wordle_letters = set(wordle_word.upper())
        
        for word in available_words:
            word_letters = set(word.upper())
            if wordle_letters & word_letters:  # Check for intersection
                compatible_words.append(word)
        
        # If no compatible words found (very unlikely), fall back to any word
        if not compatible_words:
            return random.choice(available_words)
        
        return random.choice(compatible_words)
    
    def display_word(self):
        """Display the word with guessed letters revealed"""
        display = ""
        for letter in self.word:
            if letter.upper() in self.guessed_letters:
                display += letter + " "
            else:
                display += "_ "
        return display.strip()
    
    def display_hangman(self):
        """Display current hangman drawing"""
        stage = min(len(self.incorrect_guesses), len(self.hangman_stages) - 1)
        return self.hangman_stages[stage]
    
    def is_word_complete(self):
        """Check if all letters have been guessed"""
        return all(letter.upper() in self.guessed_letters for letter in self.word)
    
    def play(self):
        """Main game loop for Hangman stage"""
        print(f"\n🎯 STAGE 2: HANGMAN - {self.theme} Theme")
        print("=" * 40)
        print("Guess the word one letter at a time!")
        print(f"Word length: {len(self.word)} letters")
        print("-" * 40)
        
        while len(self.incorrect_guesses) < self.max_incorrect and not self.won:
            # Display current state
            print(self.display_hangman())
            print(f"Word: {self.display_word()}")
            print(f"Incorrect guesses: {', '.join(self.incorrect_guesses) if self.incorrect_guesses else 'None'}")
            print(f"Remaining wrong guesses: {self.max_incorrect - len(self.incorrect_guesses)}")
            
            if self.guessed_letters:
                print(f"All guessed letters: {', '.join(sorted(self.guessed_letters))}")
            
            guess = input("\nGuess a letter: ").strip().upper()
            
            if len(guess) != 1 or not guess.isalpha():
                print("❌ Please enter exactly one letter!")
                continue
                
            if guess in self.guessed_letters:
                print(f"❌ You already guessed '{guess}'!")
                continue
            
            self.guessed_letters.add(guess)
            
            if guess in self.word.upper():
                print(f"✅ Good guess! '{guess}' is in the word!")
                if self.is_word_complete():
                    self.won = True
                    print(f"\n🎉 Congratulations! You found the word: {self.word}")
                    return True
            else:
                self.incorrect_guesses.append(guess)
                print(f"❌ Sorry, '{guess}' is not in the word.")
        
        if not self.won:
            print(self.display_hangman())
            print(f"\n💔 Game Over! The word was: {self.word}")
            return False
    
    def get_word(self):
        """Return the word for use in crossword stage"""
        return self.word if self.won else None