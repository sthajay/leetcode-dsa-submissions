class Solution:
    def hammingWeight(self, n: int) -> int:
        # Optimal Solution
        res = 0
        while n:
            n = n & (n - 1)
            res += 1
        
        return res
        # TC: O(k), where k is the number of set bits (1s).
        #     O(1) for a fixed 32-bit integer.
        # SC: O(1) - Constant extra space.


        # Brute Force Solution
        res = 0
        while n:
            res += n % 2
            n = n >> 1

        return res
        # TC: O(1) - At most 32 iterations.
        # SC: O(1) - Uses constant extra space.     


        