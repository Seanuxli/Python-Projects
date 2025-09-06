numbers = list(map(int, input("Enter numbers separated by space: ").split()))

while True:
    choice = input("Sort order? Type 'high' for High to Low or 'low' for Low to High: ").strip().lower()
    
    if choice == "high":
        numbers.sort(reverse=True)
        print("Sorted from High to Low:", numbers)
        break
    elif choice == "low":
        numbers.sort()
        print("Sorted from Low to High:", numbers)
        break
    else:
        print("Invalid choice. Please type 'high' or 'low'.")