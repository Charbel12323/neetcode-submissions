class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        """
        Minimum number of minutes for all bananas to get eaten
        We have multiple sources of rottern bananas
        If we start at each fresh banana, and then run BFS we can find the number of minutes it would take to get rotten, but then we would need to run it for each fresh banana and then get the max value
        That's way too complex

        Rather we can start at the rotten sources
        And build outwards and each miniute represnt all the rotten fruites currently in place getting distributed
        """

        directions = [(1,0), (-1,0), (0,1), (0,-1)]
        rows, cols = len(grid), len(grid[0])
        fresh = 0
        queue = deque()
        time = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    fresh += 1
                if grid[r][c] == 2:
                    queue.append((r,c))

        """
        we can always have an empty queue but it doesnt mean that there are no longer any fresh fruites. We can only return time if have == fresh or fresh > 0
        """

        while queue and fresh > 0:

            time += 1
            for _ in range(len(queue)):
                rottern_row, rotten_col = queue.popleft()

                for dr, dc in directions:
                    nr, nc = rottern_row + dr, rotten_col + dc

                    if nr < 0 or nr >= rows or nc < 0 or nc >= cols:
                        continue
                    
                    if grid[nr][nc] != 1:
                        continue
                    
                    fresh -= 1
                    grid[nr][nc] = 2
                    queue.append((nr,nc))

        return time if fresh == 0 else -1