# This program calculates the height of a rocket at a given time using
# the formula for vertical motion under gravity.

# Input: Ask the user to enter the elapsed time in seconds.
time = float(input("Enter the elapsed time in seconds: "))

# Calculate the intermediate values used by the vertical-motion formula.
half_time = time * 0.5
gravity_velocity = 9.81 * half_time
height = gravity_velocity * half_time + 0.5 * -9.81 * half_time * half_time

# Output: Round the height to three decimal places and display it clearly.
rounded_height = round(height, 3)
print(f"The rocket's height after {time:g} seconds is {rounded_height:.3f} meters.")
