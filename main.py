from PartC_A_ExpressionLoader import open_file
from PartC_A_ExpressionCalculator import entire_equation
from tkinter import *

try:
    file_name = input("Enter a file name: ")  # ask for file name
    input_list = open_file(file_name)  # store the information from the file into variable

    text = ""  # empty list

    for i in range(len(input_list)):  # loop through each item in the input_list
        answer = entire_equation(input_list[i])
        text += str(answer) + "\n\n"

        '''
        root = Tk()
        root.geometry ('"350x550')
        root.title("Calculator")

        text_output = Text(root, height=30, width=30)
        text_output.grid(column=0, row=0, padx=50, pady=20)
        text_output.insert(END.text) 
        text_output.config(state=disabled)

        root.mainloop()
        '''
    print(text)

# identify multiple errors and there print statements
except FileNotFoundError:
    print("Error!" + file_name + "Not Found.")

except ValueError as e:
    print("Error!" + file_name + "is corrupted")

except Exception as e:
    print("Unknown Error!")
    print(e)
