import random
import sys

def load_words():
    """
    Load a list of words to choose from.
    For now, it's hardcoded, but you could load from a file or API.
    """
    return [
        "python", "hangman", "challenge", "programming",
        "openai", "development", "artificial", "intelligence",
        "machine", "learning", "data", "science", "function",
        "variable", "iteration", "condition", "algorithm"
    ]

def choose_word(word_list):
    """
    Select a random word from the word list.
    """
    return random.choice(word_list).lower()

def display_hangman(tries_left):
    """
    Return the hangman ASCII art based on the number of tries left.
    There are 7 states (0 to 6).
    """
    stages = [
        # final state: head, torso, both arms, both legs
        """
           --------
           |      |
           |      O
           |     \\|/
           |      |
           |     / \\
          ---
        """,
        # head, torso, both arms, one leg
        """
           --------
           |      |
           |      O
           |     \\|/
           |      |
           |     / 
          ---
        """,
        # head, torso, both arms
        """
           --------
           |      |
           |      O
           |     \\|/
           |      |
           |      
          ---
        """,
        # head, torso, one arm
        """
           --------
           |      |
           |      O
           |     \\|
           |      |
           |     
          ---
        """,
        # head and torso
        """
           --------
           |      |
           |      O
           |      |
           |      |
           |     
          ---
        """,
        # head only
        """
           --------
           |      |
           |      O
           |    
           |      
           |     
          ---
        """,
        # initial empty state
        """
           --------
           |      |
           |      
           |    
           |      
           |     
          ---
        """
    ]
    return stages[6 - tries_left]

def print_current_state(word, guessed_letters):
    """
    Prints the current state of the word with guessed letters revealed.
    """
    display_word = [letter if letter in guessed_letters else '_' for letter in word]
    print("Word: " + ' '.join(display_word))

def get_valid_guess(guessed_letters):
    """
    Prompt the player for a valid guess: one letter, alphabetic, not guessed before.
    """
    while True:
        guess = input("Please guess a letter: ").lower().strip()
        if len(guess) != 1:
            print("Error: Please enter exactly one letter.")
        elif not guess.isalpha():
            print("Error: Please enter a letter (a-z).")
        elif guess in guessed_letters:
            print(f"You already guessed '{guess}'. Try a different letter.")
        else:
            return guess

def select_difficulty():
    """
    Ask the player to select a difficulty level.
    Returns the number of tries allowed.
    """
    difficulties = {
        'easy': 10,
        'medium': 7,
        'hard': 5
    }
    print("Select difficulty level: Easy / Medium / Hard")
    while True:
        choice = input("Enter difficulty: ").lower().strip()
        if choice in difficulties:
            return difficulties[choice]
        else:
            print("Invalid choice. Please enter Easy, Medium, or Hard.")

def play_game():
    print("Welcome to Hangman!")
    word_list = load_words()
    tries = select_difficulty()
    word = choose_word(word_list)
    word_letters = set(word)  # letters in the word to guess
    guessed_letters = set()   # letters the player has guessed
    
    print(f"\nThe word has {len(word)} letters.")
    print(display_hangman(tries))
    print_current_state(word, guessed_letters)

    while tries > 0 and len(word_letters) > 0:
        print(f"\nTries left: {tries}")
        print("Guessed letters:", ' '.join(sorted(guessed_letters)) if guessed_letters else "None")
        
        guess = get_valid_guess(guessed_letters)
        guessed_letters.add(guess)
        
        if guess in word_letters:
            word_letters.remove(guess)
            print(f"Good job! '{guess}' is in the word.")
        else:
            tries -= 1
            print(f"Sorry, '{guess}' is NOT in the word.")
        
        print(display_hangman(tries))
        print_current_state(word, guessed_letters)

    if len(word_letters) == 0:
        print(f"\nCongratulations! You guessed the word: '{word}'!")
    else:
        print(f"\nGame Over! The word was: '{word}'. Better luck next time!")

def main():
    """
    Main program loop, allows replaying.
    """
    while True:
        play_game()
        again = input("\nDo you want to play again? (y/n): ").lower().strip()
        if again != 'y':
            print("Thanks for playing Hangman! Goodbye!")
            sys.exit()

if __name__ == "__main__":
    main()
