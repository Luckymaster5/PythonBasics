# Search for prime numbers less than this upper limit.
limit = 10
prime_numbers = []

# Check every number from 2 up to, but not including, the limit.
for number in range(2, limit):
    # Test each possible divisor that is smaller than the number.
    for divisor in range(2, number):
        if number % divisor == 0:
            # A remainder of zero means that the number is composite.
            break
    else:
        # The loop reaches else only if no divisor was found.
        prime_numbers.append(number)

# Display all prime numbers found below the limit.
print(prime_numbers)