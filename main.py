import random
import hangman_stages
import word_file
def play_game():
    print("WELCOME TO HANGMAN")
    chosen_word = random.choice(word_file.words)
    display = ["_"] * len(chosen_word)
    lives = 6
    guessed_letters = []
    while True:
        print("\nWord:", " ".join(display))
        if guessed_letters:
            print("Guessed Letters:", ", ".join(guessed_letters))
        guess = input("Guess a letter: ").lower().strip()
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single alphabet letter.")
            continue
        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue
        guessed_letters.append(guess)
        if guess in chosen_word:
            for index in range(len(chosen_word)):
                if chosen_word[index] == guess:
                    display[index] = guess
            print("Correct Guess!")
        else:
            lives -= 1
            print("Wrong Guess!")
            print(f"Lives Left: {lives}")        
        print(hangman_stages.stages[6 - lives])
        if "_" not in display:
            print("Congratulations! You guessed the word.\n")
            print("Word:", chosen_word)
            break
        if lives == 0:
            print(" Game Over!\n")
            print("The correct word was:", chosen_word)
            break
def main():
    while True:
        play_game()
        choice = input("\nPlay again? (y/n): ").lower().strip()
        if choice != "y":
            print("\nThanks for playing Hangman!")
            break
if __name__ == "__main__":
    main()
