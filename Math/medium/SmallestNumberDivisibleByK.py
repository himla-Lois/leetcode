# Problem 1015

class Solution:
    def smallestRepunitDivByK(self, k: int) -> int:
        if k % 2 == 0 or k % 5 == 0:
            return -1  # divisible by 2 or 5

        r = 1
        length = 1

        while r % k != 0:
            r = (r * 10 + 1) % k
            length += 1

        return length