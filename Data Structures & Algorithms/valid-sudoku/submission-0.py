class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        seenr = set()
        seenc = set()
        seens = set()

        for r in range(9):
            for c in range(9):
                digit = board[r][c]
                if digit == ".":
                    continue
                
                elif (r, digit) in seenr or (c, digit) in seenc or (r //3, c//3, digit) in seens:
                    return False

                else:
                    seenr.add((r, digit))
                    seenc.add((c, digit))
                    seens.add((r //3, c //3, digit))

        return True
