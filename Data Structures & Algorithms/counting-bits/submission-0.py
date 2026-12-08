class Solution:
    def countBits(self, n: int) -> List[int]:
        dp = [0] * (n + 1)
        offset = 1

        for i in range(1, n + 1):
            if offset * 2 == i:
                offset = i
            dp[i] = 1 + dp[i - offset]
        
        return dp

        # TC: O(n) - Iterates through numbers from 1 to n.
        # SC: O(n) - Stores n + 1 elements in the dp array.