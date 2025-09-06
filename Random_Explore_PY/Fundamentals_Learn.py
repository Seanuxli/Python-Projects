# 🏝 Treasure Hunt Game
# Learn Python fundamentals while playing

print("Welcome to Treasure Hunt!")
print("Your goal: Find the treasure without getting caught!")

# 1️⃣ VARIABLES
health = 3       # Player starts with 3 lives
treasure_found = False

# 2️⃣ LOOP - Keep playing until you find treasure or lose all lives
while health > 0 and not treasure_found:
    try:
        # 3️⃣ INPUT - Ask the player where to go
        print("\nYou are in the jungle. You can go:")
        print("1. Left towards the river")
        print("2. Right into the cave")
        print("3. Straight ahead to the mountains")

        choice = int(input("Choose 1, 2, or 3: "))

        # 4️⃣ CONDITIONS - What happens next depends on your choice
        if choice == 1:
            print("🐍 Oh no! A snake bit you. You lose 1 health.")
            health -= 1
        elif choice == 2:
            print("💎 You found the treasure in the cave! You win!")
            treasure_found = True
        elif choice == 3:
            print("🐅 A tiger chased you! You lose 2 health.")
            health -= 2
        else:
            print("❓ That path doesn't exist. Try again.")

        # 5️⃣ SHOW CURRENT STATUS
        print(f"Your health: {health}")

    # 6️⃣ EXCEPTION - Handle wrong input
    except ValueError:
        print("⚠ Please type a number (1, 2, or 3).")

# 7️⃣ GAME END
if treasure_found:
    print("🎉 Congratulations, you survived and found the treasure!")
else:
    print("💀 You ran out of health. Game over!")