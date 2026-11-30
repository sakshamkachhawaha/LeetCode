class Solution:
    def maxUncrossedLines(self, nums1: list[int], nums2: list[int]) -> int:
        i = 0
        j = 0
        dp = [[-1]*len(nums2) for _ in range(len(nums1))]
        def f(i,j):
            if i>=len(nums1) or j>=len(nums2):
                return 0
            if dp[i][j]!=-1:
                return dp[i][j]
            if nums1[i] == nums2[j]:
                dp[i][j] = 1 + f(i+1,j+1)
                return dp[i][j]
            else:
                dp[i][j] = max(f(i+1,j),f(i,j+1))
                return dp[i][j]
        return f(i,j)