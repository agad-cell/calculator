import math

print("WELCOME TO MY CALCULATOR")
print('''INSTRUCTIONS
        Enter sqrt for square root
        Enter + for Addition
        Enter - for Subtraction
        Enter * for Multiplication
        Enter / for Division
        Enter ^ for Exponentiation
        Enter % for Modulus
        Enter percent for Percentage''')

def calculator():
    input_text = int(input("Enter a number "))
    operation = input('Enter an operator ')
    if operation == 'sqrt':
        if input_text <0:
            print("sqrt not possible")
        result = math.sqrt(input_text)
        print(f"√{input_text} = {result}")
   
    
    # addition
    else: 
     input_text2 = int(input("Enter a second number "))
     if operation == '+':
        result = input_text+input_text2
        print(f"{input_text} + {input_text2} = {result}")
    # subtraction
     elif operation == '-':
        result = input_text-input_text2
        print(f"{input_text} - {input_text2} = {result}")
    # multiplication
     elif operation == '*':
        result = input_text*input_text2
        print(f"{input_text} X {input_text2} = {result}")
    # division
     elif operation == '/':
        if input_text2==0:
            print("Can't divide by zero")
        result = input_text/input_text2
        print(f"{input_text} ÷ {input_text2} = {result}")
# exponent
     elif operation == '^':
        result = input_text**input_text2
        print(f"{input_text}^{input_text2} = {result}")
# modulus
     elif operation == '%':
        result = input_text%input_text2
        print(f"{input_text} % {input_text2} = {result}")

# percentage 
     elif operation=="percent":
        result= (input_text/100)*input_text2
        print(f"{input_text}% of {input_text2} = {result}")
     else:
        print("Enter a valid operator")

calculator()


    # asking for trying again
def checking():
    calculator()
    while True: 
        checking = input("do u wanna calculate again type Y for yes and N for no ")
        if checking == "Y":
            calculator()
        elif checking == "N":
            print("THANKS FOR SAVING ME")
            break

        else:
            print("Not the wanted Input")