print("1. Odd Numbers")
print("2. Even Numbers")
choice = input("Enter 1 or 2: ")

start = 1 if choice == "1" else 2
for num in range(start, 101+1, 2):
    print(num, end=" ")