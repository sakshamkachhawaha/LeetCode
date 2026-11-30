class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        i = 0
        j = 0
        dp = [[-1]*len(word2) for _ in range(len(word1))]
        def f(i,j):
            if i>=len(word1) or j>=len(word2):
                return 0
            if dp[i][j]!=-1:
                return dp[i][j]
            if word1[i] == word2[j]:
                dp[i][j] = 1 + f(i+1,j+1)
                return dp[i][j]
            else:
                dp[i][j] = max(f(i+1,j),f(i,j+1))
                return dp[i][j]
        x = f(i,j)
        return len(word1)-x + len(word2)-x