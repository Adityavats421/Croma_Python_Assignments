"""
Python Programming Questions – LIST
Basic Level
1. Write a Python program to create a list of integers and print its elements.
li = []
n = int(input("enter how many number you want to store : "))
for i in range(0,n):
    num = int(input("enter your number : "))
    li.append(num)

print(li)

2. Write a program to find the sum and average of all elements in a list.
li = [1,2,3,7,4]
add = 0
average =0

for i in li:
    add += i
    average = add /len(li)
print(add)
print(average)

3. Write a program to find the largest and smallest element in a list.
li = [1,2,3,7,4]
print(max(li))
print(min(li))


4. Write a Python program to count the number of elements in a list without using len().
list1 = [12,43,62,5,8]
count = 0
for i in list1:
    count+=1
print(count)

5. Write a program to reverse a list without using built-in functions.

"""
list1 = [12,43,62,5,8]
rev =[]
for i in range(-1,-(len(list1))-1,-1):
    rev.append(list1[i])
print(rev)
    

