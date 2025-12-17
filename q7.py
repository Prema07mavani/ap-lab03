#Find common elements between two lists.
list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]

# Using list comprehension
common = [item for item in list1 if item in list2]

print("List 1:", list1)
print("List 2:", list2)
print("Common elements:", common)
