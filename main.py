#!/usr/bin/env python3
import os
import random
from wordle_stage import WordleStage
from hangman_stage import HangmanStage
from crossword_stage import CrosswordStage
from word_data import THEMES

class HybridWordGame:
    def __init__(self):
        self.current_stage = 1
        self.theme = None
        self.wordle_word = None
        self.hangman_word = None
        self.completed_stages = []
    
    def clear_screen(self):
        """Clear the console screen"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def choose_theme(self):
        """Let player choose a theme"""
        print("🎮 HYBRID WORD GAME")
        print("=" * 50)
        print("Welcome to the Hybrid Word Game!")
        print("Complete all three stages using words from the same theme.")
        print("\nAvailable themes:")
        
        themes = list(THEMES.keys())
        for i, theme in enumerate(themes, 1):
            print(f"{i}. {theme}")
        
        while True:
            try:
                choice = input(f"\nChoose a theme (1-{len(themes)}): ").strip()
                theme_index = int(choice) - 1
                if 0 <= theme_index < len(themes):
                    self.theme = themes[theme_index]
                    print(f"\n✅ Theme selected: {self.theme}")
                    return
                else:
                    print(f"❌ Please enter a number between 1 and {len(themes)}")
            except ValueError:
                print("❌ Please enter a valid number")
    
    def show_progress(self):
        """Show game progress"""
        print(f"\n📊 PROGRESS - Theme: {self.theme}")
        print("-" * 30)
        stages = [
            "Stage 1: Wordle",
            "Stage 2: Hangman", 
            "Stage 3: Crossword"
        ]
        
        for i, stage in enumerate(stages, 1):
            if i in self.completed_stages:
                print(f"✅ {stage}")
            elif i == self.current_stage:
                print(f"➡️  {stage} (Current)")
            else:
                print(f"🔒 {stage}")
        print("-" * 30)
    
    def play_stage_1(self):
        """Play Wordle stage"""
        self.show_progress()
        
        wordle = WordleStage(self.theme)
        success = wordle.play()
        
        if success:
            self.wordle_word = wordle.get_word()
            self.completed_stages.append(1)
            self.current_stage = 2
            input("\n📖 Remember this word for the final crossword! Press Enter to continue...")
            return True
        else:
            print("\n🔄 You need to complete this stage to continue.")
            retry = input("Try again? (y/n): ").strip().lower()
            return retry == 'y'
    
    def play_stage_2(self):
        """Play Hangman stage"""
        self.show_progress()
        
        hangman = HangmanStage(self.theme, self.wordle_word)
        success = hangman.play()
        
        if success:
            self.hangman_word = hangman.get_word()
            self.completed_stages.append(2)
            self.current_stage = 3
            input("\n📖 Remember this word for the final crossword! Press Enter to continue...")
            return True
        else:
            print("\n🔄 You need to complete this stage to continue.")
            retry = input("Try again? (y/n): ").strip().lower()
            return retry == 'y'
    
    def play_stage_3(self):
        """Play Crossword stage"""
        self.show_progress()
        
        crossword = CrosswordStage(self.wordle_word, self.hangman_word)
        success = crossword.play()
        
        if success:
            self.completed_stages.append(3)
            return True
        else:
            retry = input("\nTry the crossword again? (y/n): ").strip().lower()
            return retry == 'y'
    
    def play(self):
        """Main game loop"""
        self.clear_screen()
        self.choose_theme()
        
        while True:
            self.clear_screen()
            
            if self.current_stage == 1:
                if not self.play_stage_1():
                    break
            elif self.current_stage == 2:
                if not self.play_stage_2():
                    break
            elif self.current_stage == 3:
                if not self.play_stage_3():
                    break
                else:
                    # Game completed successfully
                    input("\nPress Enter to play again or Ctrl+C to exit...")
                    # Reset for new game
                    self.__init__()
                    self.clear_screen()
                    self.choose_theme()

def main():
    """Main function"""
    try:
        game = HybridWordGame()
        game.play()
    except KeyboardInterrupt:
        print("\n\n👋 Thanks for playing! Goodbye!")
    except Exception as e:
        print(f"\n❌ An error occurred: {e}")
        print("Please try running the game again.")

if __name__ == "__main__":
    main()