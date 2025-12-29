temperatures = [22.4, 45.1, 23.6,44.1,32.0]

total = 0

for temp in temperatures:
    total += temp

average = total / len(temperatures)
print("Average temperature:", average)