# Prompt the user for the number of Fibonacci numbers to generate.
count = int(input("Enter how many fibonacci numbers you want: "))

# The sequence starts with 0 and 1.
fibonacci_numbers = [0, 1]

# Generate each remaining number by adding the two preceding numbers.
for i in range(count - 2):
    next_number = fibonacci_numbers[-1] + fibonacci_numbers[-2]
    fibonacci_numbers.append(next_number)

# Display the complete Fibonacci sequence.
print(fibonacci_numbers)