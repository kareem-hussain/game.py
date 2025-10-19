import random
import time

print("🎯 Welcome to the Number Guessing Game! 🎯")
print("I'm thinking of a number between 1 and 10...")
time.sleep(1)

computer_number = random.randint(1, 10)
guess_num = int(input("💭 Enter your guess: "))

print("Checking your answer...")
time.sleep(1)

if guess_num == computer_number:
    print(f"🎉 You won! Great job!{computer_number}")
else:
    print("❌ You lose! The correct number was:", computer_number)

print("Thanks for playing 😄")
