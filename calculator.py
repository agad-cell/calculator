
def calculator():
    input_text = int(input("enter a number "))
    input_text2 = int(input("enter a second number "))
    operation = input('enter a operator ')
    # addition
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
            print("can't divide by zero")
        result = input_text/input_text2
        print(f"{input_text} ÷ {input_text2} = {result}")


    else:
        print("enter a valid operator")

calculator()


    # asking for trying again
def checking():
    checking = input("do u wanna calculate again type Y for yes and N for no")
    if checking == "Y":
        calculator()
    else:
        print("THANKS")

checking()