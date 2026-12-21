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


19. Write a Python program to find missing numbers in a given list of consecutive integers.
l = [10,11,13,14,15]
start = l[0]
end = l[-1]
for i in range(start,end+1):
    if i not in l:
        print(i)

20. Write a program to perform element-wise addition of two lists.

l = [10,11,13,14,15]
l2 = [12,23,45,5,56]
l3 = []
for i in range (0,len(l)):
    new = l[i] + l2[i]
    l3.append(new)

print(l3)

21. Write a Python program to find the longest increasing subsequence in a list.

l2 = [12, 23, 24, 25, 45, 5, 56]
current = [l2[0]]
longest = []

for i in range(len(l2) - 1):
    if l2[i] < l2[i + 1]:
        current.append(l2[i + 1])
    else:
        if len(current) > len(longest):
            longest = current
        current = [l2[i + 1]]


if len(current) > len(longest):
    longest = current

print(longest)

22. Write a program to group elements based on frequency.






-----------------------------------------------------------------------------------------------------------
Python Programming Questions – TUPLE
Basic Level
23. Write a Python program to create a tuple and print its elements.


t = (1,4,3,5)
print(t)
    
24. Write a program to find the length of a tuple.

t = (1,4,3,5)
print(len(t))

25. Write a program to find the maximum and minimum element in a tuple.
t = (1,4,3,5)
print(min(t))
print(max(t))

26. Write a program to convert a tuple into a list.
t = (1,4,3,5)
l = list(t)
print((l))


27. Write a program to check if an element exists in a tuple.
t = (10, 20, 30, 40, 50)
target = 30

if target in t:
    print(f"{target} exists in the tuple")
else:
    print(f"{target} does not exist in the tuple")
    
28. Write a program to count occurrences of an element in a tuple.

t = (10, 20, 30, 20, 40, 20, 50)
target = 20
count = 0

for item in t:
    if item == target:
        count += 1

print(f"{target} appears {count} times")


Intermediate Level
29. Write a program to slice a tuple and display the result.
# Sample tuple
t = (10, 20, 30, 40, 50, 60, 70)

# 1. Basic slice (index 1 up to, but not including, index 4)
print("Index 1 to 4:", t[1:4])

# 2. Slice from the beginning up to index 3
print("First 3 elements:", t[:3])

# 3. Slice from index 3 to the end
print("From index 3 onward:", t[3:])

# 4. Slice using negative indices (last 3 elements)
print("Last 3 elements:", t[-3:])

# 5. Slice with a step (every 2nd element)
print("Every 2nd element:", t[::2])

# 6. Reverse the tuple
print("Reversed tuple:", t[::-1])




30. Write a program to find repeated elements in a tuple.
t = (10, 20, 30, 20, 40, 20, 50)
n = len(t)
t2 = ()
for i in range(0,n):
    if t[i] not in t2 :
        t2 = t2 + (t[i],)
       
print(t2)  


31. Write a program to merge two tuples.
t = (10, 20, 30, 20, 40, 20, 50)
t2 = (12,4,6,3,7,23,45,53)
t3 = (t+t2)
print(t3)

32. Write a program to unpack elements of a tuple into variables.
t = (10, 20, 30)
a, b, c = t

print("a =", a)
print("b =", b)
print("c =", c)


33. Write a Python program to sort a tuple.
t = (40, 10, 50, 20, 30)
sorted_t = tuple(sorted(t))

print(sorted_t)


34. Write a program to convert a list of tuples into a dictionary.
pairs = [("a", 1), ("b", 2), ("c", 3)]
result = {}

for key, value in pairs:
    result[key] = value
print("Dictionary:", result)


Advanced Level
35. Write a program to find the index of an element in a tuple.
t = (40, 10, 50, 20, 30)
element = 10
if element in t:
    print(t.index(element))
else:
    print('item doesnt exist')


36. Write a program to remove an element from a tuple (without directly modifying it).
t = (10,20,50,18,60)
t2 = list(t)
t2.remove(20)
t3 = tuple(t2)
print(t3)

37. Write a program to find common elements between two tuples.
t = (10,20,50,18,60)
t2 = list(t)
t2.remove(20)
t3 = tuple(t2)
print(t3)
  

38. Write a Python program to check if a tuple is a palindrome.
t = (10,20,30,20,10)
left = 0
right = len(t)-1
is_palindrome = True
while left < right :
    if t[left] != t[right]:
        is_palindrome = False
        break
    else:
        left +=1
        right -=1
if  is_palindrome == True:
    print("number is palindrome")
else:
    print("number is not palindrome")

39. Write a program to find the element with maximum frequency in a tuple.
t = (10, 20, 30, 20, 10)
left = 0
right = len(t)-1
is_palindrome = True
while left < right :
    if t[left] != t[right]:
        is_palindrome = False
        break
    else:
        left +=1
        right -=1
if  is_palindrome == True:
    print("number is palindrome")
else:
    print("number is not palindrome")
        

40. Write a program to create a nested tuple and access its elements.
t = (12, 13, (13, 16, 17), 17)

for item in t:
    if isinstance(item, tuple):
        for inner_item in item:
            print(inner_item)
    else:
        print(item)


"""

        

  






 
























    

