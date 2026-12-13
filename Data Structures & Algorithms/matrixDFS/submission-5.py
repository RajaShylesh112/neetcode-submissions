class Solution:
    def countPaths(self, grid: List[List[int]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])
        def dfs(grid , r, c, visit):
            if  r == ROWS or c == COLS or min(r, c) < 0 \
            or (r, c ) in visit or grid[r][c]== 1: 
                return 0 
            if r== ROWS - 1 and c == COLS - 1: 
                return 1 
            visit.add((r, c))
            count = 0 
            count += dfs(grid, r+1 , c, visit)
            count += dfs(grid, r , c+1, visit)
            count += dfs(grid, r-1 , c, visit)
            count += dfs(grid, r , c-1, visit)
            visit.remove((r, c))
            return count 
        visit = set()
        count = dfs(grid, 0, 0, visit)
        return count

               