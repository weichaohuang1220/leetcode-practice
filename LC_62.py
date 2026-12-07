import numpy as np
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # dynamic programming
        # dp means the total number of unique routes

        dp = [[0] * n for _ in range(m)]

        for i in range(m):
            dp[i][0] = 1
        for i in range(n):
            dp[0][i] = 1

        for i in range(1, m):
            for j in range(1, n):
                dp[i][j] = dp[i - 1][j] + dp[i][j - 1]

        return dp[m - 1][n - 1]

if __name__ == '__main__':
    a = np.float16(10000)
    b = np.float16(-10000)
    c= np.float16(1)
    print((a+b)+c)#1.0
    print(a+(b+c))#0.0



