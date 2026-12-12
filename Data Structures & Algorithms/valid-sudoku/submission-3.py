class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        #use a hashset with a dict
        #have a hashset for each to keep track of row, col, and the little square

        seenc = defaultdict(set)
        seenr = defaultdict(set) 
        seens = defaultdict(set)

        for r in range(9):
            for c in range(9):
                value = board[r][c]


                if value == '.':
                    #skip if we see a period
                    continue

                if value in seenc[c] or value in seenr[r] or value in seens[(r // 3, c // 3)]:
                    return False

                #else we add it to the hashet
                seenc[c].add(value)
                seenr[r].add(value)
                seens[(r // 3, c // 3)].add(value)

        return True