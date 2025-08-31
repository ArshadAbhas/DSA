from collections import deque
from typing import Optional, List

# Tree node definition
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def rightSideView(self, root) -> List[int]:
        # lets try bfs for it
        if root is None:
            return []
        q = deque([root])
        lst = []
        while q:
            ll = len(q)
            for i in range(len(q)):
                a = q.popleft()
                if a.left:
                    q.append(a.left)
                if a.right:
                    q.append(a.right)
                if i == ll - 1:
                    lst.append(a.val)

        return lst
    def levels(self,root):
        q = deque([root])
        lst = []
        while q:
            l = []
            for i in range(len(q)):
                a = q.popleft()
                l.append(a.val)
                if a.right:
                    q.append(a.right)
                if a.left:
                    q.append(a.left)
            lst.append(l)
        return lst


# ---- Test run ----
if __name__ == "__main__":
    # Build tree:
    #       1
    #     /   \
    #    2     3
    #     \     \
    #      5     4
    root = TreeNode(1)
    root.left = TreeNode(2)
    root.right = TreeNode(3)
    root.left.right = TreeNode(5)
    root.right.right = TreeNode(4)

    sol = Solution()
    print(sol.rightSideView(root))
    print(sol.levels(root))# Expected: [1, 3, 4]
