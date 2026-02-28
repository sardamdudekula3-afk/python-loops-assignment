import numpy as np
import time

# ==============================
# Task 1: Create an Array and Basic Math
# ==============================

print("----- Task 1: Temperature Conversion -----")

temps_celsius = np.array([22, 25, 28, 24, 26])
temps_fahrenheit = temps_celsius * 1.8 + 32
avg_fahrenheit = round(np.mean(temps_fahrenheit), 1)

print("Celsius:", temps_celsius)
print("Fahrenheit:", temps_fahrenheit)
print("Average Fahrenheit:", avg_fahrenheit)


# ==============================
# Task 2: Array Shape and Statistics
# ==============================

print("\n----- Task 2: Array Shape and Statistics -----")

scores = np.array([85, 90, 78, 92, 88, 76, 95, 82, 89, 91, 87, 84])

print("Shape:", scores.shape)
print("Total elements:", scores.size)

highest = np.max(scores)
lowest = np.min(scores)
range_value = highest - lowest

print("Highest score:", highest)
print("Lowest score:", lowest)
print("Range:", range_value)


# ==============================
# Task 3: Performance Comparison
# ==============================

print("\n----- Task 3: Performance Comparison -----")

np_array = np.arange(1, 50001)
py_list = list(range(1, 50001))

# NumPy timing
start = time.time()
np_sum = np.sum(np_array)
np_time = time.time() - start

# Python timing
start = time.time()
py_sum = sum(py_list)
py_time = time.time() - start

speed = py_time / np_time

print("NumPy sum:", np_sum)
print("Python sum:", py_sum)
print("NumPy time: {:.4f} seconds".format(np_time))
print("Python time: {:.4f} seconds".format(py_time))
print("NumPy is {:.1f}x faster".format(speed))
