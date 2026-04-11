#An ugly number is a positive integer which does not have a prime factor other than 2, 3, and 5.

class Solution:
    def isUgly(self, n: int) -> bool:
        if n <= 0:
            return False

        for p in (2, 3, 5):
            while n % p == 0:
                n //= p

        return n == 1
