#8. Rotate a list left and right by given positions.
def rotate_left(lst, positions):
    return lst[positions:] + lst[:positions]
def rotate_right(lst, positions):
    return lst[-positions:] + lst[:-positions]
numbers = [1, 2, 3, 4, 5, 6]
left_rotated = rotate_left(numbers, 2)
right_rotated = rotate_right(numbers, 2)
print("Original list:", numbers)
print("Left rotated by 2:", left_rotated)
print("Right rotated by 2:", right_rotated)
