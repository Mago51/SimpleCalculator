from colorama import Fore, Back, Style

def mainScreen():
    print(Fore.LIGHTCYAN_EX+ "Welcome to Mago's Calculator")
    print("Do you want to use addition, subtraction, multiplication, or division?")
    choice = input(Fore.RESET + "Type 'add', 'subtract', 'multiply', or 'divide': ")
    if choice == "add":
        addition()
    elif choice == "subtract":
        subtraction()
    elif choice == "multiply":
        multiplication()
    elif choice == "divide":
        division()

def SecondScreen():
    print(Fore.LIGHTCYAN_EX+ "Use another operation?")
    choice = input(Fore.RESET + "Type 'add', 'subtract', 'multiply', or 'divide': ")
    if choice == "add":
        addition()
    elif choice == "subtract":
        subtraction()
    elif choice == "multiply":
        multiplication()
    elif choice == "divide":
        division()

def addition():    
    print(Fore.LIGHTGREEN_EX + "You chose addition!")
    x = float(input(Fore.RESET+ "Enter the first number: "))
    y = float(input("Enter the second number: "))
    print(x + y)
    SecondScreen()

def subtraction():
    print(Fore.LIGHTGREEN_EX + "You chose subtraction!")
    x = float(input(Fore.RESET+ "Enter the first Number:"))
    y = float(input("Enter the second Number:"))
    print(x - y)
    SecondScreen()

def multiplication():
    print(Fore.LIGHTGREEN_EX + "You chose multiplication!")
    x = float(input(Fore.RESET+ "Enter the first Number:"))
    y = float(input("Enter the second Number:"))
    print(x * y)
    SecondScreen()

def division():
    print(Fore.LIGHTGREEN_EX + "You chose division!")
    x = float(input(Fore.RESET+ "Enter the first Number:"))
    y = float(input("Enter the second Number:"))
    if y == 0:
        print("Error: Division by zero is not allowed.")
        SecondScreen()
    else:
        print(x / y)
        SecondScreen()

mainScreen()