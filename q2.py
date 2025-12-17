#Count occurrences of an element in a list.

numbers = input("Enter the list elements separated by spaces: ").split()
numbers = [int(num) for num in numbers]
element = int(input("Enter the element to count: "))
count = numbers.count(element)
print(f"The element {element} occurs {count} times in the list.")
