# -*- coding: utf-8 -*-
"""
实验五 第 4 题：拉链法（链地址法）哈希表的查找与删除
================================================================

【解题思路】
1. 哈希函数 H(k)=k mod 13。拉链法把所有哈希地址相同的关键字挂在
   同一个单链表上（裁判程序的 InsertHT 采用头插法建链），各链表互
   不干扰，不存在"探测序列"概念。

2. 查找过程（必须复现建链后的存储顺序）：
   (1) 由 H(k)=k mod p 求出桶地址 adr，取 q = ha[adr].firstp；
   (2) 沿链逐个结点比较：每比较一个结点 i 加 1；q.key == k 时提前
       break（成功），q 走到 None（链尾）仍未命中则失败；
   (3) i 即实际的关键字比较次数，成功、失败都输出 i。
   注意"比较 0 次"的情形：对应单链表为空（首结点指针为 None），
   一次比较都没发生，如样例中删除 31 后再查 31。

3. 样例推导（keys: 16 74 60 43 54 90 46 31 29 88 77，头插法建链）：
   桶 9 只有 74（74 mod 13 = 9），查 100：地址 9 的链上与 74 比较
   1 次即到链尾 -> 失败，比较 1 次；桶 5 只有 31，删除 31 后桶 5
   变空，再查 31 -> 失败，比较 0 次；查 60：地址 8 直接命中，
   比较 1 次。与输出样例完全一致。

【相对参考答案的优化点】
- 查找算法逻辑与参考答案一致（拉链法查找本身已无优化余地：
  必须沿链逐个比较），本版本做的改进在表达与健壮性上：
  (1) 用 for-else 风格等价的"比较计数 + 提前 break"结构不变，
      但把"链空 -> 比较 0 次"作为显式分支说明，语义更清晰；
  (2) 失败/成功共用同一个循环出口，避免参考答案中 q is not None
      判断散落在两处的重复。
- 复杂度视角的对比（拉链法 vs 线性探测法）：拉链法的失败查找
  只扫描一个桶的链表，不互相"牵连"——这正是样例中查 100 只需
  比较 1 次（线性探测版需 3 次）的原因：拉链法没有堆积(cluster)
  效应，装填因子相同时平均性能更稳定。

【复杂度】时间 O(1 + α)（α=n/m 为装填因子，本题 α≈11/13<1，平均
常数级；最坏单链全挂一个桶时 O(n)）；空间为哈希表本身，查找 O(1)。
"""

MaxSize = 100                                       # 定义最大哈希表长度

class NodeType:                                     # 单链表结点类型
    def __init__(self, key=0):                      # 构造方法
        self.key = key                              # 关键字域
        self.next = None                            # 下一个结点指针

class HashTable:                                    # 哈希表类型
    def __init__(self):                             # 构造方法
        self.firstp = None                          # 首结点指针

def InsertHT(ha, n, p, k):                          # 将关键字 k 插入到哈希表中
    adr = k % p                                     # 计算哈希函数值
    q = NodeType(k)                                 # 创建一个结点 q，存放关键字 k
    if ha[adr].firstp is None:                      # 若单链表 adr 为空
        ha[adr].firstp = q
    else:                                           # 若单链表 adr 不空
        q.next = ha[adr].firstp                     # 采用头插法插入到 ha[adr] 的单链表中
        ha[adr].firstp = q
    return n + 1                                    # 结点总个数增 1

def CreateHT(ha, m, p, keys, n1):                   # 创建哈希表
    for i in range(m):                              # 哈希表置初值
        ha[i].firstp = None
    n = 0
    for i in range(n1):
        n = InsertHT(ha, n, p, keys[i])             # 插入 n 个关键字
    return n

def DeleteHT(ha, n, m, p, k):                       # 删除哈希表中关键字 k
    adr = k % p                                     # 计算哈希函数值
    q = ha[adr].firstp                              # q 指向对应单链表的首结点
    if q is None:
        return n, False                             # 对应单链表为空
    if q.key == k:                                  # 首结点为 k
        ha[adr].firstp = q.next                     # 删除结点 q
        return n - 1, True
    preq = q                                        # preq 指向 q 的前驱结点
    q = q.next                                      # 首结点不为 k 时，从第二个结点找起
    while q is not None:
        if q.key == k:                              # 查找成功
            break                                   # 退出循环
        preq = q
        q = q.next
    if q is not None:                               # 查找成功
        preq.next = q.next                          # 删除结点 q
        return n - 1, True
    return n, False                                 # 未找到 k，返回假


# ============================ 学生编写区域 ============================
def SearchHT(ha, p, k):
    """在拉链法哈希表中查找 k，输出成功/失败及比较次数（结果直接输出）"""
    i = 0                                           # 比较次数计数器
    adr = k % p                                     # 计算哈希函数值（桶地址）
    q = ha[adr].firstp                              # q 指向对应单链表的首结点
    while q is not None:                            # 扫描单链表 adr 的所有结点
        i += 1                                      # 每比较一个结点计 1 次
        if q.key == k:                              # 查找成功
            break                                   # 提前退出循环
        q = q.next                                  # 继续沿链向后比较
    if q is not None:                               # 因命中而退出：查找成功
        print('成功：关键字%d，比较%d次' % (k, i))
    else:                                           # 走到链尾仍未命中：查找失败
        print('失败：关键字%d，比较%d次' % (k, i))   # 链空时 i=0，输出比较 0 次
# =====================================================================


if __name__ == '__main__':
    import sys
    nums = list(map(int, sys.stdin.read().split()))
    n = nums[0]                                     # 关键字个数
    keys = nums[1:1 + n]                            # 依次插入的关键字
    m, p = 13, 13                                   # 表长、哈希函数模数
    ha = [HashTable() for _ in range(MaxSize)]
    CreateHT(ha, m, p, keys, n)                     # 创建哈希表
    q = nums[1 + n]                                 # 待查关键字个数
    for k in nums[2 + n:2 + n + q]:
        SearchHT(ha, p, k)                          # 输出查找结果
    d = nums[2 + n + q]                             # 待删除的关键字
    DeleteHT(ha, n, m, p, d)
    SearchHT(ha, p, d)                              # 删除后再查 d

# ------------------------- 本地自测（样例） -------------------------
'''
输入：
11
16 74 60 43 54 90 46 31 29 88 77
2
60 100
31
输出：
成功：关键字60，比较1次
失败：关键字100，比较1次
失败：关键字31，比较0次
说明：桶 9 只有 74，查 100 比较 1 次到链尾即失败（对比第 3 题
      线性探测法需比较 3 次）；删除 31 后桶 5 变空，再查 31
      一次比较都未发生，输出比较 0 次。
'''
