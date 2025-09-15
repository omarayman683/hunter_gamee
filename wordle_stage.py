import random
from word_data import THEMES

class WordleStage:
    def __init__(self, theme):
        self.theme = theme
        self.word = random.choice(THEMES[theme]["wordle_words"])
        self.max_guesses = 6
        self.guesses = []
        self.won = False
        
    def get_feedback(self, guess):
        """Returns color-coded feedback for a guess"""
        feedback = []
        word_letters = list(self.word)
        guess_letters = list(guess.upper())
        used_positions = set()
        
        # First pass: mark exact matches
        for i in range(len(guess_letters)):
            if guess_letters[i] == word_letters[i]:
                feedback.append(('GREEN', guess_letters[i]))
                used_positions.add(i)
            else:
                feedback.append(('TEMP', guess_letters[i]))
        
        # Second pass: mark yellow (wrong position) and gray (not in word)
        for i in range(len(feedback)):
            if feedback[i][0] == 'TEMP':
                letter = feedback[i][1]
                # Check if letter exists in unused positions
                found_position = None
                for j, word_letter in enumerate(word_letters):
                    if word_letter == letter and j not in used_positions:
                        found_position = j
                        break
                
                if found_position is not None:
                    feedback[i] = ('YELLOW', letter)
                    used_positions.add(found_position)
                else:
                    feedback[i] = ('GRAY', letter)
        
        return feedback
    
    def display_feedback(self, feedback):
        """Display colored feedback for a guess"""
        colors = {
            'GREEN': '\033[42m',   # Green background
            'YELLOW': '\033[43m',  # Yellow background
            'GRAY': '\033[47m',    # White background
            'RESET': '\033[0m'     # Reset color
        }
        
        line = ""
        for color, letter in feedback:
            line += f"{colors[color]} {letter} {colors['RESET']}"
        return line
    
    def play(self):
        """Main game loop for Wordle stage"""
        print(f"\n🎯 STAGE 1: WORDLE - {self.theme} Theme")
        print("=" * 40)
        print("Guess the 5-letter word!")
        print("🟩 Green = Correct letter, correct position")
        print("🟨 Yellow = Letter in word, wrong position")
        print("⬜ Gray = Letter not in word")
        print("-" * 40)
        
        while len(self.guesses) < self.max_guesses and not self.won:
            remaining = self.max_guesses - len(self.guesses)
            print(f"\nGuesses remaining: {remaining}")
            
            # Display previous guesses
            if self.guesses:
                print("\nPrevious guesses:")
                for i, (guess, feedback) in enumerate(self.guesses):
                    print(f"{i+1}. {self.display_feedback(feedback)}")
            
            guess = input("\nEnter your guess (5 letters): ").strip().upper()
            
            if len(guess) != 5 or not guess.isalpha():
                print("❌ Please enter exactly 5 letters!")
                continue
            
            feedback = self.get_feedback(guess)
            self.guesses.append((guess, feedback))
            
            print(f"\nYour guess: {self.display_feedback(feedback)}")
            
            if guess == self.word:
                self.won = True
                print(f"\n🎉 Congratulations! You found the word: {self.word}")
                print(f"You solved it in {len(self.guesses)} guess(es)!")
                return True
        
        if not self.won:
            print(f"\n💔 Game Over! The word was: {self.word}")
            return False
    
    def get_word(self):
        """Return the word for use in crossword stage"""
        return self.word if self.won else None