import math

class Solution:
    def climbStairs(self, n: int) -> int:
        sum = 0

        for k in range(n//2+1):
            sum += math.comb(n-k, k)
        
        return sum

        