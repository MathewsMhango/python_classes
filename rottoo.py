import random

print("welcome to the lottery world\n")

game = input("Do you want to play a game? (yes/no):\n")

if game == "yes":
    print("It's a lottery game!\nAll you have to do is predict the numbers.\nIt's only 4 numbers (between 1 and 10)\n")

    while True:
        ready = input("Are you ready?\n")

        if ready == "no":
            print("Maybe next time!")
            break

        elif ready == "yes":
            # --- Collect user inputs ---
            user_numbers = []
            for i in range(1, 5):
                while True:
                    try:
                        num = int(input(f"Input your number {i}: "))
                        if 1 <= num <= 10:
                            user_numbers.append(num)
                            break
                        else:
                            print("Please enter a number between 1 and 10.")
                    except ValueError:
                        print("Invalid input. Please enter a whole number.")

            # --- Generate random lottery numbers ---
            lottery_numbers = [random.randint(1, 10) for _ in range(4)]

            print(f"\nYour numbers:    {user_numbers}")
            print(f"Lottery numbers: {lottery_numbers}")

            # --- Compare without caring about position ---
            matched_numbers = set(user_numbers) & set(lottery_numbers)
            matches = len(matched_numbers)

            if matched_numbers:
                print(f"\n✅ Matched numbers: {matched_numbers}")
            
            if matches == 4:
                print("🎉 JACKPOT! All 4 numbers match! You win the grand prize!")
            elif matches == 3:
                print(f"🥈 Great job! {matches}/4 numbers match! You win second prize!")
            elif matches == 2:
                print(f"🥉 Not bad! {matches}/4 numbers match! You win a small prize!")
            elif matches == 1:
                print(f"😕 Only {matches}/4 numbers match. Better luck next time!")
            else:
                print("❌ No matches. Better luck next time!")

            # --- Play again? ---
            again = input("\nDo you want to play again? (yes/no):\n")
            if again != "yes":
                print("Thanks for playing. Goodbye!")
                break

elif game == "no":
    print("Maybe next time. Goodbye!")
else:
    print("Invalid input. Please type 'yes' or 'no'.")