class Solution:
    def exist(self, board, word) :
        n = len(word) - 1
        r, c = len(board), len(board[0])
        visited = set()

        def dfs(x, y, i):
            if i == len(word):
                return True
            if x < 0 or y < 0 or x >= r or y >= c or (x,y) in visited or word[i] != board[x][y]: return False
            visited.add((x,y))
            res = (dfs(x + 1, y , i + 1) or dfs(x , y + 1 , i + 1) or dfs(x - 1, y , i + 1) or dfs(x , y - 1 , i + 1) )
            visited.remove((x,y))
            print(visited)
            return res
        for i in range (r):
            for  j in range(c):
                if (dfs(i, j , 0)): return True
        return False
board1 = [
  ["A","B","C","E"],
  ["S","F","C","S"],
  ["A","D","E","E"]
]

print(Solution().exist(board1, "ABCCED"))  # ✅ True
print(Solution().exist(board1, "SEE"))     # ✅ True
print(Solution().exist(board1, "ABCB"))    # ❌ False
