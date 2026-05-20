from pandas.core.arrays.categorical import factorize_from_iterable
from pandas.core.resample import asfreq  


# TODO: The if statement

num1 =  int(input("Enter a number: "))
num2 = int(input("Enter another number: "))

if num2 != 0 and num1 != 0:
    print(num1/num2)




# TODO: If else conditions

age = int(input("Enter your age: "))
if age >=18:
    print("Eligible to vote")

else:
    print("Not eligible to vote")




 # TODO: Nested IF ELSE
 # Nested if else is used in python when there are more than 2 cases for the logic to work

 # SYNTAX
 # -----------------------------
 # if condition:
 # statement
 #
 # elif condition:
 # statement
 #
 # elif condition:
 # statement
 #
 # elif condition:
 # statement
 #
 # else condition:
 # statement


print("       SCORE CALCULATOR")


score = float(input("Enter your score (0 - 100): "))

if score >= 0 and score <= 100:
    if score >= 90:
        grade = 'A+'
        remark = 'Outstanding!'
    else:
        if score >= 80:
            grade = 'A'
            remark = 'Excellent!'
        else:
            if score >= 70:
                grade = 'B'
                remark = 'Very Good!'
            else:
                if score >= 60:
                    grade = 'C'
                    remark = 'Good'
                else:
                    if score >= 50:
                        grade = 'D'
                        remark = 'Average'
                    else:
                        if score >= 40:
                            grade = 'E'
                            remark = 'Below Average'
                        else:
                            grade = 'F'
                            remark = 'Fail'

    print("\n--- RESULT ---")
    print(f"Score  : {score}")
    print(f"Grade  : {grade}")
    print(f"Remark : {remark}")
    print("=" * 40)

else:
    print("Invalid Score! Please enter a value between 0 and 100.")





print("    STUDENT SCORE CALCULATOR")


marks = float(input("Enter your marks (0 - 100): "))

if marks < 0 or marks > 100:
    result = "Invalid"
    feedback = "Marks must be between 0 and 100"
elif marks >= 90:
    result = "A+"
    feedback = "Outstanding!"
elif marks >= 80:
    result = "A"
    feedback = "Excellent!"
elif marks >= 70:
    result = "B"
    feedback = "Very Good!"
elif marks >= 60:
    result = "C"
    feedback = "Good"
elif marks >= 50:
    result = "D"
    feedback = "Average"
elif marks >= 40:
    result = "E"
    feedback = "Below Average"
else:
    result = "F"
    feedback = "Fail"

print("\n--- YOUR RESULT ---")
print(f"Marks    : {marks}")
print(f"Grade    : {result}")
print(f"Feedback : {feedback}")
print("=" * 40)






