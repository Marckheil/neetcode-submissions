class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows, cols = len(grid), len(grid[0])
        neighbors = [(1,0), (-1,0), (0,1), (0,-1)]
        count = 0


        def dfs(r, c):
            grid[r][c] = "0"
            for dr, dc in neighbors:
                nr, nc = r + dr, c + dc
                if min(nr, nc) < 0 or nr >= rows or nc >= cols or grid[nr][nc] == "0":
                    continue
                else:
                    dfs(nr, nc)


        for r in range(rows):
            for c in range(cols):
                if grid[r][c]=="1":
                    dfs(r, c)
                    count += 1

        return count

        