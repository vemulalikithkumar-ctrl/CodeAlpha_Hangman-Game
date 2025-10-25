import random

# Predefined list of 5 words
word_list = ["python", "computer", "science", "hangman", "program"]

# Randomly choose one word
word_to_guess = random.choice(word_list)
guessed_letters = []  # stores guessed letters
tries = 6  # number of allowed incorrect guesses

print("🎯 Welcome to Hangman!")
print("Guess the word, one letter at a time.")
print("_ " * len(word_to_guess))

# Game loop
while tries > 0:
    guess = input("\nEnter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("❌ Please enter a single letter.")
        continue

    # Check if already guessed
    if guess in guessed_letters:
        print("⚠️ You already guessed that letter.")
        continue

    # Add guess to list
    guessed_letters.append(guess)

    # Check if guess is correct
    if guess in word_to_guess:
        print("✅ Good guess!")
    else:
        tries -= 1
        print(f"❌ Wrong guess! Tries left: {tries}")

    # Display current progress
    display_word = ""
    for letter in word_to_guess:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "
    print("\nWord:", display_word.strip())

    # Check win condition
    if "_" not in display_word:
        print("\n🎉 Congratulations! You guessed the word:", word_to_guess)
        break
else:
    print("\n💀 Out of tries! The word was:", word_to_guess)
P