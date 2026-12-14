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

password = 'admin120'
paswrd = input('enter your password : ')
if password == paswrd:
    print('valid password')
else:
    print('invalid password')

19. Determine whether salary is taxable or not.

salary = int(input('enter your salary (in lacs) :'))
if salary >= 4:
    print('salary is taxable')
else:
    print('salary is not taxable')
    
20. Check whether a number is greater than 50 or not.
num = int(input('enter your num :'))
if num > 50 :
    print('number is greater than 50')
else:
    print('number is smaller than 50')
---------------------------------------------------------------------------------------------------------
C. Python NESTED IF–ELSE
21. Find the largest of three numbers.
a = 12
b=40
c =100
if a>b and a>c:
    print('a is greater ')
elif b>c:
    print('b is grater')
else :
    print('c is greater')

22. Check whether a number is positive, negative, or zero.

num = int(input('enter your number :'))
if num > 0:
    print('positive')
elif num == 0:
    print('zero')
else:
    print('negative')

23. Assign grades:
●
A → marks ≥ 90
●
B → marks ≥ 75
●
C → marks ≥ 60
●marks ≥ 75
Fail → below 60

marks = int(input('enter your marks :'))
if marks >= 90:
    print('grade = "A"')
elif marks >= 75:
    print('grade = "B"')
elif marks >= 60:
    print('grade = "C"')
else :
    print('Fail')

24. Check whether a triangle is equilateral, isosceles, or scalene.
a = int(input('enter length of side1 :'))
b = int(input('enter length of side 2 :'))
c = int(input('enter length of side 3 :'))

if a == b ==c:
    print('equilateral triangle')
elif a== b or b== c or a == c:
    print('isoscles triangle')
else:
    print('scalene triangle')

25. Check whether a character is uppercase, lowercase, digit, or special character.
ch = input('enter your character :')
if 'A' <= ch <= 'Z':
    print('Uppercase')
elif 'a' <=ch <= 'z':
    print('lower case')
elif '0' <=ch <= '9':
    print('digit')
else :
    print('special character')

26. Calculate electricity bill using slab-wise rates.

bill = int(input('enter your bill :'))
if bill > 1500:
    print('tax = ',(20*bill )/100)
elif bill <= 1500 and bill > 1000 :
    print('tax = ',(15*bill )/100)
else :
    print('tax = ',(10*bill )/100)

27. Validate login using username and password.
user_name = "Aditya"
password = "aditya421"

user_name1 = input("enter your user name: ")
pswrd = input("enter your password: ")

if user_name == user_name1 and password == pswrd:
    print("logged in")
elif user_name != user_name1 and password != pswrd:
    print("both are incorrect")
elif user_name != user_name1:
    print("incorrect user name")
else:
    print("incorrect password")

28. Check student result using marks of 3 subjects
a = int(input('enter  your marks of subject 1 :'))
b = int(input('enter  your marks of subject 2 :'))
c = int(input('enter  your marks of subject 3 :'))

if a+b+c > 260:
    print("A")
else :
    if a+b+c > 210:
        print("B")
    else:
        if a+b+c > 160:
            print("C")
        else :
            print("do better")
29. Find the second largest number among three numbers.
a = 100
b = 20
c = 900

if (b <= a <= c) or (c <= a <= b):
    print("a is second largest")
elif (a <= b <= c) or (c <= b <= a):
    print("b is second largest")
else:
    print("c is second largest")


30. Check loan eligibility using age, salary, and credit score.

salary = int(input('enter your salary (in lacs):'))
credit_score = int(input('credit_score (0- 1000):'))

if age > 18 :
    if salary > 4:
        if credit_score > 400:
            print('eligible for loan')
else :
    print('not eligible')

--------------------------------------------------------------------------------------------------------------
D. Python ELIF (Multiple Conditions)
31. Print day name using day number (1–7).
day = int(input("enter your day in number : "))
if day == 1:
    print('sunday')
elif day == 2:
    print("monday")
elif day ==3 :
    print('tuesday')
elif day == 4:
    print('wednesday')
elif day == 5:
    print('thursday')
elif day == 6:
    print('friday')
elif day == 7:
    print('saturday')
else:
    print('invalid input')

32. Print month name using month number.

month = int(input("enter your month in number : "))
if month == 1:
    print('january')
elif month == 2:
    print("febuary")
elif month ==3 :
    print('march')
elif month == 4:
    print('april')
elif month == 5:
    print('may')
elif month == 6:
    print('june')
elif month == 7:
    print('july')
elif month == 8:
    print('august')
elif month == 9:
    print('september')
elif month == 10:
    print('october')
elif month == 11:
    print('november')
elif month == 12:
    print('december')
else:
    print('invalid input')

33. Display grade based on percentage.
marks = int(input('enter your marks in percentage : '))
if marks >= 90:
    print('grade = "A"')
elif marks >= 75:
    print('grade = "B"')
elif marks >= 60:
    print('grade = "C"')
else :
    print('Fail')

34. Display bonus percentage based on experience years.
exp = int(input('enter your number of exp :'))
if exp < 5:
    print('bonus 10 %')
elif exp <=10:
    print('bonus 20% ')
elif exp <= 15:
    print('bonus 25%')
elif exp <=  20:
    print('bonus 30%')
else :
    print('bouse 40%')

35. Identify traffic signal meaning.

colour = input('enter traffic colour :')

if colour == 'red':
    print('you have to stop the car')
elif colour == 'yellow':
    print('wait for the colour to turn red')
elif colour == 'green':
    print('go')
else :
    print('invalid input')

36. Categorize temperature as Cold / Warm / Hot.
if temp < 20:
    print("Cold")
elif temp <= 30:
    print("Warm")
else:
    print("Hot")

37. Categorize employee based on salary range.
salary = float(input("Enter employee salary: "))

if salary < 0:
    print("Invalid salary")
elif salary < 25000:
    print("Category: Low / Entry Level")
elif salary <= 60000:
    print("Category: Medium / Mid Level")
else:
    print("Category: High / Senior Level")

38. Print discount percentage based on purchase amount.amount = float(input("Enter purchase amount: "))

if amount < 0:
    print("Invalid purchase amount")
elif amount < 1000:
    discount = 0
elif amount < 5000:
    discount = 10
elif amount < 10000:
    discount = 20
else:
    discount = 30

if amount >= 0:
    print(f"Discount Percentage: {discount}%")

39. Identify number type: single-digit / double-digit / multi-digit.
number = int(input('Enter a number: '))


if n <= 9:
    print('Single-digit')
elif n <= 99:
    print('Double-digit')
else:
    print('Multi-digit')

40. Assign performance rating: Poor / Average / Good / Excellent.
score = float(input("Enter performance score (0-100): "))

if score < 0 or score > 100:
    print("Invalid score")
elif score < 50:
    print("Performance Rating: Poor")
elif score < 70:
    print("Performance Rating: Average")
elif score < 85:
    print("Performance Rating: Good")
else:
    print("Performance Rating: Excellent")
----------------------------------------------------------------------------------------------
E. Python COMPLEX CONDITIONS (AND / OR / NOT)
41. Check whether a number is divisible by 5 and 11.

num = int(input("enter your number : "))
if num%5==0 and num %11==0:
    print('divisible by both')
else :
    print('not divisible by both')

42. Check if a person is eligible for loan:
●
age ≥ 21
●
salary ≥ 25,000
●
credit score ≥ 700

age = int(input("Enter age: "))
salary = float(input("Enter salary: "))
credit_score = int(input("Enter credit score: "))

if age >= 21 and salary >= 25000 and credit_score >= 700:
    print("Eligible for loan")
else:
    print("Not eligible for loan")

43. Validate login using username AND password.
# Stored valid credentials
stored_username = "admin"
stored_password = "password123"

username = input("Enter username: ")
password = input("Enter password: ")

if username == stored_username and password == stored_password:
    print("Login successful")
else:
    print("Invalid username or password")

44. Check student pass condition:
●
All subjects ≥ 40
●
Average ≥ 50

sub1 = float(input("Enter marks for Subject 1: "))
sub2 = float(input("Enter marks for Subject 2: "))
sub3 = float(input("Enter marks for Subject 3: "))

average = (sub1 + sub2 + sub3) / 3

if sub1 >= 40 and sub2 >= 40 and sub3 >= 40 and average >= 50:
    print("Pass")
else:
    print("Fail")
    

45. Check if a number lies between 10 and 100.
num = float(input("Enter a number: "))

if num >= 10 and num <= 100:
    print("The number lies between 10 and 100")
else:
    print("The number does not lie between 10 and 100")

48. Check whether an email format is valid.
email = input("Enter your email: ")

if "@" in email and "." in email and " " not in email:
    print("Valid email format")
else:
    print("Invalid email format")
49. Determine insurance eligibility using age, health status, and income.

age = int(input("Enter age: "))
health_status = input("Enter health status (good/poor): ")
income = float(input("Enter annual income: "))

if 18 <= age <= 65 and health_status == "good" and income >= 300000:
    print("Eligible for insurance")
else:
    print("Not eligible for insurance")

50. Check leap year using complete leap year logic.
year = int(input("Enter a year: "))


if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    print(f"{year} is a leap year")
else:
    print(f"{year} is not a leap year")
-------------------------------------------------------------------------------------------------
F. INTERVIEW-LEVEL PYTHON LOGIC QUESTIONS
51. Write a Python program to calculate income tax using slabs.
income = int(input("Enter your income: "))

if income <= 400000:
    print("No tax")
elif income <= 800000:
    tax = (income - 400000) * 0.01
    print(tax)
elif income <= 1200000:
    tax = 4000 + (income - 800000) * 0.15
    print(tax)
else:
    tax = 4000 + 60000 + (income - 1200000) * 0.20
    print(tax)

52. Create an ATM withdrawal program with balance checks.
balance = 100000

function = input('enter what you want to do (withdraw/deposit)')
amt = int(input('enter amt you want to deposit/withdraw :'))

if function == 'withdraw':
    balance-= amt
    print('amt withdrawn . current balance = ',balance)
elif function == "deposit":
    balance += amt
    print('amt deposited . current balance =' , balance)
else:
    print('invalid operation')

53. Check promotion eligibility using experience and performance.
experience = float(input("Enter years of experience: "))
rating = int(input("Enter performance rating (1 to 5): "))

if experience >= 3:
    if rating >= 4:
        print("Eligible for promotion!")
    else:
        print("Not eligible: Performance rating must be 4 or higher.")
else:
    print("Not eligible: Minimum 3 years of experience required.")
    
54. Implement a grading system using nested if–else.
marks = float(input("Enter your marks (0 to 100): "))

if marks < 0 or marks > 100:
    print("Invalid marks! Please enter a value between 0 and 100.")
else:
    if marks >= 90:
        print("Grade: A+")
    else:
        if marks >= 80:
            print("Grade: A")
        else:
            if marks >= 70:
                print("Grade: B")
            else:
                if marks >= 60:
                    print("Grade: C")
                else:
                    if marks >= 50:
                        print("Grade: D")
                    else:
                        print("Grade: F (Fail)")

55. Validate strong password using multiple conditions.

"""
password = input('enter your password : ')
if 'a' <= password <= 'z':
    print('weak password. add at least one capital and one ')
    if 'A'<= password <= "Z":
        print('sadas')
        if "!@#$%^&*()" in password :
            print('strong')
else :
    print('weak')
    
