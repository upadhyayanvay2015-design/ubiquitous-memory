valid=False
while not valid:
    try:
        n=int(input("Enter a number:"))
        while n%2==0:
            print("Bye!")
            break
        valid=True
    except ValueError:
        print("It is invalid.")