try:
    num1 = int(input("Enter number 1: "))
except ValueError:
    print("That's not a valid number. Using 0 instead.")
    num1 = 0

try:
    num2 = int(input("Enter number 2: "))
except ValueError:
    print("That's not a valid number. Using 0 instead.")
    num2 = 0

try:
    num3 = int(input("Enter number 3: "))
except ValueError:
    print("That's not a valid number. Using 0 instead.")
    num3 = 0

sum_numbers = num1 + num2 + num3
average = sum_numbers / 3

print(f"Your numbers: {num1}, {num2}, {num3}")
print(f"Sum: {sum_numbers}")
print(f"Average: {average:.2f}")
