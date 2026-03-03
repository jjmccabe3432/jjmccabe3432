"""Project Euler #3 practice.

Find the largest prime factor of 600851475143.
"""

z = 600851475143
answer = 0
found = False

a = 1
b = 1

while found is False:
    a += 1

    # Only proceed when a is a factor of z.
    if z % a != 0:
        continue

    answer = z // a
    b = 1

    # Check whether answer has any divisors besides 1 and itself.
    while b < answer:
        b += 1

        if b == answer:
            found = True
            break

        if answer % b == 0:
            break

print(f"Largest prime factor: {answer}")
