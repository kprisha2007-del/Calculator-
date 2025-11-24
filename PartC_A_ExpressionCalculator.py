'''
Author: Prisha Kumar
Date: Nov 29, 2024
Description: This program take the input from the user and return result of the operation

Functions:
 def calculate(expression)
     - this function splits the expression into two numbers and evaluates the answer
     - paramters needed expression
     - returns: the evaluated answer rounding to 2 decimal places
     - num1 is the number before the operator
     - num2 is the number after the operator


'''


# figures out if the number is negative or positive then chooses the index based off of that
def calculate(expression):
    if expression[7] == "+":  # add
        num1 = float(expression[:7])  # num1 is everything before the operator
        num2 = float(expression[8:])  # num2 is everything after the operator
        answer = num1 + num2

    elif expression[7] == "-":  # subtract
        num1 = float(expression[:7])  # num1 is everything before the operator
        num2 = float(expression[8:])  # num2 is everything after the operator
        answer = num1 - num2

    elif expression[7] == "x":  # multiply
        num1 = float(expression[:7])  # num1 is everything before the operator
        num2 = float(expression[8:])  # num2 is everything after the operator
        answer = num1 * num2

    elif expression[7] == "/":  # divide
        num1 = float(expression[:7])  # num1 is everything before the operator
        num2 = float(expression[8:])  # num2 is everything after the operator
        answer = num1 / num2

    elif expression[7] == "%":  # modulus
        num1 = float(expression[:7])  # num1 is everything before the operator
        num2 = float(expression[8:])  # num2 is everything after the operator
        answer = num1 % num2

    else:
        print("Invalid Operator")  # if none of those options are chosen print "Invalid Operator"

    return "{:.2f}".format(answer)  # rounds to 2 decimal places


def entire_equation(expression):
    num1 = float(expression[:7])  # using slicing finds num1
    num2 = float(expression[8:])  # using slicing finds num2
    operator = expression[7]  # using slicing finds the operator

    answer2 = calculate(expression)  # calcs the answer

    # joins everything together to create the str equation
    final_equ = str(num1) + " " + str(operator) + " " + str(num2) + " = " + str(answer2)
    return final_equ


# =========== main code ============

if __name__ == "__main__":
    input_list = ["8833.33+3833.32", "7383.33-1270.23", "7383.33x8393.21", "2000.00/0002.00", "6374.98%9299.22"]
    output_list = [None] * len(input_list)

    for i in range(len(input_list)):  # loops through the input list
        output_list[i] = calculate(input_list[i])
        print(output_list[i])
