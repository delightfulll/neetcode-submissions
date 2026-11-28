class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROW, COL = len(grid), len(grid[0])
        visit = set()
        islands = 0
        #if its out of bounds
        def dfs(i, j):
            if i >= len(grid) or j >= len(grid[0]) or i < 0 or j < 0 or grid[i][j] == "0" or (i, j) in visit:
                return 

            #if already in visit skip and dont count
        
            visit.add((i, j))
            dfs(i + 1, j)
            dfs(i, j + 1)
            dfs(i - 1, j)
            dfs(i, j - 1)

        
        for i in range(ROW):
            for j in range(COL):
                #after for the first island, it keeps checking for different places for a one without it being in visit
                if grid[i][j] == "1" and (i, j) not in visit:
                    dfs(i, j)
                    islands += 1

        return islands