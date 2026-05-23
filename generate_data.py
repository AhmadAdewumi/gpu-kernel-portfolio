import csv
import random

def _generate_random_numbers():
    return [[random.randint(1, 1000)] for _ in range(1_000_000)]

with open('data.csv', 'w', newline='') as file:
    writer = csv.writer(file)

    numbers = _generate_random_numbers()
    writer.writerow(["value"])
    writer.writerows(numbers)