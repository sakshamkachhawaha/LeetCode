class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:

        dp = [[-1]*len(s) for _ in range(len(s))]
        def f(i,j):
            if j<i:
                return 0
            if dp[i][j] != -1:
                return dp[i][j]
            if s[i]==s[j] and i!=j:
                dp[i][j] = 2 + f(i+1,j-1)
                return dp[i][j]
            if s[i]==s[j] and i==j:
                dp[i][j] = 1 + f(i+1,j-1)
                return dp[i][j]
            else:
                dp[i][j] = max(f(i+1,j),f(i,j-1))
                return dp[i][j]
        return f(0,len(s)-1)