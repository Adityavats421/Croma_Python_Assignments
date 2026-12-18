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
list1 = [12,43,62,5,8]
rev =[]
for i in range(-1,-(len(list1))-1,-1):
    rev.append(list1[i])
print(rev)


6. Write a program to check if an element exists in a list.
l = [2,43,56,7]
ele = 122

if ele in l :
    print('exists')
else :
    print('not exists')

7. Write a Python program to remove duplicate elements from a list.
list1 = [12,34,65,7,54,6,7,7,65]

buffer = []
for  i in range (0,len(list1)):
    if list1[i] not in buffer:
        buffer.append(list1[i])

print(buffer)

8. Write a program to sort a list in ascending and descending order.

list1 = [12,2,35,42,12]
ascend = sorted(list1)
descend = sorted(list1, reverse = True)
print(ascend)
print(descend)

9. Write a program to merge two lists and remove duplicates.
list1 = [12,2,35,42,12]
list2 = [14,6,3,9,67]

list3 = []
list4 =list1 + list2
print(list4)

for i in range(0,len(list4)):
    if list4[i] not in list3:
        list3.append(list4[i])
print(list3)

10. Write a program to find common elements between two lists.
list1 = [12,2,35,42,12]
list2 = [14,12,3,9,67]

common = []
for i in range(0,len(list1)):
    if list1[i] in list2 and list1[i] not in common :
        common.append(list1[i])

print('common element: ',common)

11. Write a program to split a list into even and odd numbers.
list1 = [12,2,5,454,43,5,7]

even = []
odd = []
for item in list1:
    if item %2 == 0:
        even.append(item)
    else:
        odd.append(item)
print("even :" , even)
print("odd :" , odd)

12. Write a program to rotate a list by n positions.
list1 = [12,2,5,454,43,5,7]

n = 4
list2 = []
list2 = list1[n:] + list1[:n]
print(list2)


13. Write a Python program to find the second largest number in a list.
list1 = [1,23,4,56,12,43]

largest = 0
second_largest =0

for num in list1:
    if num > largest :
        second_largest = largest
        largest = num

    elif num > second_largest and num != largest:
        second_largest = num
print(second_largest)

14. Write a program to flatten a nested list.

list1 = [1,[1,4],[34,7],8]
list2 = []
for i in list1:
    if isinstance (i,list):
        for j in i:
            list2.append(j)
    else:
        list2.append(i)
print(list2)

15. Write a program to count frequency of each element in a list.
list1 = [1, 23, 4, 56, 12, 43, 43]
freq = []

for i in list1:
  if i not in freq:
    freq.append(i)
    count = 0
    for j in range(0, len(list1)):  
      if i == list1[j]:  
        count += 1
    print(f"{i}: {count}")

16. Write a program to replace all negative numbers with zero in a list.
l = [1,2,34,-3,-12]

for i in range(0,len(l)):
    if l[i] < 0:
        l[i] = 0
print(l)

17. Write a program to remove all occurrences of a given element from a list.

l = [12,3,45,67,6,67]
l2 = []
for i in range(0,len(l)):
    if l[i] not in l2:
        l2.append(l[i])
print(l2)

18. Write a program to check if a list is a palindrome.

l = [1, 2, 3, 2, 1]

if l == l[::-1]:
    print("Palindrome")
else:
    print("Not a palindrome")

"""



    
        



    






 
























    

