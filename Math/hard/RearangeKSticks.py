#problem 1866

class Solution:
    def rearrangeSticks(self, n: int, k: int) -> int:
        MOD = 10**9 + 7
        
        dp = [[0]*(k+1) for _ in range(n+1)]
        dp[0][0] = 1
        
        for i in range(1, n+1):
            for j in range(1, min(i, k)+1):
                dp[i][j] = (
                    dp[i-1][j-1] + 
                    (i-1) * dp[i-1][j]
                ) % MOD
        
        return dp[n][k]

#This was horrendous. You basically needed to do a combinatorial dp (dynamic programming), 
# where you either place the new stick in front of all the others (which creates a new visible stick),
# or you place it somewhere else (which doesn't create a new visible stick).
#  The first case is dp[i-1][j-1], and the second case is (i-1) * dp[i-1][j], since you can place the new stick in any of the i-1 positions between the existing sticks.