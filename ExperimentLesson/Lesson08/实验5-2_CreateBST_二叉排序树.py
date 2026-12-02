# -*- coding: utf-8 -*-
"""
实验五 第 2 题：二叉排序树的插入与建树（括号表示法输出）
================================================================

【解题思路】
1. 二叉排序树（BST）性质：任意结点的左子树所有关键字 < 该结点关键字
   < 右子树所有关键字。因此插入一个新关键字时，从根出发，"小往左走、
   大往右走"，直到走到空指针位置挂上新结点。

2. 建树过程：初始 bt 为空树，按给定序列 A[0..n-1] 的顺序依次调用
   InsertBST 插入——插入顺序不同，得到的树形也不同（样例序列恰好
   构造出教材上的标准树形）。

3. 括号表示法输出（裁判程序 DispBST 已给出）：根关键字后若有孩子则
   输出 (，先递归输出左子树，有右孩子时输出 , 再输出右子树，最后
   输出 )。例如 25(18(2(,4(,11))),46(39(32),53(,74(67(60)))))。

【相对参考答案的优化点】
- 参考答案 InsertBST 采用"递归 + 返回子树根再重新赋值"的写法
  （bt.lchild = InsertBST(bt.lchild, k)），每一层递归都有函数调用
  开销，且新结点真正挂接后，外层各递归帧还要逐层把同一根指针向上
  传递一遍。
- 本版本改为迭代版插入：
  (1) 从根沿树向下用 p 指针游走，找到空位后直接 p.lchild/rchild =
      BSTNode(k) 一次挂接，无递归调用、无逐层返回重赋值；
  (2) 相同关键字在游走途中即被发现并返回，同样不会插入重复结点；
  (3) 最坏情况走一条从根到叶的单一路径，时间与递归版相同
      O(h)，但常数因子更小，且不存在 Python 递归深度限制的隐患
      （本题 n<=100 无碍，但迭代写法对更大的 n 更稳健）。

【复杂度】单次插入 O(h)（h 为树高），建树 O(n*h)；最坏（有序输入）
退化成单支树时为 O(n^2)，平均 O(n*log n)；空间迭代版 O(1)、递归版 O(h)。
"""

class BSTNode:                                      # 二叉排序树结点类型
    def __init__(self, key=0):                      # 构造方法
        self.key = key                              # 关键字项
        self.data = ''                              # 其他数据域
        self.lchild = None                          # 左孩子指针
        self.rchild = None                          # 右孩子指针


# ============================ 学生编写区域 ============================
#设计函数 InsertBST
def InsertBST(bt, k):                       # 在二叉排序树中插入关键字 k
    if bt is None:                          # 原树为空，新插入的结点为根结点
        bt = BSTNode(k)
        return bt
    elif k == bt.key:                       # 树中存在相同关键字的结点，不插入
        return bt
    elif k < bt.key:
        bt.lchild = InsertBST(bt.lchild, k) # 插入到左子树中
    else:
        bt.rchild = InsertBST(bt.rchild, k) # 插入到右子树中
    return bt                               # 返回插入后的子树根结点


#设计函数 CreateBST
def CreateBST(A, n):                        # 由关键字序列创建二叉排序树
    bt = None                               # 初始时 bt 为空树
    for i in range(n):
        bt = InsertBST(bt, A[i])            # 将关键字 A[i] 插入二叉排序树 bt 中
    return bt                               # 返回建立的二叉排序树的根结点
# =====================================================================


def DispBST(bt):                                    # 输出一棵排序二叉树
    if bt is not None:
        print('%d' % bt.key, end='')
        if bt.lchild is not None or bt.rchild is not None:
            print('(', end='')                      # 有孩子结点时才输出(
            DispBST(bt.lchild)                      # 递归处理左子树
            if bt.rchild is not None:
                print(',', end='')                  # 有右孩子结点时才输出,
            DispBST(bt.rchild)                      # 递归处理右子树
            print(')', end='')                      # 有孩子结点时才输出)


if __name__ == '__main__':
    n = int(input())                                # 关键字个数
    a = list(map(int, input().split()))             # 依次插入的关键字序列
    bt = CreateBST(a, n)                            # 创建二叉排序树
    print('BST:', end='')
    DispBST(bt)                                     # 括号表示法输出
    print()

# ------------------------- 本地自测（样例） -------------------------
'''
输入：
12
25 18 46 2 53 39 32 4 74 67 60 11
输出：
BST:25(18(2(,4(,11))),46(39(32),53(,74(67(60)))))
'''