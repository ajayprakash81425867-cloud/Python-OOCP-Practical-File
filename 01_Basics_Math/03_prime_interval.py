# Program 3: Print all prime numbers in an interval
# Author: Ajay

def is_prime(num):
    if num <= 1:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

def prime_numbers_in_interval(start, end):
    primes = []
    for num in range(start, end + 1):
        if is_prime(num):
            primes.append(num)
    return primes

start = int(input("Enter the start of the interval: "))
end = int(input("Enter the end of the interval: "))
primes = prime_numbers_in_interval(start, end)
print(f"The prime numbers between {start} and {end} are: {primes}")