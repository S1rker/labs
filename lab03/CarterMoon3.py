import sys
import formulas

# Checks user input and calls the appropriate function from formulas.py
def inputcheck():
    # List of valid operators
    vaild_operator = ["add","subtract","multiply","divide","choose"]
    arguments = sys.argv

    # Check if operator is provided
    if len(arguments) == 1:
        print("Need to provide operator")
        sys.exit()
    # Check if at least two values are provided
    elif len(arguments) <= 3:
        print("Need to provide at least two values")
        sys.exit()
    # Check if operator is valid
    elif arguments[1] not in vaild_operator :
        print("Vaild operator names (add, subtract, multiply, divide, choose)")
        sys.exit()

    # Convert input values to float
    list = arguments[2:]
    newlist = []
    for num in list:
        newlist.append(float(num))

    operator = arguments[1]
    # Call the corresponding function based on operator
    if operator == "add":
        result = formulas.add(newlist)
        print(f'Answer = {result:.2f}')
    elif operator == "subtract":
        result = formulas.subtract(newlist)
        print(f'Answer = {result:.2f}')
    elif operator == "multiply":
        result = formulas.multiply(newlist)
        print(f'Answer = {result:.2f}')
    elif operator == "divide":
        result = formulas.divide(newlist)
        print(f'Answer = {result:.2f}')
    elif operator == "choose":
        result = formulas.choose(newlist)
        print(f'Answer = {result:.2f}')
    else:
        print("Invalid operator")
        sys.exit()

# Entry point for the program
if __name__ == "__main__":
    inputcheck()