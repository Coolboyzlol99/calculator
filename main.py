#Starting print
print("In this program I have made a calculator.")

#Defining the functions
def add(P, Q):
    return(P + Q)

def multiply(P, Q):
    return(P * Q)

def subtract(P, Q):
    return(P - Q)

def divide(P, Q):
    return(P / Q)

#Telling the choices
print("choice a is addition of numbers.")
print("choice b is multiplication of numbers.")
print("choice c is subtraction of numbers.")
print("choice d is division of numbers.")
print()

#Asking for choice
print("Choose the function (a/b/c/d)")
choice = input("Enter your choice: ").lower()

#Defining variables
num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))

#If statements
if choice == 'a':
    print(num1, "+", num2, "=", add(num1, num2))

elif choice == 'b':
    print(num1, "x", num2, "=", multiply(num1, num2))

elif choice == 'c':
    print(num1, "-", num2, "=", subtract(num1, num2))

elif choice == 'd':
    print(num1, "/", num2, "=", divide(num1, num2))

else:
    print("Invalid input.")