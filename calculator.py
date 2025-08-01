#introduction takes user input and prints greatings
Name = input("What's your name? ")
Age = input("What's your age? ")
Height = input("What's your height? ")
print(f"Hello {Name}, you are {Age} years old and {Height} tall.")
print("Welcome to the calculator program!")

  # the calculator takes input from user and performs basic arithmetic operations
print("You can perform addition, subtraction, multiplication, and division.")
x = int(input("Enter the first number: "))

#function allows user to choose an operation
function = input("Choose an operation (+, -, *, /): ").strip().lower()
y = int(input("Enter the second number: "))

# the calculator performs the operation based on user input
if function not in ['+', '-', '*', '/']:
    print("Invalid operation. Please choose from +, -, *, /.")
    exit()
for i in range(1):
    if function == '+':
        print(f"{x} + {y} = {x + y}")
    elif function == '-':
        print(f"{x} - {y} = {x - y}")
    elif function == '*':
        print(f"{x} * {y} = {x * y}")
    elif function == '/':
        if y == 0:
            print("Error! Division by zero.")
        else:
            print(f"{x} / {y} = {x / y}")
            # end of the calculator operation and exit
        
print("Thank you for using the calculator program!")
print("Goodbye!")