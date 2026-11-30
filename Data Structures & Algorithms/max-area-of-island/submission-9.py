class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        directions = [(1,0), (0,1), (-1,0), (0,-1)]
        rows, cols = len(grid), len(grid[0])
        max_area = 0

        """
        For each node visited mark it as visited to prevent infinite recursion
        We need to ensure that the boundaries set
        each neighbouring dfs is going to return an area and we want the maximum of that area
        """

        def dfs(r,c):
            grid[r][c] = 0
            area = 1

            for dr, dc in directions:
                nr , nc = dr + r, dc + c

                if nr < 0 or nr >= rows or nc < 0 or nc >= cols:
                    continue
                
                if grid[nr][nc] == 0:
                    continue
                
                area += dfs(nr,nc)
            
            return area
            
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    max_area = max(max_area, dfs(r,c))
        
        return max_area