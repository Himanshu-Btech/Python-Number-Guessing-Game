import random

print("--- Guess What's my number ---")

while True:
    print("\nChoose Difficulty For Game\n")
    print("1. Easy (1-10)")
    print("2. Medium (1-50)")
    print("3. Hard (1-100)\n")
    choice = int(input("Enter you choice: "))

    if choice == 1:
        limit = 10
    elif choice == 2:
        limit = 50
    else:
        limit = 100

    num = random.randint(1,limit)

    while True:
        guess = int(input("\nGuess the number: "))

        if guess == num:
            print("\n\n*** Congratulation 🎉 You Won ***")
            break
        elif guess > num:
            print("Decrease Your Number")
        else:
            print("Increase Your Number")
    
    print("\nWanna play again !(Yes/No)")
    play = input("Enter :")
    if play!= "Yes":
        break