
# ============================================================
#       INTRODUCTION TO PYTHON PROGRAMMING
#                BEGINNER'S TUTORIAL
# ============================================================
#
# Presented by: DE LEON, JOHN MICHAEL B.
# Section: ACT-1F
#
# LESSONS:
# 1. What is Python?
# 2. Python Syntax
# 3. Variables
# 4. Variable Types
# 5. Input and Output
# 6. Arithmetic Operators
# 7. Conditions
# 8. If and Else Statements
# 9. Nested Conditions
# 10. Logical Operators
# 11. Loops
# 12. While Loop
# 13. For Loop
# 14. Arrays / Lists
# 15. Dictionaries
# 16. Practical Application
#
# ============================================================


# ============================================================
# PRESENTATION FUNCTIONS
# ============================================================

def separator():
    print("\n" + "=" * 55)


def pause():
    print("\n" + "-" * 55)
    input("Press ENTER to proceed to the next lesson...")
    print("-" * 55)


def show_example():
    print("\nEXAMPLE:")
    print("-" * 55)


def show_output():
    print("\nOUTPUT:")
    print("-" * 55)


# ============================================================
# INTRODUCTION
# ============================================================

separator()

print("       INTRODUCTION TO PYTHON PROGRAMMING")
print("                 BEGINNER'S TUTORIAL")

separator()

print("\nPresented by: DE LEON, JOHN MICHAEL B.")
print("Section: ACT-1F")

print("""
Welcome to our Python Programming Tutorial!

In this presentation, we will learn the basic
concepts and fundamentals of Python programming.

Each lesson will include:
- Explanation
- Code Examples
- Actual Program Output
- Short Discussion

At the end of this presentation, you will be able to:

- Understand basic Python syntax.
- Create and use variables.
- Perform mathematical operations.
- Use conditions and loops.
- Store information using lists and dictionaries.
- Create a simple Python program.

Let's begin!
""")

pause()


# ============================================================
# LESSON 1: WHAT IS PYTHON?
# ============================================================

separator()
print(" LESSON 1: WHAT IS PYTHON?")
separator()

print("""
Python is a high-level, interpreted programming language.

It is known for having simple and readable syntax,
making it easy for beginners to learn.

Python is commonly used for:

- Web Development
- Game Development
- Artificial Intelligence
- Data Science
- Automation
- Software Development
""")

show_example()

print('print("Hello, World!")')

show_output()

print("Hello, World!")

print("""
EXPLANATION:

The print() function displays text or information
on the screen.

In this example, we use print() to display
the message "Hello, World!".

This is one of the most basic examples
in Python programming.
""")

pause()


# ============================================================
# LESSON 2: PYTHON SYNTAX
# ============================================================

separator()
print(" LESSON 2: PYTHON SYNTAX")
separator()

print("""
Syntax refers to the rules used when writing code.

Important Python syntax rules:

1. Python is case-sensitive.
2. Indentation is important.
3. Text must be enclosed in quotation marks.
4. Comments start with the # symbol.
5. A colon (:) is used before an indented code block.
""")

print("\nEXAMPLE 1: PRINTING TEXT")

show_example()

print('print("Welcome to Python!")')

show_output()

print("Welcome to Python!")

print("\nEXAMPLE 2: COMMENTS")

show_example()

print('# This is a comment.')
print('print("Comments are ignored by Python.")')

show_output()

# This is a comment.
print("Comments are ignored by Python.")

print("\nEXAMPLE 3: PROPER INDENTATION")

show_example()

print("""
if True:
    print("This is an example of proper indentation.")
""")

show_output()

if True:
    print("This is an example of proper indentation.")

print("""
EXPLANATION:

Comments are notes for programmers.
Python ignores comments when executing the program.

Indentation means adding spaces before a line of code.

Python uses indentation to identify code blocks.

Python commonly uses four spaces for indentation.

Indentation helps Python identify which
statements belong inside a code block.

""")

pause()


# ============================================================
# LESSON 3: VARIABLES
# ============================================================

separator()
print(" LESSON 3: VARIABLES")
separator()

print("""
A variable is a container used to store information.

Variables allow us to save data and use it
whenever we need it in our program.
""")

show_example()

print('name = "John"')
print("age = 18")
print("grade = 95")

name = "John"
age = 18
grade = 95

show_output()

print("Name:", name)
print("Age:", age)
print("Grade:", grade)

print("\nEXAMPLE: CHANGING A VARIABLE")

show_example()

print("age = 19")

age = 19

show_output()

print("Updated age:", age)

print("""
EXPLANATION:

name stores John.
age stores 18.
grade stores 95.

We can also change the value of a variable.

In this example, we changed the age
from 18 to 19.
""")

print("\nQUESTION 1: LET'S CHECK YOUR UNDERSTANDING!")

print("""
What will be the output of this code?

name = "Alex"
age = 20

print(name)
print(age)
""")

input("Press ENTER to reveal the answer...")

print("\n"+"="*55)
print("ANSWER:")
print("Alex")
print("20")

print("\nEXPLANATION:")
print("The variable name stores the text Alex.")
print("The variable age stores the number 20.")
print("print() displays the values of these variables.")

pause()


# ============================================================
# LESSON 4: VARIABLE TYPES / DATA TYPES
# ============================================================

separator()
print(" LESSON 4: VARIABLE TYPES / DATA TYPES")
separator()

print("""
Python has different types of data.

1. STRING (str) - Stores text.
2. INTEGER (int) - Stores whole numbers.
3. FLOAT (float) - Stores decimal numbers.
4. BOOLEAN (bool) - Stores True or False.
5. LIST (list) - Stores multiple values.
6. DICTIONARY (dict) - Stores key-value pairs.
""")

show_example()

print('student_name = "Maria"')
print("student_age = 18")
print("student_grade = 95.5")
print("is_student = True")

student_name = "Maria"
student_age = 18
student_grade = 95.5
is_student = True

show_output()

print("String:", student_name)
print("Integer:", student_age)
print("Float:", student_grade)
print("Boolean:", is_student)

print("\nEXAMPLE: USING type()")

show_example()

print("type(student_name)")
print("type(student_age)")
print("type(student_grade)")
print("type(is_student)")

show_output()

print(type(student_name))
print(type(student_age))
print(type(student_grade))
print(type(is_student))

print("""
EXPLANATION:

The type() function identifies the data type
of a particular variable.

IMPORTANT:

A string uses quotation marks.
An integer is a whole number.
A float contains a decimal.
A boolean is either True or False.

Remember:
True and False must start with capital letters.

For example:

"Maria" is a string.
18 is an integer.
95.5 is a float.
True is a boolean.
""")

pause()


# ============================================================
# LESSON 5: INPUT AND OUTPUT
# ============================================================

separator()
print(" LESSON 5: INPUT AND OUTPUT")
separator()

print("""
INPUT:
Allows the user to enter information.

OUTPUT:
Displays information using print().
""")

show_example()

print('user_name = input("Enter your name: ")')
print('print("Hello,", user_name)')

user_name = input("\nEnter your name: ")

show_output()

print("\nHello,", user_name)

print("""
EXPLANATION:

input() receives information from the user.

print() displays the information entered.

IMPORTANT:

input() returns text by default.

Use int() or float() when you need numbers.
""")

pause()

# ============================================================
# END OF LESSONS 1-5
# NEXT: LESSONS 6–11
# ============================================================



# ============================================================
# LESSON 6: ARITHMETIC OPERATORS
# ============================================================

separator()
print(" LESSON 6: ARITHMETIC OPERATORS")
separator()

print("""
Arithmetic operators are symbols used for
mathematical calculations in Python.

The main arithmetic operators are:

+   Addition
-   Subtraction
*   Multiplication
/   Division
//  Floor Division
%   Modulus (Remainder)
**  Exponent (Power)
""")

show_example()

print("a = 10")
print("b = 3")

a = 10
b = 3

show_output()

print("First number:", a)
print("Second number:", b)

print("\nRESULTS:")

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulus:", a % b)
print("Exponent:", a ** b)

print("""
EXPLANATION:

10 + 3 = 13
10 - 3 = 7
10 * 3 = 30
10 / 3 = 3.333...
10 // 3 = 3
10 % 3 = 1
10 ** 3 = 1000

These operators allow Python to perform
different mathematical calculations.
""")

pause()


# ============================================================
# LESSON 7: CONDITIONS
# ============================================================

separator()
print(" LESSON 7: CONDITIONS")
separator()

print("""
Conditions allow a program to make decisions.

Python uses comparison operators:

==  Equal to
!=  Not equal to
>   Greater than
<   Less than
>=  Greater than or equal to
<=  Less than or equal to

These operators return either True or False.
""")

print("""
IMPORTANT: DIFFERENCE BETWEEN = AND ==

=  Assignment Operator
   Used to assign a value to a variable.

== Comparison Operator
   Used to check if two values are equal.
""")

show_example()

print("age = 18")
print("age == 18")

age = 18

show_output()

print("Age:", age)
print("Is age equal to 18?", age == 18)

show_example()

print("number = 10")
print("number == 10")
print("number > 5")
print("number < 5")
print("number != 5")

number = 10

show_output()

print("Is number equal to 10?", number == 10)
print("Is number greater than 5?", number > 5)
print("Is number less than 5?", number < 5)
print("Is number not equal to 5?", number != 5)

print("Is 10 greater than or equal to 10?", 10 >= 10)
print("Is 5 not equal to 10?", 5 != 10)

print("""
EXPLANATION:

The comparison operators check whether
a particular condition is true or false.

For example:

10 == 10 returns True.
10 > 5 returns True.
10 < 5 returns False.
""")

pause()


# ============================================================
# LESSON 8: IF AND ELSE STATEMENTS
# ============================================================

separator()
print(" LESSON 8: IF AND ELSE STATEMENTS")
separator()

print("""
IF:
Executes a block of code when a condition is True.

ELSE:
Executes a block of code when the IF condition is False.

ELIF:
Checks another condition if the previous condition
is False.
""")

print("\nEXAMPLE 1: IF AND ELSE")

show_example()

print("grade = 85")
print("")
print("if grade >= 75:")
print('    print("You passed the subject!")')
print("else:")
print('    print("You failed the subject.")')

grade = 85

show_output()

if grade >= 75:
    print("You passed the subject!")
else:
    print("You failed the subject.")

print("\nEXAMPLE 2: ELIF")

show_example()

print("if grade >= 90:")
print('    print("Excellent!")')
print("elif grade >= 80:")
print('    print("Very Good!")')
print("elif grade >= 75:")
print('    print("Passed!")')
print("else:")
print('    print("Failed!")')

show_output()

if grade >= 90:
    print("Excellent!")
elif grade >= 80:
    print("Very Good!")
elif grade >= 75:
    print("Passed!")
else:
    print("Failed!")

print("""
EXPLANATION:

The IF statement checks the first condition.

ELIF checks another condition if needed.

ELSE executes when none of the previous
conditions are True.

In our example, the grade is 85,
so the output is Very Good!
""")

print("\nQUESTION 2: LET'S CHECK YOUR UNDERSTANDING!")

print("""
What will the program display
if the grade is 70?

grade = 70

if grade >= 75:
    print("PASSED")
else:
    print("FAILED")
""")

input("Press ENTER to reveal the answer...")

print("\n"+"="*55)
print("ANSWER:")
print("FAILED")

print("\nEXPLANATION:")
print("70 is less than 75.")
print("Therefore, the IF condition is False.")
print("The ELSE statement will execute.")

pause()


# ============================================================
# LESSON 9: NESTED IF / ELSE
# ============================================================

separator()
print(" LESSON 9: NESTED CONDITIONS")
separator()

print("""
A nested condition is an IF or ELSE statement
inside another IF or ELSE statement.

It allows a program to check multiple levels
of conditions.
""")

show_example()

print("age = 20")
print("has_id = True")
print("")
print("if age >= 18:")
print('    print("You are 18 or older.")')
print("    if has_id:")
print('        print("You have a valid ID.")')
print('        print("Access granted!")')
print("    else:")
print('        print("You need an ID.")')
print("else:")
print('    print("You are underage.")')
print('    print("Access denied!")')

age = 20
has_id = True

show_output()

if age >= 18:
    print("You are 18 or older.")

    if has_id:
        print("You have a valid ID.")
        print("Access granted!")
    else:
        print("You need an ID.")

else:
    print("You are underage.")
    print("Access denied!")

print("""
EXPLANATION:

First, the program checks if the person
is 18 years old or older.

If the condition is True, it checks
whether the person has a valid ID.

If both conditions are satisfied,
access is granted.
""")

pause()


# ============================================================
# LESSON 10: LOGICAL OPERATORS
# ============================================================

separator()
print(" LESSON 10: LOGICAL OPERATORS")
separator()

print("""
Logical operators combine or reverse conditions.

AND:
Both conditions must be TRUE.

OR:
At least one condition must be TRUE.

NOT:
Reverses the result.
""")

show_example()

print("age = 20")
print("has_permission = True")
print("age >= 18 and has_permission")
print("age >= 18 or has_permission")
print("not has_permission")

age = 20
has_permission = True

show_output()

print("AND:", age >= 18 and has_permission)
print("OR:", age >= 18 or has_permission)
print("NOT:", not has_permission)

print("\nPRACTICAL EXAMPLE:")

print("""
if age >= 18 and has_permission:
    print("You are allowed to enter.")
else:
    print("You are not allowed to enter.")
""")

show_output()

if age >= 18 and has_permission:
    print("You are allowed to enter.")
else:
    print("You are not allowed to enter.")

print("""
EXPLANATION:

AND requires both conditions to be True.

OR requires at least one condition to be True.

NOT reverses the result.

These operators help programs evaluate
multiple conditions at the same time.
""")

pause()


# ============================================================
# LESSON 11: LOOPS
# ============================================================

separator()
print(" LESSON 11: LOOPS")
separator()

print("""
A loop is used to repeat a block of code.

Instead of writing the same code multiple times,
we can use loops to perform repetitive tasks.

Python has two common types of loops:

1. WHILE LOOP
2. FOR LOOP
""")

show_example()

print("WITHOUT A LOOP:")

print("""
print("Hello")
print("Hello")
print("Hello")
""")

print("WITH A LOOP:")

print("""
for i in range(3):
    print("Hello")
""")

show_output()

for i in range(3):
    print("Hello")

print("""
EXPLANATION OF range(3):

range(3) generates numbers starting from 0.

It produces:
0
1
2

The number 3 is NOT included.

That is why the loop runs exactly 3 times.
""")

show_example()

print("for i in range(3):")
print("    print(i)")

show_output()

for i in range(3):
    print(i)

print("""
EXPLANATION:

The loop repeats the print() instruction
three times.

Instead of writing the same instruction
multiple times, we can use a loop.

Loops make programs shorter and more efficient.

We will discuss WHILE LOOP and FOR LOOP
in the next lessons.
""")

pause()


# ============================================================
# END OF LESSON 6-11
# NEXT: LESSONS 12–16 AND PRACTICAL APPLICATION
# ============================================================



# ============================================================
# LESSON 12: WHILE LOOP
# ============================================================

separator()
print(" LESSON 12: WHILE LOOP")
separator()

print("""
A WHILE LOOP repeats a block of code
as long as its condition is TRUE.

It is useful when we want to repeat
instructions while a condition is satisfied.
""")

show_example()

print("count = 1")
print("")
print("while count <= 5:")
print('    print("Count:", count)')
print("    count += 1")

count = 1

show_output()

while count <= 5:
    print("Count:", count)
    count += 1

print("""
EXPLANATION:

The loop starts at 1.

It continues while count is less than
or equal to 5.

count += 1 increases the value by 1
every repetition.

The loop stops when count becomes 6.
""")

pause()


# ============================================================
# LESSON 13: FOR LOOP
# ============================================================

separator()
print(" LESSON 13: FOR LOOP")
separator()

print("""
A FOR LOOP is used to repeat code over a sequence
of values, such as a list or a range of numbers.

It is commonly used when we know how many times
we want to repeat an instruction.
""")

print("\nEXAMPLE 1: USING range()")

show_example()

print("for number in range(1, 6):")
print('    print("Number:", number)')

show_output()

for number in range(1, 6):
    print("Number:", number)

print("\nEXAMPLE 2: LOOP THROUGH A WORD")

show_example()

print('for letter in "PYTHON":')
print("    print(letter)")

show_output()

for letter in "PYTHON":
    print(letter)

print("""
EXPLANATION:

range(1, 6) generates numbers from 1 to 5.

The number 6 is not included.

The second example displays each letter
of the word PYTHON one at a time.

A FOR LOOP is useful for repeating instructions
over a sequence of values.
""")

print("\nQUESTION 3: LET'S CHECK YOUR UNDERSTANDING!")

print("""
What numbers will this code display?

for i in range(3):
    print(i)
""")

input("Press ENTER to reveal the answer...")

print("\n"+"="*55)
print("ANSWER:")
print("0")
print("1")
print("2")

print("\nEXPLANATION:")
print("range(3) generates 0, 1, and 2.")
print("The number 3 is not included.")

pause()


# ============================================================
# LESSON 14: PYTHON LISTS
# ============================================================

separator()
print(" LESSON 14: PYTHON LISTS")
separator()

print("""
A list stores multiple values in a single variable.

Python uses square brackets [] to create lists.

Lists can store different kinds of information.

Each element has an index, starting from 0.
""")

print("\nEXAMPLE 1: CREATING A LIST")

show_example()

print('fruits = ["Apple", "Banana", "Mango", "Orange"]')

fruits = ["Apple", "Banana", "Mango", "Orange"]

show_output()

print("Fruits:", fruits)

print("\nEXAMPLE 2: ACCESSING LIST ELEMENTS")

show_example()

print("fruits[0]")
print("fruits[1]")

show_output()

print("First fruit:", fruits[0])
print("Second fruit:", fruits[1])

print("\nEXAMPLE 3: ADDING AN ELEMENT")

show_example()

print('fruits.append("Grapes")')

fruits.append("Grapes")

show_output()

print("Updated fruits:", fruits)

print("\nEXAMPLE 4: REMOVING AN ELEMENT")

show_example()

print('fruits.remove("Banana")')

fruits.remove("Banana")

show_output()

print("Updated fruits:", fruits)

print("\nEXAMPLE 5: COUNTING LIST ELEMENTS")

show_example()

print("len(fruits)")

show_output()

print("Number of fruits:", len(fruits))

print("""
EXPLANATION:

The len() function counts how many elements
are stored inside a list.

It is useful when we want to know
the total number of items.
""")

print("\nEXAMPLE 6: LOOPING THROUGH A LIST")

show_example()

print("for fruit in fruits:")
print("    print(fruit)")

show_output()

for fruit in fruits:
    print(fruit)

print("""
EXPLANATION:

List indexing starts at 0.

ORIGINAL LIST:

Index 0 = Apple
Index 1 = Banana
Index 2 = Mango
Index 3 = Orange

After adding Grapes and removing Banana:

Index 0 = Apple
Index 1 = Mango
Index 2 = Orange
Index 3 = Grapes

append() adds a new element.

remove() removes a specific element.

len() counts the elements in a list.

A FOR LOOP can display every item in a list.

Lists are useful when storing multiple
related values in one variable.
""")

pause()


# ============================================================
# LESSON 15: DICTIONARIES {}
# ============================================================

separator()
print(" LESSON 15: DICTIONARIES {}")
separator()

print("""
A dictionary stores data in KEY-VALUE pairs.

It uses curly brackets {}.

Each key is connected to a value.

Dictionaries are useful for organizing
related information.
""")

print("\nEXAMPLE 1: CREATING A DICTIONARY")

show_example()

print("""
student = {
    "name": "John",
    "age": 18,
    "course": "ACT"
}
""")

student = {
    "name": "John",
    "age": 18,
    "course": "ACT"
}

show_output()

print("Student Information:", student)

print("\nEXAMPLE 2: ACCESSING DICTIONARY VALUES")

show_example()

print('student["name"]')
print('student["age"]')
print('student["course"]')

show_output()

print("Name:", student["name"])
print("Age:", student["age"])
print("Course:", student["course"])

print("\nEXAMPLE 3: ADDING NEW INFORMATION")

show_example()

print('student["year"] = 1')

student["year"] = 1

show_output()

print("Updated Information:", student)

print("\nEXAMPLE 4: UPDATING INFORMATION")

show_example()

print('student["age"] = 19')

student["age"] = 19

show_output()

print("Updated age:", student["age"])

print("\nEXAMPLE 5: LOOPING THROUGH A DICTIONARY")

show_example()

print("for key, value in student.items():")
print('    print(key, ":", value)')

show_output()

for key, value in student.items():
    print(key, ":", value)

print("""
EXPLANATION:

A dictionary stores information using keys
and their corresponding values.

For example:

"name" is a key.
"John" is its value.

We can access information using its key.

We can also add new information
and loop through the dictionary.

Dictionaries are useful for storing
organized information about something.
""")

pause()


# ============================================================
# LESSON 16: PRACTICAL APPLICATION
# SIMPLE STUDENT GRADING SYSTEM
# ============================================================

separator()

print(" LESSON 16: PRACTICAL APPLICATION")
print("       STUDENT GRADING SYSTEM")

separator()

print("""
This program combines the topics we discussed:

- Variables
- Input and Output
- Arithmetic Operators
- Conditions
- If and Else Statements

The program will calculate the student's average
and determine the corresponding remarks.
""")

print("\nEXAMPLE PROGRAM:")
print("-" * 55)

print("""
student_name = input("Enter student name: ")

math = float(input("Enter Math grade: "))
science = float(input("Enter Science grade: "))
english = float(input("Enter English grade: "))

average = (math + science + english) / 3

print("Average:", round(average, 2))
""")

print("\nLET'S RUN THE PROGRAM!")
print("-" * 55)

student_name = input("Enter student name: ")

def get_grade(subject):

    while True:
        try:
            grade = float(input(f"Enter {subject} grade: "))

            if 0 <= grade <= 100:
                return grade
            else:
                print("Invalid grade! Enter 0-100.")

        except ValueError:
            print("Invalid input! Please enter a number.")


math = get_grade("Math")
science = get_grade("Science")
english = get_grade("English")

average = (math + science + english) / 3

show_output()

print("\n========== STUDENT REPORT ==========")

print("Student Name:", student_name)
print("Math Grade:", math)
print("Science Grade:", science)
print("English Grade:", english)
print("Average:", round(average, 2))

print("------------------------------------")

if average >= 90:
    print("Remarks: EXCELLENT")

elif average >= 85:
    print("Remarks: VERY GOOD")

elif average >= 75:
    print("Remarks: PASSED")

else:
    print("Remarks: FAILED")

print("====================================")

print("""
EXPLANATION:

First, the program asks for the student's name
and three subject grades.

Next, it calculates the average of the grades.

The formula is:

Average = (Math + Science + English) / 3

Finally, it uses IF, ELIF, and ELSE statements from the earlier block
to determine the student's remarks.

If the average is 90 or higher:
EXCELLENT

If the average is 85 or higher:
VERY GOOD

If the average is 75 or higher:
PASSED

If the average is below 75:
FAILED

This demonstrates how different Python concepts
can work together in one practical program.
""")

pause()


# ============================================================
# END OF PRESENTATION
# ============================================================

separator()

print("             END OF PYTHON TUTORIAL")

separator()

print("""
Thank you for listening!

Remember:

Python is easy to learn, but mastering it
requires practice and experimentation.

Keep coding and keep learning!

             THANK YOU!
""")

print("=" * 55)
print("          PRESENTATION COMPLETED!")
print("=" * 55)

