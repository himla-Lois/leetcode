
#A self-dividing number is a number that is divisible by every digit it contains.

from typing import List

class Solution:
    def selfDividingNumbers(self, left: int, right: int) -> List[int]:
        selfdivideList = []

        for number in range(left, right + 1):
            if all(d != '0' and number%int(d)==0 for d in str(number)):
                selfdivideList.append(number)

        return selfdivideList
