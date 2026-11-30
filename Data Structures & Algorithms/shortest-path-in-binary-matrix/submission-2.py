class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        n = len(grid)
        q = deque([(0, 0, 1)]) #row, column, length
        visit = set([(0, 0)]) #row, column
        directions = [[0, 1], [1, 0], [0, -1], [-1,0],
                      [1, 1], [-1, -1], [1, -1], [-1, 1]]

        while q:
            r, c, length = q.popleft()
            
            # As it is a square matrix, it can be written as
            # if( r < 0 or r >= n or
            #     c < 0 or c >=n or
            #     grid[r][c] == 1
            # ):
            #     continue

            if (min(r, c) < 0 or max(r, c) >=n or grid[r][c]):
                continue
            
            if r == n - 1 and c == n - 1:
                return length
            
            for dr, dc in directions:
                if (r + dr, c + dc) not in visit:
                    q.append((r + dr, c + dc, length + 1))
                    visit.add((r + dr, c + dc))
            
        return -1

        # TC = O(n ^ 2)
        # SC = O(n ^ 2)
        # where n = number of rows/columns of matrix

        