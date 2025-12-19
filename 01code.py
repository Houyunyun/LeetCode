# 非迭代方法比较两颗二叉树是否一样
# 两种做法：广度优先遍历（BFS）和深度优先遍历（DFS）

# 定义二叉树的节点类
class TreeNode:
    def __init__(self,val=0,left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

'''
广度优先遍历（BFS）方法
核心思想：
使用队列同时存储两棵树的节点对，然后逐层比较它们的值和结构。
'''
from collections import deque
def isSameTree_BFS(p: TreeNode, q: TreeNode) -> bool:
    queue = deque([(p, q)]) # 初始化队列，存储两棵树的根节点对
    
    while queue:
        node1, node2 = queue.popleft() # 取出当前节点对
        
        if not node1 and not node2:
            continue
        if not node1 or not node2:
            return False
        if node1.val != node2.val:
            return False
        
        queue.append((node1.left, node2.left))
        queue.append((node1.right, node2.right))
    
    return True

'''
深度优先搜索（DFS）方法
核心思想：
使用栈同时存储两棵树的节点对，然后逐层比较它们的值和结构。

'''
def isSameTree_DFS(p:TreeNode, q:TreeNode):
    stack = [(p,q)] # 初始化栈，存储两棵树的根节点对
    while stack:
        node1, node2 = stack.pop() # 取出当前节点对
        
        if not node1 and not node2:
            continue
        if not node1 or not node2:
            return False
        if node1.val != node2.val:
            return False
        
        # 注意：栈是后进先出，先入右子节点对，再入左子节点对（保证遍历顺序与递归DFS一致）
        stack.append((node1.left, node2.left))
        stack.append((node1.right, node2.right))
        

    return True


# # 测试
# p = TreeNode(1, TreeNode(2), TreeNode(3))
# q = TreeNode(1, TreeNode(2), TreeNode(3))
# print(isSameTree_BFS(p, q))  # 输出: True
# print(isSameTree_DFS(p, q))  # 输出: True

from typing import List, Optional

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# 递归方法实现二叉树的中序遍历
'''
核心思想：
中序遍历的核心是：左子树 -> 根节点 -> 右子树。递归方法通过函数调用栈自然地实现了这种遍历顺序。
1. 定义一个递归函数，接受当前节点作为参数。
2. 在递归函数中，首先递归遍历左子树，然后访问当前节点（记录其值），最后递归遍历右子树。
3. 递归的终止条件是当前节点为空。
最终，递归调用完成后，存储节点值的列表即为中序遍历的结果。

时间复杂度和空间复杂度: O(n)，其中 n 是二叉树中的节点数。每个节点都会被访问一次，因此时间复杂度为 O(n)。空间复杂度主要取决于递归调用栈的深度，最坏情况下（例如树退化成链表）空间复杂度为 O(n)，平均情况下（平衡树）空间复杂度为 O(log n)。
'''
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        out = []
        def dfs(node):
            if not node:
                return
            dfs(node.left)
            out.append(node.val)
            dfs(node.right)
        dfs(root)
        return out

# 迭代方法实现二叉树的中序遍历
'''
核心思想：
中序遍历的核心是：左子树 -> 根节点 -> 右子树。迭代方法借助栈来模拟递归调用栈的行为。
1. 初始化一个空栈和一个指向当前节点的指针，初始时指向根节点。
2. 使用一个循环，当当前节点不为空或栈不为空时继续循环：
   - 向左遍历子树：将当前节点压入栈中，并将当前节点指向其左子节点，直到当前节点为空。
   - 弹出栈顶节点：将栈顶节点弹出，访问该节点（记录其值），然后将当前节点指向其右子节点。
3. 重复上述过程，直到栈为空且当前节点为空。 
最终，栈中存储的节点值即为中序遍历的结果。
'''
class SolutionIterative:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        out = [] # 存储遍历结果
        stack = [] # 辅助栈
        current = root # 初始化当前节点为根节点
        
        while current or stack: # 当当前节点不为空或栈不为空时继续循环
            while current: # 遍历左子树
                stack.append(current) # 将当前节点压入栈中
                current = current.left
            current = stack.pop() # 访问节点, pop是栈顶元素
            out.append(current.val) # 记录节点值
            current = current.right # 转向右子树
        
        return out
    
# 测试
# 构建测试二叉树
#       1
#        \
#         2
#        /
#       3
root = TreeNode(1)
root.right = TreeNode(2)
root.right.left = TreeNode(3)       
solution = Solution()
print(solution.inorderTraversal(root))  # 输出: [1, 3, 2]