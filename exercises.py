def calculate_area_triangle(base, height):
    return (base * height) / 2

print('Exercise 1:', calculate_area_triangle(10, 5))


def simple_interest(principal, rate, time):
    return (principal * rate * time) / 100

print('Exercise 2:', simple_interest(1000, 5, 2))


def apply_discount(price, discount):
    return price - (price * discount / 100)

print('Exercise 3:', apply_discount(100, 25))


def convert_temperature(temp, unit):
    if unit == 'C':
        return (temp * 9 / 5) + 32
    elif unit == 'F':
        return (temp - 32) * 5 / 9

print('Exercise 4: Convert 0°C to Fahrenheit:', convert_temperature(0, 'C'))
print('Exercise 4: Convert 32°F to Celsius:', convert_temperature(32, 'F'))


def sum_to(n):
    total = 0

    for num in range(1, n + 1):
        total += num

    return total

print('Exercise 5:', sum_to(6))


def largest(num1, num2, num3):
    return max(num1, num2, num3)

print('Exercise 6:', largest(1, 2, 3))


def calculate_tip(bill, percentage):
    return bill * percentage / 100

print('Exercise 7:', calculate_tip(50, 20))


def product(*args):
    total = 1

    for num in args:
        total *= num

    return total

print('Exercise 8:', product(2, 5, 5))


def basic_calculator(num1, num2, operation):
    if operation == 'add':
        return num1 + num2

    elif operation == 'subtract':
        return num1 - num2

    elif operation == 'multiply':
        return num1 * num2

    elif operation == 'divide':
        return num1 / num2

print('Exercise 9 Result:', basic_calculator(10, 5, "subtract"))