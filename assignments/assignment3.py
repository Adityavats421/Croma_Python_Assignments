"""
Python IF (Single Condition)
1. Write a Python program to check if a number is positive.

num= int(input("enter your num"))
if num > 0 :
    print("num is positive")

2. Print "Eligible to vote" if age is 18 or above.

age = int(input('age :'))
if age >= 18:
    print("eligible to vote")
    
3. Check if a number is divisible by 7.
num= int(input("enter your num :"))
if num%7 ==0:
    print("divisible by 7")

4. Print "Pass" if marks are greater than 40.

marks= int(input("enter your marks :"))
if marks>40:
    print("pass")

5. Check if a number is greater than 100.

num= int(input("enter your num"))
if num >100:
    print("greater than 100 :")

6. Display a message if temperature exceeds 45°C.

temp = int(input("what is the temp :"))
if temp > 45:
    print("temp is greater than 45°C ")

7. Check if a string length is more than 8 characters.
string = "aditya"
if len(string)> 8:
    print("longer than 8 char")

8. Print "Logged In" if password matches "admin123"

password = input("enter your password")
if password == "admin123":
    print("logged in")

9. Check if a number is a multiple of 10.
num= int(input("enter your num"))
if num%10 == 0:
    print("num is multiple of 10")

10. Print a warning if balance is below minimum limit.
min_limit = 500
balance = int(input("enter your balance :"))
if balance<min_limit:
            print(f"warning : balance :({balance}) smaller than min_amt :({min_limit})")

--------------------------------------------------------------------------------------------------------
B. Python IF–ELSE (Two Conditions)
11. Check whether a number is even or odd.

num= int(input("enter your num :"))
if num%2 == 0 :
    print("even")
else:
    print("odd")


12. Find the largest of two numbers.

a = 2
b = 4
if a>b :
    print("largest",a)
else:
    print("largest",b)
    
13. Check whether a person is eligible for driving license.

age = 18
if age>=18 :
    print("eligible for driving license")
else:
    print("not eligible")
    
14. Print "Pass" or "Fail" based on marks.
marks = 18
if marks>=40 :
    print("pass")
else:
    print("fail")
    
15. Check whether a number is positive or negative.

num= int(input("enter your num"))
if num >0:
    print('positive'):
else:
    print('negative')
    
16. Check whether a character is a vowel or consonant.

char = "a"
if char in 'aeiou':
    print("vowel")
else:
    print('consonant')
    
17. Check if a year is leap or not.

year = 2024
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print('leap year')
else:
    print('not a leap year')
    
18. Print "Valid Password" or "Invalid Password"
19. Determine whether salary is taxable or not.
20. Check whether a number is greater than 50 or not.

"""


