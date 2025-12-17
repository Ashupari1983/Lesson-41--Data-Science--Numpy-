import numpy as np

data_type = [("name", "S15"), ("class", int), ("height", float)]

students = np.array([("Alice", 10, 5.3), ("Violet", 11, 5.5), ("Yor", 12, 5.7)], dtype = data_type)

arr = np.array(students, dtype = data_type)

print("Original Array:")
print(arr)

print("Array Sorted According to Height:")
print(np.sort(arr, order = "height"))