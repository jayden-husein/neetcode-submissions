class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row = defaultdict(set)
        col = defaultdict(set)
        sq = defaultdict(set)
        for c in range(len(board)):
            for r in range(len(board[c])):
                curr = board[c][r]

                if curr == ".":
                    continue

                if curr in row[r] or curr in col[c] or curr in sq[(r // 3, c // 3)]:
                    return False
                
                row[r].add(curr)
                col[c].add(curr)
                sq[(r // 3, c // 3)].add(curr)
        
        return True