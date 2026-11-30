class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        time, fresh = 0, 0
        q = deque()
        
        for r in range(m):
            for c in range(n):
                if grid[r][c] == 1:
                    fresh += 1
                elif grid[r][c] == 2:
                    q.append((r, c))
                
        directions = [[0, -1], [-1, 0], [1, 0], [0, 1]]
        while q and fresh > 0:
            for _ in range(len(q)):
                r, c = q.popleft()

                for dr, dc in directions:
                    row, col = r + dr, c + dc
                    if(
                        row < 0 or row >= m or
                        col < 0 or col >= n or
                        grid[row][col] != 1

                    ):
                        continue
                    
                    grid[row][col] = 2
                    q.append((row, col))
                    fresh -= 1
            
            time += 1
        
        return time if fresh == 0 else -1

        # TC = O(m * n)
        # SC = O(m * n)
        # where m = rows, n = cols

               
        m, n = len(grid), len(grid[0])
        q = deque()
        time, fresh = 0, 0
        
        for r in range(m):
            for c in range(n):
                if grid[r][c] == 1:
                    fresh += 1
                elif grid[r][c] == 2:
                    q.append([r, c])
        
        directions = [[0, -1], [0, 1], [1, 0], [-1, 0]]
        while q and fresh > 0:
            for i in range(len(q)):
                r, c = q.popleft()
                
                for dr, dc in directions:
                    row, col = r + dr, c + dc

                    # If in bounds and fresh, make rotten
                    if(
                        row < 0 or row >= m or
                        col < 0 or col >= n or
                        grid[row][col] != 1
                    ):
                        continue
                    
                    grid[row][col] = 2
                    q.append([row, col])
                    fresh -= 1
            time += 1
        
        return time if fresh == 0 else -1
        
        


        