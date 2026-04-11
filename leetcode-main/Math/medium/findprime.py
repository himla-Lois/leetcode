import math
class Solution:
    def countPrimes(self, n: int) -> int: 
        # Counting every prime is a bad idea. We need an algorithm
        # Sieve of Eratosthenes algorith

        A = [True] * n
        for i in range(2, int(math.sqrt(n)) + 1):
            if A[i]:
                j = i * i
                while j < n:
                    A[j] = False
                    j = j + i

        return sum(A[2:]) # returns a list of True and False, we need to count the number of True, which is the number of primes. We start from 2 because 0 and 1 are not prime numbers.
