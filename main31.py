try:
    num1,num2=eval(input("Enter two numbers seperated by coma:"))
    res=num1/num2
    print("The result of division is:",res)

except ZeroDivisionError:
    print("Division by zero is not allowed.")
except SyntaxError:
    print("Please enter valid numberes seperated by coma.")
except:
    print("Wrong input, please enter valid numbers seperated by coma.")
else:
    print("No exceptions.")
finally:
    print("This will execute no matter what.")