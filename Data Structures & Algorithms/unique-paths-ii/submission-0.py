class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        m = len(obstacleGrid)
        n = len(obstacleGrid[0])
        row = [0] * n
        row[n - 1] = 1

        for r in reversed(range(m)):
            for c in reversed(range(n)):
                if obstacleGrid[r][c]:
                    row[c] = 0
                elif c + 1 < n:
                    row[c] = row[c] + row[c + 1]
        
        return row[0]
        
        # m = number of rows, n = number of columns
        # Time Complexity: O(m * n) - Visit each cell once.
        # Space Complexity: O(n) - Maintain a single DP row of size n.