num = int(input("Enter a Number: "))

if num > 1:
    for i in range(2, num):
        if num % i == 0:
            print(f"{num} is a COMPOSITE number.")
            break
    else:
        print(f"{num} is a PRIME number.")
elif num == 1:
    print("1 is Neither Prime or Composite.")
else:
    print(f"{num} is NOT a prime number (Negative Numbers, 0, and 1 are not Prime or Composite).")