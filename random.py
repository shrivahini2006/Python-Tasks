import random
random_number = random.randint(1, 100)
total_chances = 10

print("Guess the number between 1 and 100")

for attempt in range(1, total_chances + 1):
    guessed_number = int(input(f"Attempt {attempt}: Enter your number: "))

    if guessed_number == random_number:
        print("You guessed it correctly!")
        break
    elif guessed_number > random_number:
        print("Think smaller number")
    else:
        print("Think bigger number")

    if attempt == total_chances:
        print("\n Out of chances! The correct number was:", random_number)
