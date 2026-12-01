class Solution:
    def findLength(self, nums1: list[int], nums2: list[int]) -> int:

        dp = [[-1]*len(nums2) for _ in range(len(nums1))]
        ans = 0
        def f(i,j):
            nonlocal ans
            if i>=len(nums1) or j>=len(nums2):
                return 0
            if dp[i][j]!=-1:
                return dp[i][j]
            if nums1[i] == nums2[j]:
                dp[i][j] = 1 + f(i+1,j+1)
                if dp[i][j]>ans:
                    ans = dp[i][j]
            else:
                dp[i][j] = 0
            
            return dp[i][j]
        for i in range(len(nums1)):
            for j in range(len(nums2)):
                f(i,j)
        return ans
