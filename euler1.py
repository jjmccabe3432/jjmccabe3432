"""Project Euler #1 practice.

Find the sum of all natural numbers below 1000 that are divisible by 3 or 5.
"""

# Your list-based approach (works and is easy to understand).
correct_numbers = []
current_number = 3

while current_number < 1000:
    # Use modulo to check if the division has no remainder.
    if current_number % 3 == 0 or current_number % 5 == 0:
        correct_numbers.append(current_number)
    current_number += 1

# Sum every value in the list after the loop finishes.
total_from_list = sum(correct_numbers)
print(f"List approach total: {total_from_list}")


# Slightly more efficient: keep only a running total (no list storage).
running_total = 0
current_number = 3

while current_number < 1000:
    if current_number % 3 == 0 or current_number % 5 == 0:
        running_total += current_number
    current_number += 1

print(f"Running-total approach: {running_total}")
