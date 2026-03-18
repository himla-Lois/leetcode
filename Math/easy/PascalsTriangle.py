#This is from a quest game Q2 - Combinatorics and permutations

import math
from typing import List


class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        list_of_list = []
        row = 0

        for row in range(numRows): 
            current_row = []

            for col in range(row+1):
                current_row.append(math.comb(row, col))
            
            list_of_list.append(current_row)

        return list_of_list
        