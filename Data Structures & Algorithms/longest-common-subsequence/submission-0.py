class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        dp = [[0 for j in range(len(text2) + 1)] for i in range(len(text1) + 1)]

        for r in reversed(range(len(text1))):
            for c in reversed(range(len(text2))):
                if text1[r] == text2[c]:
                    dp[r][c] = 1 + dp[r + 1][c + 1]
                else:
                    dp[r][c] = max(dp[r + 1][c], dp[r][c + 1])
        
        return dp[0][0]
        
        # m = length of text1, n = length of text2
        # Time Complexity: O(m * n) - Visit each DP cell once.
        # Space Complexity: O(m * n) - Maintain a 2D DP matrix of size (m + 1) * (n + 1).
        