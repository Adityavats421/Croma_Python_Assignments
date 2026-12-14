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
        
'''

