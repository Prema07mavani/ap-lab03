#Remove duplicates from a list without using set().
numbers = [1, 2, 3, 4, 2, 7, 2, 5, 3, 2]
unique_list = []

for num in numbers:
    if num not in unique_list:
        unique_list.append(num)

print("Original list:", numbers)
print("List after removing duplicates:", unique_list)

