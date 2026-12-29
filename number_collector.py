try:
    number1 = int(input("Enter number 1: "))
except ValueError:
    print("Error. Invalid input detected. Using 0 instead.")
    number1=0
try:
    number2 = int(input("Enter number 2: "))
except ValueError:
    print("Error. Invalid input detected. Using 0 instead.")
    number2=0
try:
    number3 = int(input("Enter number 3: "))
except ValueError:
    print("Error. Invalid input detected. Using 0 instead.")
    number3 = 0


sum = (number1 + number2 + number3)
average = (number1+number2+number3)/3


print(f"\nYour numbers: {number1:.0f}, {number2}, {number3}")
print(f"Sum: {number1 + number2 + number3}")
print(f"Average: {average:.2f}")

