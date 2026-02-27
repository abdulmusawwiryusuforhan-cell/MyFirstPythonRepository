# Function to check if a number is prime
def is_prime(n):
    # Prime numbers must be greater than 1
    if n <= 1:
        return False
    # Check for factors from 2 up to the square root of n
    # We only need to check up to the square root for efficiency
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

# List to store the found prime numbers
prime_numbers = []

# Iterate through numbers from 1 to 100
# range(1, 101) includes 1 and goes up to (but not including) 101
for number in range(1, 1001):
    if is_prime(number):
        prime_numbers.append(number)

# Print the final list of prime numbers
print("The prime numbers from 1 to 100 are:")
print(prime_numbers)
