try:
    n = int(input("Enter a number:"))
    print("The number you entered is:", n)
except ValueError:
    print("Please enter a valid integer.")
print("Program continues...")