# TODO: Arithmetic Operators

# Arithmetic Operators perform basic mathematical calculations in python

a = 100
b = 10

print("a+b", a+b)
print("a-b", a-b)
print("a*b", a*b)
print("a/b", a/b)   # Division always gives float values
print("a%b", a%b)   # MODULO Operator refers to bringing remainder..


print("a**b", a**b) # Power operator in python is for exponents


print("a//b", a//b)  # The floor division operator gives out the result rounded of to the nearest place or the number itself always in whole numbers, its the nearest non decimal value




# TODO: Assignment Operator
# In the basic sense assignment operators are just like declaring a variable to the computer
# The operator is used to assign values to variables in python


name = "Bhavish"

age = 15

print(name)
print(age)

# Example of assigning multiple variables to single value type
num1 = num2 = num3 = 0
print(num1)
print(num2)
print(num3)

# TODO: Multiline value assigment

# We can assign multiple variables to a value in a single line


num_test, computer = 14, "Macbook pro"
print(num_test, computer)

# TODO: Compound Assignment Operators
# In the sense of operators these are dynamic ones, Compound Assignment operators simple math operations to assign a value to the variable

variable = 5

variable += 5
print(variable)


variable -= 5
print(variable)

variable *= 5
print(variable)

variable /= 5
print(variable)

variable //= 5
print(variable)

variable %= 5
print(variable)

variable **= 5
print(variable)

# TODO: Relational Operators in Python
# Compares the Values of two variables


c = 4
d = 5

if c == d:
    print("Equal")

elif c != d:
    print("Not Equal")

elif c <d:
    print("Not Equal")

elif c > d:
    print("Not Equal")

elif c >= d:
    print("Standing")

elif c <= d:
    print("Not Standing")


# TODO: Logical Operators
# Mainly writen to write logic and to relate between two elements in python

# TODO: Logical "OR" Operator





order = "biryani"
order2 = "samabar"
final = order or order2

print("The customer wants", final)

# The logical or operator gives out any one value out of both, usally the first one is always returned when its not falsy, and empty string, list or 0 is considered falsy, then its redirected to the second value and prints it
# The logical or operator gives out boolean value only when there is a comparison using relational operators


number = 5
number_comp = 7

print(number == 5 or number_comp == 7)
print(number < 5 or number_comp < 5)
print(number > 5 or number_comp > 5)



# TODO: The logical "AND" Operator


# the and operator returns only if both the conditions in the statement are true and same synatx and rules for the returning of boolean values


num_and = 0
num_and =+ 9

print(num_and)

num_and2 = 5

print(num_and and num_and2)


print(num_and == 5 and num_and2 == 5)
print(num_and == 9 and num_and2 == 5)
print(num_and != 5 and num_and2 == 5)



# TODO: The Logical "NOT" Operator

# The logical not operator just flips the value in boolean and always returns as a boolean value in python
# It always returns in true or false only


is_raining = False
has_umbrella = False
is_cold = True

can_go_out = ((not is_raining) and (not is_cold))

print(can_go_out)


# TODO: The order of execution is always the "Not" first and "AND" followed by "OR"

# To avoid confusion on this parenthesis is added to the code


# ============================================
#         TRUTH TABLE - LOGICAL OPERATORS
# ============================================

# --- AND operator (both must be True) ---
print(True  and True)   # True
print(True  and False)  # False
print(False and True)   # False
print(False and False)  # False

# --- OR operator (at least one must be True) ---
print(True  or True)    # True
print(True  or False)   # True
print(False or True)    # True
print(False or False)   # False

# --- NOT operator (flips the value) ---
print(not True)         # False
print(not False)        # True

# ============================================
# QUICK RULES:
# and  → Even one False = False
# or   → Even one True  = True
# not  → Just flips it!
# ============================================










