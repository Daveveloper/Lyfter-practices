user_numbers = input(
    "Enter a list of numbers separated by commas: ").split(",")
target_number = int(input("Enter the target number: "))

numbers_list = []
for num in user_numbers:
    numbers_list.append(int(num))

print(numbers_list)

counter = 0
for number in numbers_list:
    if number == target_number:
        counter += 1

print(
    f"*** The number {target_number} appears {counter} times in the list. ***")

# Validate if the numbers are negative or zero
negative_or_zero = False
for number in numbers_list:
    if number <= 0:
        negative_or_zero = True
        break

if negative_or_zero:
    print(f"*** There's at least one negative or zero ***")
else:
    print("---- There's no negative or zero numbers ----")

# search for the shortest number in the list
shortest_number = numbers_list[0]
for number in numbers_list:
    if shortest_number > number:
        shortest_number = number

print(f"*** The shortest number in the list is: {shortest_number} ***")

grades_list = [10, 20, 30, 40, 50]
average = 0
total = 0
greatest_than_average_list = []

for grade in grades_list:
    total += grade

average = total/len(grades_list)

for grade in grades_list:
    if grade > average:
        greatest_than_average_list.append(grade)

print("\nAVERAGE \n")
print(f"*** The average of the list is: {average} ***")
print(
    f"*** The numbers greater than the average are: {greatest_than_average_list} ***\n\n")

print("WORDS \n")

words_list = []

for i in range(1, 6):
    word = input(f"Enter the {i} word: ").strip()
    words_list.append(word)

largest_words = []
for word in words_list:
    if len(word) > 4:
        largest_words.append(word)

print(f"*** The words with more than 4 letters are: {largest_words} ***")
