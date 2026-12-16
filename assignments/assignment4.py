'''
FOR Loop – Programming Questions
1. Write a program to print numbers from 1 to 100.

for i in range(0,101):
    print(i)

2. Write a program to print all even numbers between 1 and 50.

for i in range(0,101):
    if i%2 ==0:
        print(i)

3. Write a program to print the sum of first n natural numbers.

n = int(input("enter your number :"))
sum = 0
for i in range(0,n+1):
    sum += i
print(sum)

4. Write a program to print the multiplication table of a given number.

num = int(input("enter you number that you want multiplication table of "))
for i in range(1,11):
    print (num, "x" ,i ,"=" ,i * num)

5. Write a program to print all elements of a list using a for loop.
list = [1,2,3,4,5]
for i in list:
    print(i)

6. Write a program to count the number of vowels in a string.

st = "hello"
count = 0
for i in st:
    count+=1
print(count)

7. Write a program to find the largest number in a list.
arr = [4,7,1]
largest = arr[0]
for i in arr:
    if i>largest:
        largest = i
print(largest)

8. Write a program to print all prime numbers between 1 and 100.

for  i in range (1,101):
    count = 0
    for j in range (1,101):
        if i%j == 0 :
            count+=1
    if count ==2:
        print(i)
9. Write a program to calculate the factorial of a number using a for loop.
num = int(input("enter your number :"))
factorial = 1
for i in range (1,num+1):
    factorial *= i
print(factorial)


10. Write a program to print the reverse of a string using a for loop.

for i in range(-1,-7,-1):
    print(string[i],end = '')
-----------------------------------------------------------------------------------------------------------------
WHILE Loop – Programming Questions
11. Write a program to print numbers from 1 to 50 using a while loop.
i = 1 
while i<=50:
    print(i)
    i+=1

12. Write a program to print all odd numbers between 1 and 50.
i = 1 
while i<=50:
    if i%2 != 0 :
        print(i)
    i+=1

13. Write a program to calculate the sum of digits of a number.
num = 12345
add = 0

while num > 0:
    digit = num % 10   
    add += digit       
    num = num // 10    

print(add)

14. Write a program to reverse a number using a while loop
num = 1234

while num >0:
    digit = num%10
    print(digit , end = '')
    num = num //10

15. Write a program to find the factorial of a number using a while loop.

num = 5
factorial = 1
i = 1

while i <= num:
    factorial *= i
    i += 1

print(factorial)

16. Write a program to keep taking input from the user until the user enters 0.

ad = 1
while ad != 0:
    x = int(input('enter your digit :'))
    ad = x

17. Write a program to find the largest digit in a number.
while number > 0:
    digit = number%10
    if digit > largest:
        largest = digit
    number = number // 10
print(largest)

18. Write a program to check whether a number is a palindrome.

number = 12112
original = number
reversed_num = 0
while number >0:
    digit = number %  10
    reversed_num = reversed_num*10 + digit
    number = number // 10
print(reversed_num)
if reversed_num == original:
    print('plaindrome')
else:
    print('not palindrome')

19. Write a program to print the Fibonacci series up to n terms.
n = int(input("enter number of terms :"))
i = 0
j =1
count = 0
while count<n:
    print(i,end=" ")
    i,j = j,i+j
    count +=1

20. Write a program to implement a number guessing game using a while loop.
number = 8
num = 0

while num!=number:
    num = int(input("enter a number b/w 1 to 10 :"))
    if num > number:
        print("your number is higher")
    elif num < number:
        print('your number is lower')
    else:
        print('you got the right answer')


21. print
1
1 2
1 2 3
1 2 3 4

n = 4
for i in range(1,n+1):
    for j in range(1,i+1):
        print(j,end = '')
    print()

1
2 3
4 5 6
7 8 9 10

n = 5
num =1 
for i in range(1,n):
    for j in range(i):
        print(num,end =" ")
        num+=1
    print()


1
2 2
3 3 3
4 4 4 4
5 5 5 5 5

for i in range(1,6):
    for j in range(i):
        print(i,end =" ")
    print("")


22. Write a program to count the frequency of each character in a string.

string = "abcdaiasd"
counted = ""
i = 0

while i < len(string):
    char = string[i]
    if char not in counted:
        count = 0
        for j in string:
            if j == char:
                count += 1
        print(char, count)
        counted += char
    i += 1

23. Write a program to print all Armstrong numbers between 1 and 1000.
num = 1

while num <= 1000:
    # Find the total number of digits
    digits = len(str(num))
    
    temp = num
    total = 0
    
    # Extract each digit and add its power to total
    while temp > 0:
        digit = temp % 10
        total += digit ** digits
        temp //= 10
        
    # Check if the sum matches the original number
    if total == num:
        print(num)
        
    num += 1

24. Write a program to simulate an ATM menu using a while loop.
balance = 1000  # Starting balance

while True:
    print("\n--- ATM MENU ---")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == '1':
        print(f"Your current balance is: ₹{balance}")

    elif choice == '2':
        amount = float(input("Enter amount to deposit: "))
        if amount > 0:
            balance += amount
            print(f"₹{amount} deposited. New balance: ₹{balance}")
        else:
            print("Invalid amount. Please enter a positive number.")

    elif choice == '3':
        amount = float(input("Enter amount to withdraw: "))
        if amount <= 0:
            print("Invalid amount. Please enter a positive number.")
        elif amount > balance:
            print("Insufficient balance!")
        else:
            balance -= amount
            print(f"₹{amount} withdrawn. Remaining balance: ₹{balance}")

    elif choice == '4':
        print("Thank you for using the ATM. Goodbye!")
        break

    else:
        print("Invalid choice. Please select an option from 1 to 4.")




25. Write a program to find the GCD of two numbers using loops.
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))


x = abs(a)
y = abs(b)

while y != 0:
    remainder = x % y
    x = y
    y = remainder

print(f"The GCD of {a} and {b} is: {x}")

'''
    

    
























