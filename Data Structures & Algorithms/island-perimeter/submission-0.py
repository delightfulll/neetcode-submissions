class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        row, col = len(grid), len(grid[0])
        visit = set()

        def helper(i, j):

            if i >= len(grid) or j >= len(grid[0]) or i < 0 or j < 0 or  grid[i][j] == 0:
                return 1

            if (i,j) in visit:
                return 0

            
            visit.add((i,j))
            perim = helper(i + 1, j)
            perim += helper(i , j + 1)
            perim += helper(i - 1, j)
            perim += helper(i, j - 1)


            return perim

        #find first island to start the perimiter count
        for i in range(row):
            for j in range(col):
                if grid[i][j] == 1:
                    return helper(i, j)
        
        return 0

