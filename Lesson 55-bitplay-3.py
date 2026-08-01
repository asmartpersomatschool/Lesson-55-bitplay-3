#You will write a single Python file called bitplay-3.py with four PARTs. By the end, running the file swaps two numbers two different ways, shows left shift doubling a number, and divides two numbers without ever using the / operator.
print("--- PART 1: Swap Using Temporary Variable ---")
a = 15
b = 42
print(f"Before swap: a = {a}, b = {b}")
temp = a
a = b
b = temp
print(f"After swap:  a = {a}, b = {b}\n")
print("--- PART 2: Swap Using Bitwise XOR ---")
x = 100
y = 250
print(f"Before swap: x = {x}, y = {y}")
x = x ^ y
y = x ^ y
x = x ^ y
print(f"After swap:  x = {x}, y = {y}\n")
print("--- PART 3: Left Shift Doubling ---")
num = 18
doubled = num << 1
print(f"Original number: {num}")
print(f"Binary representation: {bin(num)}")
print(f"Shifted ({num} << 1):  {doubled} (Binary: {bin(doubled)})\n")
print("--- PART 4: Division Without '/' Operator ---")

def divide(dividend: int, divisor: int) -> int:
    if divisor == 0:
        raise ZeroDivisionError("Division by zero is undefined.")
    negative = (dividend < 0) ^ (divisor < 0)
    abs_dividend = abs(dividend)
    abs_divisor = abs(divisor)
    quotient = 0
    for i in range(31, -1, -1):
        if (abs_dividend >> i) >= abs_divisor:
            quotient += (1 << i)
            abs_dividend -= (abs_divisor << i)
    return -quotient if negative else quotient
num1 = 87
num2 = 7
result = divide(num1, num2)
print(f"Dividing {num1} by {num2}:")
print(f"Quotient (without using '/'): {result}")