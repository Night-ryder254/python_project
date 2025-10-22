# prime_numbers.py
# This script finds and saves all prime numbers between 1 and 250.

def is_prime(num):
    """Check if a number is prime."""
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True


# Generate prime numbers between 1 and 250
primes = [str(n) for n in range(1, 251) if is_prime(n)]

# Display results on screen
print("Prime numbers between 1 and 250:")
print(", ".join(primes))

# Write results to results.txt
with open("results.txt", "w") as file:
    file.write("Prime numbers between 1 and 250:\n")
    file.write(", ".join(primes))

print("\nResults have been saved to results.txt.")
