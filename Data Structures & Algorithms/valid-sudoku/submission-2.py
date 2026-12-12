class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        #we check for the value of each row with the col and row dict 

        #have a dict that stores values for row, and col, and the mini square ones
        #its a 9 x 9 grid 
        seenr = defaultdict(set)
        seenc = defaultdict(set)
        seens = defaultdict(set)

        for r in range(9):
            for c in range(9):
                value = board[r][c]

                #skip blank spaces
                if value == '.':
                    continue

                #check if its in any of the maps at the mapped column and row
                if value in seenr[r] or value in seenc[c] or value in seens[(r // 3, c // 3)]:
                    return False
                #else we add it to the hashset
                seenr[r].add(value)
                seenc[c].add(value)
                seens[(r // 3, c // 3)].add(value)


        return True

