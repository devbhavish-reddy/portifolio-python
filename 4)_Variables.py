
# TODO: ID Function in Variables

num = 10

print(id(num))

print(type(num))




# TODO: Identity Operator

# The identity Operator in python is to check whether or not two variables have the same ID or the same memory locations


num1 = 20
num2 = 80
if num is num2 :
    print("Num1 has same id as num2")

else:
    print("Num2 has different id than num1")



if num1 is not num2 :
    print("Num1 has different id than num2")


else:
    print("Num1 has same id as num2")



# TODO: Printing Value of Variables and String Formatting


num3 = 45
num4 = "Rohit Sharma"

print(num4, "Jersey no is", num3)


# Printing using string concatenation


print(num4 + " - " + str(num3))


# Printing using Formating

name = "Rahul"
Age =  " 20 "
print("My name is {} and i am {} years old".format(name,Age))


print(f"My name is {name} and i am {Age} years old")

# Using the formating tag, u can directly add variables into the strings to print them directly without any commas or any such other things


# TODO: Keyword Arguments Formating

cric = "Virat"
jersey = 18
print("I am {c} Kohli and i wear jersey no {j}".format(c = cric,j = jersey))
# Newly defined arguments always first while formating the arguments




# TODO: Formating using positioning

print("I am {0} and i wear jersey no {1}".format(cric,jersey))




tammudu = "Varun"
bestfrnd = "niven"

print("My name is {} and my bestfriend is {}".format(tammudu,bestfrnd))













