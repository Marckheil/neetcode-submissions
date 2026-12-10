class Solution:
    def numEnclaves(self, grid: List[List[int]]) -> int:
        #the size of a landlocked island that doesnt touch the boundary
        #outer loop- run dfs on each node
        rows, cols = len(grid), len(grid[0])
        neighbors = [(0,1), (0,-1), (1,0), (-1,0)]

        #in dfs, if boundary node -> no count, else count size of node
        def dfs(r, c):
            grid[r][c] = 0
            for dr, dc in neighbors:
                nr, nc = r + dr, c + dc
                if min(nr, nc) < 0 or nr >= rows or nc >= cols or grid[nr][nc] == 0:
                    continue
                else: 
                    dfs(nr, nc)

        for r in range(rows):
            if grid[r][0] == 1:
                dfs(r, 0)
            if grid[r][cols-1]:
                dfs(r, cols-1)
        for c in range(cols):
            if grid[0][c] == 1:
                dfs(0, c)
            if grid[rows-1][c]:
                dfs(rows-1, c)
        count = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    count += 1
        return count if count > 0 else -0

        

            


