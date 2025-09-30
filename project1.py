import random

# Predefined list of 5 words
word_list = ["apple", "tiger", "chair", "plane", "house"]

# Choose a random word from the list
word_to_guess = random.choice(word_list)
guessed_letters = []  # Stores the letters guessed by the player
attempts_left = 6

# Create a display version of the word using underscores
display_word = ["_" for _ in word_to_guess]

print("🎉 Welcome to Hangman!")
print("Guess the word, one letter at a time.")
print("You have 6 incorrect guesses.\n")

# Game loop
while attempts_left > 0 and "_" in display_word:
    print("Word:", " ".join(display_word))
    print(f"Incorrect guesses left: {attempts_left}")
    guess = input("Enter a letter: ").lower()

    if not guess.isalpha() or len(guess) != 1:
        print("⚠️ Please enter a single letter.\n")
        continue

    if guess in guessed_letters:
        print("❗ You already guessed that letter.\n")
        continue

    guessed_letters.append(guess)

    if guess in word_to_guess:
        print("✅ Good guess!\n")
        # Reveal the guessed letter in display_word
        for idx, letter in enumerate(word_to_guess):
            if letter == guess:
                display_word[idx] = guess
    else:
        print("❌ Wrong guess.\n")
        attempts_left -= 1

# End of game messages
if "_" not in display_word:
    print("🎊 Congratulations! You guessed the word:", word_to_guess)
else:
    print("💀 Game over! The word was:", word_to_guess)
