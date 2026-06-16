#List Comprehension

numbers = [1,2,3,4,5,6,7,8,9,10]

even_numbers = [num for num in numbers if num %2 ==0]

print(even_numbers)


#Dictionary Comprehension

squares = {num: num **2 for num in range (1,6)}

print (squares)

#Lambda Function
data =[('a',3),('b',1),('c',2)]
sorted_data = sorted(data, key=lambda x: x[1])

print(sorted_data)

# map()

words = ['apple','banana','mango','orange']

upper_words = list(map(str.upper, words))

print(upper_words)

#Filter ()



words = ["cat", "apple", "dog", "banana", "car"  ,"elephant", "fish", "grape", "hat","strawberry"]

long_words = list(filter(lambda x: len(x) > 4, words))

print(long_words)

#Read txt File


with open("sample.txt", "r") as file:
    lines = file.readlines()

line_count = len(lines)
word_count = sum(len(line.split()) for line in lines)

print("Lines:", line_count)
print("Words:", word_count)

#read csv file

#  Read CSV

import csv

with open("sample.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        if int(row["salary"]) > 30000:
            print(row)


#CSV cleaning


import csv

with open("messy.csv", "r") as infile, \
     open("cleaned.csv", "w", newline="") as outfile:

    reader = csv.reader(infile)
    writer = csv.writer(outfile)

    header = next(reader)
    writer.writerow(header)

    for row in reader:

        row = [value.strip().lower() for value in row]

        if "" in row:
            continue

        writer.writerow(row)

print("Data cleaned successfully")

#Error Handling

# Task 7 - Error Handling

try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    result = num1 / num2

    print("Result:", result)

except ZeroDivisionError:
    print("Cannot divide by zero")

except ValueError:
    print("Please enter valid numbers")

finally:
    print("Program completed")