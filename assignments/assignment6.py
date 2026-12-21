"""
String Programming Questions
Basic
1. Write a program to count the number of vowels in a string.
string = "akadfkjba"
vowels = "aeiou"

count = 0
for  i in string:
    if i in vowels:
        count+=1

        
print(count)

2. Reverse a string without using built-in functions.
string = "akadfkjba"

print(string[::-1])

3. Check whether a string is a palindrome.
text = "madam"
reversed_text = ""

for char in text:
    reversed_text = char + reversed_text

if text == reversed_text:
    print("Palindrome")
else:
    print("Not a palindrome")


4. Count uppercase and lowercase letters in a string.
text = "MadAm"
count1 = 0
count2 = 0

for i in text :
    if "A" <= i  <= "Z":
        count1+=1
    else:
        count2+=1

print(f" capital : {count1}, lowercase {count2} ")
 


5. Replace all spaces in a string with _
text = "hello world python"
result = ""

for char in text:
    if char == " ":
        result += "_"
    else:
        result += char

print(result) 


Intermediate
6. Find the frequency of each character in a string.
text = "programming"
freq = {}

for char in text:
    if char in freq:
        freq[char] += 1
    else:
        freq[char] = 1

print(freq)
# Output: {'p': 1, 'r': 2, 'o': 1, 'g': 2, 'a': 1, 'm': 2, 'i': 1, 'n': 1}


7. Remove duplicate characters from a string.
8. Find the first non-repeating character in a string.
9. Check if two strings are anagrams.
10. Convert "hello world" → "Hello World" (title case without using .title()).
Tricky
11. Find the longest word in a sentence.
12. Compress a string like "aaabbc" → "a3b2c1".
13. Count words, characters, and digits in a string.
14. Rotate a string left by n positions.
15. Find all substrings of a given string.
"""
 





