'''
Author: Prisha Kumar
Date: December 2, 2024

Description:
This program receives the file name and displays it on the screen using the User Interface Program

Function list:
Load_file()
-reads and opens the text files and loads the information in a list
-Parameteres: filename
-Returns
'''


# =========================Functions===========================================
def open_file(file_name):
    file_read = open(file_name, "r")  # opens the file in read mode

    file_lines = file_read.readlines()  # reads the lines from the file and stores them
    line_num = len(file_lines)  # number of lines in the file

    file_info = []  # emty list to store the data from the file uploaded

    for i in range(line_num):  # reads rest of the file
        file_line = file_lines[i].strip()  # removes EOL characters
        file_info.append(file_line)  # add the new line into the file_info list

    file_read.close()  # close the file after reading

    return file_info  # return the list containing the new lines from the file


# =========================Main Program========================================
if __name__ == "__main__":

    file_data = open_file("Expressions.txt")  # Call load_file method and save into list, then print output

    for i in range(len(file_data)):  # go through the list of file data and print each line
        print(file_data[i])