class Solution:
    def climbStairs(self, n: int) -> int:
        if n > 0:
            slideS, slideB = 1, 2
            sums = 0
            for i in range(3, n + 1):
                sums = slideS + slideB
                slideS, slideB = slideB, sums
            if n == 2:
                sums += 2
            elif n == 1:
                sums +=1
            return sums


