"""Project Euler #2 practice.

Find the sum of even Fibonacci numbers not exceeding 4,000,000.
"""

a = 1
b = 2
c = 0

even_numbers = []

while a <= 4_000_000:
    if a % 2 == 0:
        even_numbers.append(a)

    c = a + b
    a = b
    b = c

print(f"Sum of even Fibonacci numbers: {sum(even_numbers)}")
