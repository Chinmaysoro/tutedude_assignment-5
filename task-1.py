student_dictionary = {
    "chinmay":98,
    "pankaj":89,
    "ram":95,
    "kumar":88
}

# Method-1

try:
    student_name = str(input("Enter the student's name: ")).lower()
    if student_name in student_dictionary:
        print(f"{student_name.capitalize()}'s marks: {student_dictionary[student_name]}")
    else:
        print("Student not found.")
except EOFError:
    print("Interrupted!!!")



# Method-2

# try:
#     student_name = str(input("Enter the student's name: ")).lower()
#     print(f"{student_name.capitalize()}'s marks: {student_dictionary[student_name]}")
# except KeyError:
#     print("Student not found.")
# except EOFError:
#     print("Interrupted!!!")