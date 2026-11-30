import math_utils

# Temperature conversion
temperature = 30

print("Temperature in Fahrenheit:",
      math_utils.celsius_to_fahrenheit(temperature))


# Grade calculation
scores = [80, 75, 90, 85]

average = math_utils.calculate_average(scores)

print("Average Score:", average)


# Name formatting
name = "Abigail"

print("Formatted Name:",
      math_utils.format_name(name))


# Distance conversion
distance = 10

print("Distance in Miles:",
      math_utils.km_to_miles(distance))