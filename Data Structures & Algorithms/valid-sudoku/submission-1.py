class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # check all rows
        for r in range(0, len(board)):
            seen = set()
            for n in board[r]:
                if n == ".":
                    continue
                elif int(n) in seen:
                    return False
                else:
                    seen.add(int(n))

        # check all columns
        for c in range(0, len(board[0])):
            seen = set()
            for r in range(0, len(board)):
                if board[r][c] == ".":
                    continue
                elif int(board[r][c]) in seen:
                    return False
                else:
                    seen.add(int(board[r][c]))
        
        # check sub-boxes
        nums = {} # map box number -> set()

        for r in range(0, len(board)):
            for c in range(0, len(board[0])):
                if board[r][c] == ".":
                    continue

                i = (r // 3) * 3 + (c // 3) # box number
                if i not in nums:
                    nums[i] = set()
                    nums[i].add(int(board[r][c]))
                else:
                    # check for dupe
                    if int(board[r][c]) in nums[i]:
                        return False
                    else:
                        nums[i].add(int(board[r][c]))
        
        return True
                    
