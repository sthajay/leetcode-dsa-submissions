class Solution:
    def hammingWeight(self, n: int) -> int:
        # Brute Force Solution
        res = 0
        while n:
            res += n % 2
            n = n >> 1

        return res
        # TC: O(log n) - Each iteration right-shifts n by 1 bit (divides n by 2).
        # SC: O(1) - Uses only constant extra space.


        