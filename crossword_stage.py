class CrosswordStage:
    def __init__(self, word1, word2):
        self.word1 = word1.upper()
        self.word2 = word2.upper()
        self.common_letter = None
        self.word1_pos = -1
        self.word2_pos = -1
        self.grid = []
        self.solved = False
        
        # Find the first common letter
        self.find_common_letter()
        if self.common_letter:
            self.create_grid()
    
    def find_common_letter(self):
        """Find the first common letter between the two words"""
        for i, letter1 in enumerate(self.word1):
            for j, letter2 in enumerate(self.word2):
                if letter1 == letter2:
                    self.common_letter = letter1
                    self.word1_pos = i
                    self.word2_pos = j
                    return
    
    def create_grid(self):
        """Create the crossword grid"""
        # Calculate grid dimensions
        height = len(self.word2)
        width = len(self.word1)
        
        # Initialize empty grid
        self.grid = [[' ' for _ in range(width)] for _ in range(height)]
        
        # Place word1 horizontally at the intersection row
        intersection_row = self.word2_pos
        for i, letter in enumerate(self.word1):
            self.grid[intersection_row][i] = letter
        
        # Place word2 vertically at the intersection column
        intersection_col = self.word1_pos
        for i, letter in enumerate(self.word2):
            self.grid[i][intersection_col] = letter
    
    def display_empty_grid(self):
        """Display the empty grid for the player to fill"""
        if not self.common_letter:
            return "No common letter found between the words!"
        
        height = len(self.word2)
        width = len(self.word1)
        
        print(f"\nCrossword Grid ({width} x {height}):")
        print("Fill in the grid with the words from the previous stages!")
        print(f"Horizontal word ({len(self.word1)} letters): From stages 1")
        print(f"Vertical word ({len(self.word2)} letters): From stage 2")
        print(f"They intersect at the letter '{self.common_letter}'")
        print()
        
        # Display grid with coordinates
        print("   ", end="")
        for j in range(width):
            print(f" {j+1} ", end="")
        print()
        
        for i in range(height):
            print(f" {chr(65+i)} ", end="")
            for j in range(width):
                if (i == self.word2_pos and j < len(self.word1)) or (j == self.word1_pos and i < len(self.word2)):
                    print(f"[_]", end="")
                else:
                    print("   ", end="")
            print()
    
    def display_solution(self):
        """Display the completed grid"""
        if not self.common_letter:
            return "No common letter found between the words!"
        
        height = len(self.word2)
        width = len(self.word1)
        
        print(f"\nSolution:")
        print("   ", end="")
        for j in range(width):
            print(f" {j+1} ", end="")
        print()
        
        for i in range(height):
            print(f" {chr(65+i)} ", end="")
            for j in range(width):
                if (i == self.word2_pos and j < len(self.word1)) or (j == self.word1_pos and i < len(self.word2)):
                    print(f"[{self.grid[i][j]}]", end="")
                else:
                    print("   ", end="")
            print()
    
    def get_user_input(self, word_num, word_length):
        """Get user input for a word"""
        while True:
            word = input(f"Enter word {word_num} ({word_length} letters): ").strip().upper()
            if len(word) == word_length and word.isalpha():
                return word
            print(f"❌ Please enter exactly {word_length} letters!")
    
    def play(self):
        """Main game loop for crossword stage"""
        if not self.common_letter:
            print("\n❌ Cannot create crossword - no common letters found!")
            return False
        
        print(f"\n🎯 STAGE 3: CROSSWORD PUZZLE")
        print("=" * 40)
        print("Create a crossword using the words from the previous stages!")
        print(f"The words intersect at the letter '{self.common_letter}'")
        
        self.display_empty_grid()
        
        print(f"\nNow enter the words you discovered:")
        
        # Get user input for both words
        user_word1 = self.get_user_input(1, len(self.word1))
        user_word2 = self.get_user_input(2, len(self.word2))
        
        # Check if the words are correct
        if user_word1 == self.word1 and user_word2 == self.word2:
            self.solved = True
            print(f"\n🎉 Perfect! You've completed the crossword!")
            self.display_solution()
            print(f"\n🏆 CONGRATULATIONS! You've completed all three stages!")
            return True
        else:
            print(f"\n❌ Not quite right. Let me show you the correct solution:")
            self.display_solution()
            print(f"The correct words were:")
            print(f"Horizontal: {self.word1}")
            print(f"Vertical: {self.word2}")
            return False