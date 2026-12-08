class Solution:
    def reverseBits(self, n: int) -> int:
        res = 0

        for i in range(32):
            bit = (n >> i) & 1
            res = res | (bit << (31 - i))
        
        return res

    # TC: O(1) - Always performs exactly 32 iterations.
    # SC: O(1) - Uses constant extra space.
        