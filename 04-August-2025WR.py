#Create a dictionary of a student's name, age, and grade. Print the dictionary.
student1={'name':'Ali','age':'15','grade':'B'}
student2={'name':'khizar','age':'17','grade':'A'}
print(student2)
#-----------------------
# Access and print the value of the 'age' key from the dictionary.
student1={'name':'Ali','age':'15','grade':'B'}
student2={'name':'khizar','age':'17','grade':'A'}
print(student2['age'])
#---------------------
#Add a new key 'subject' with value 'Math' to the dictionary.
student1={'name':'Ali','age':'15','grade':'B'}
student2={'name':'khizar','age':'17','grade':'A'}
student2['subject']='Math'
print(student2)
#-------------------------
#Update the value of 'grade' from 'A' to 'A+'
student1={'name':'Ali','age':'15','grade':'B'}
student2={'name':'khizar','age':'17','grade':'A'}
student2['grade']='A+'
print(student2)
#--------------------------
#) Delete the 'age' key from the dictionary.
student1={'name':'Ali','age':'15','grade':'B'}
student2={'name':'khizar','age':'17','grade':'A'}
del student1['age']
print(student1)
#----------------------------
# Check if 'subject' key exists in the dictionary.
student1={'name':'Ali','age':'15','grade':'B'}
student2={'name':'khizar','age':'17','grade':'A'}
if 'subject' in student1:
    print("Key 'subject' exists.")
else:
    print("Key 'subject' does not exist.")

#--------------------------
# Print all keys and values in the dictionary using a loop.
student1 = {'name': 'Ali', 'age': '15', 'grade': 'B'}
student2 = {'name': 'khizar', 'age': '17', 'grade': 'A'}
students = [student1, student2]
for key, value in student1.items():
    print(key, ":", value)
print(student1)
#--------------------------
# Create a dictionary from two lists:
#keys = ['a', 'b', 'c']
#values = [1, 2, 3]
                            # Output: {'a': 1, 'b': 2, 'c': 3}
keys = ['a', 'b', 'c']
values = [1, 2, 3]
combined_dict = dict(zip(keys, values))
print(combined_dict)
#---------------
#Count the number of times each character appears in a string using a dictionary.
#text = "apple"
# Output: {'a': 1, 'p': 2, 'l': 1, 'e': 1}      
text = "apple"
char_count = {}

for char in text:
    if char in char_count:
        char_count[char] += 1
    else:
        char_count[char] = 1

print(char_count)
#-------------------------
# Merge two dictionaries:
#dict1 = {'a': 1, 'b': 2}
#dict2 = {'c': 3, 'd': 4}
# Output: {'a': 1, 'b': 2, 'c': 3, 'd': 4}
dict1 = {'a': 1, 'b': 2}
dict2 = {'c': 3, 'd': 4}
merged = {**dict1, **dict2}
print(merged)
#--------------------
#Find the key with the maximum value in a dictionary:
#marks = {'Umar': 88, 'Usman': 92, 'Ali': 85} 
# Output: 'Usman'
marks = {'Umar': 88, 'Usman': 92, 'Ali': 85}
topper = max(marks, key=marks.get)
print(topper)
#--------------
#Invert a dictionary (swap keys and values):
#d = {'a': 1, 'b': 2}
# Output: {1: 'a', 2: 'b'}  
d = {'a': 1, 'b': 2}
inverted = {value: key for key, value in d.items()}
print(inverted)
#------------------------
#Write a program to count word frequency in a sentence using a dictionary
#sentence = "hello world hello"
# Output: {'hello': 2, 'world': 1}
sentence = "hello world hello"
words = sentence.split()
word_count = {}
for word in words:
    word_count[word] = word_count.get(word, 0) + 1

print(word_count)
#--------------------
#Group names by their first letter using dictionary:
#names = ['Ali', 'Ahmed', 'Sam', 'Sami', 'Zain'] 
# Output: {'A': ['Ali', 'Ahmed'], 'S': ['Sam', 'Sami'], 'Z': ['Zain']}  
names = ['Ali', 'Ahmed', 'Sam', 'Sami', 'Zain']
grouped = {}
for name in names:
    first_letter = name[0].upper()
    if first_letter not in grouped:
        grouped[first_letter] = []
    grouped[first_letter].append(name)

print(grouped)
#----------------------------------------------------------------------------
