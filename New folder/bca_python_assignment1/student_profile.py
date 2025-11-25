# ================================================
# Name: [Your Full Name]
# Roll No: [Your Roll Number]
# Course: BCA (Specialization: AI & DS)
# Semester: 1st
# Subject: Problem Solving with Python
# Assignment: Unit-1 Mini Project
# Title: Student Profile Console App
# Date: [Insert Date]
# ================================================

# Task 1: Setup & Introduction
print("------------------------------------------------")
print("     Welcome to the Student Profile CLI Tool")
print("------------------------------------------------")
print("This tool collects your information and displays a formatted profile card.\n")

# Task 2: Input & Variables
student_name = input("Enter your full name: ")
roll_no = input("Enter your roll number: ")
program = input("Enter your program (e.g., BCA): ")
university = input("Enter your university name: ")
city = input("Enter your city: ")
age = int(input("Enter your age: "))
hobby = input("Enter your hobby: ")

print("\nThank you! Your data has been recorded successfully.\n")

# Task 3: Operators Demonstration
print("------------------------------------------------")
print("           OPERATOR DEMONSTRATION")
print("------------------------------------------------")

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

# Arithmetic Operators
print("\nArithmetic Operators:")
print(f"{num1} + {num2} = {num1 + num2}")
print(f"{num1} - {num2} = {num1 - num2}")
print(f"{num1} * {num2} = {num1 * num2}")
print(f"{num1} / {num2} = {num1 / num2}")
print(f"{num1} % {num2} = {num1 % num2}")
print(f"{num1} * {num2} = {num1 * num2}")
print(f"{num1} // {num2} = {num1 // num2}")

# Assignment Operators
print("\nAssignment Operators:")
x = num1
x += num2
print("x += num2 →", x)
x -= num2
print("x -= num2 →", x)
x *= num2
print("x *= num2 →", x)
x //= num2
print("x //= num2 →", x)

# Comparison Operators
print("\nComparison Operators:")
print(f"{num1} > {num2}:", num1 > num2)
print(f"{num1} < {num2}:", num1 < num2)
print(f"{num1} == {num2}:", num1 == num2)
print(f"{num1} != {num2}:", num1 != num2)
print(f"{num1} >= {num2}:", num1 >= num2)
print(f"{num1} <= {num2}:", num1 <= num2)

# Logical Operators
print("\nLogical Operators:")
print(f"({num1} > {num2}) and ({num1} != {num2}):", (num1 > num2) and (num1 != num2))
print(f"({num1} > {num2}) or ({num1} == {num2}):", (num1 > num2) or (num1 == num2))
print(f"not({num1} > {num2}):", not(num1 > num2))

# Identity Operators
print("\nIdentity Operators:")
print("num1 is num2:", num1 is num2)
print("num1 is not num2:", num1 is not num2)

# Membership Operators
print("\nMembership Operators:")
sample_str = "Hello Python Learner"
print("'Python' in sample_str:", 'Python' in sample_str)
print("'Code' not in sample_str:", 'Code' not in sample_str)

# Task 4: Python Strings & Formatting
print("\n------------------------------------------------")
print("         STRING OPERATIONS & FORMATTING")
print("------------------------------------------------")

greeting = f"Hello, {student_name}! Welcome to Python Programming."
print(greeting)
print("Uppercase:", greeting.upper())
print("Lowercase:", greeting.lower())
print("Title Case:", greeting.title())
print("Count of 'o':", greeting.count('o'))
print("Replace 'Python' with 'Coding':", greeting.replace("Python", "Coding"))
print("Trimmed string using strip():", "   Hello World   ".strip())

# Escape characters
print("\nUsing escape characters:")
print("Name:\t", student_name)
print("City:\t", city)
print("Hobby:\t", hobby)
print("Message:\n\"Learning Python is fun and powerful!\"")

# Task 5: Final Output — Student Profile Card
print("\n------------------------------------------------")
print("           STUDENT PROFILE SYSTEM")
print("------------------------------------------------")
print(f"Name:\t\t{student_name}")
print(f"Roll No:\t{roll_no}")
print(f"Course:\t\t{program}")
print(f"University:\t{university}")
print(f"City:\t\t{city}")
print(f"Age:\t\t{age}")
print(f"Hobby:\t\t{hobby}")
print("------------------------------------------------")
print("Welcome to Python Programming!")
print("------------------------------------------------\n")

# Task 6: Bonus Task — Save Profile
save = input("Do you want to save your profile? (yes/no): ").lower()

if save == "yes":
    with open("student_profile.txt", "w") as file:
        file.write("----------------------------------------\n")
        file.write("        STUDENT PROFILE SYSTEM\n")
        file.write("----------------------------------------\n")
        file.write(f"Name: {student_name}\n")
        file.write(f"Roll No: {roll_no}\n")
        file.write(f"Course: {program}\n")
        file.write(f"University: {university}\n")
        file.write(f"City: {city}\n")
        file.write(f"Age: {age}\n")
        file.write(f"Hobby: {hobby}\n")
        file.write("----------------------------------------\n")
        file.write("Welcome to Python Programming!\n")
    print(" Profile saved successfully as 'student_profile.txt'")
else:
    print(" Profile not saved. Thank you for using the Student Profile CLI!")
