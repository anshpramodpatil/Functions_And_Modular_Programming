#Simple Calculator

#This function return sum of 2 numbers
def add(a, b):
    return a + b

#This function return subtract of 2 numbers
def subtract(a, b):
    return a - b

#This function return multiplication of 2 numbers
def multiply(a, b):
    return a * b

#This function return division of 2 numbers
def divide(a, b):
    if b == 0:
        return "Error"
    else:
        return a / b

#This function shows options to user
def menu():
    print("Calculator")

    print("1. Add")
    print("2. Subtract")
    print("3. Multiplication")
    print("4. Divide")
    print("5. Exit")

#Main function
def calculator():
    while True:
        menu()
        choice = input("Enter your choice from 1 to 5: ")

        if choice == "5":
            print("Calculator closed")
            break

        a = float(input("Enter the 1st number: "))
        b = float(input("Enter the 2nd number: "))

        if choice == "1":
            print("Result: ", add(a,b))

        elif choice == "2":
            print("Result: ", subtract(a, b))

        elif choice == "3":
            print("Result: ", multiply(a,b))

        elif choice == "4":
            print("Result: ", divide(a,b))

        else:
            print("Invalid choice, Try again")
        
#Printing testing lines
print("Testing calculations")
print("Add", add(7,5))
print("Subtract, ", subtract(5,4))
print("Multiply", multiply(3,7))
print("Divide: ", divide(4,2))

#Execute main function
calculator()