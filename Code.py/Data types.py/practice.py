# Using append() puts the whole list inside the list (nested list)
list_a = [1, 2]
list_a.append([3, 4])
print(list_a)  # Output: [1, 2, [3, 4]]

# Using extend() unpacks the items first
list_b = [1, 2]
list_b.extend([3, 4])
print(list_b)  # Output: [1, 2, 3, 4]