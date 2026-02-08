class Tree_Node:
    def __init__(self, d):
        self.value = d
        self.lchild = None
        self.rchild = None

    def inorder(self, root):
        if root:
            self.inorder(root.lchild)
            print(root.value, end=' ')
            self.inorder(root.rchild)

    def postorder(self, root):
        if root:
            self.postorder(root.lchild)
            self.postorder(root.rchild)
            print(root.value, end=' ')

    def count_leaves(self, root):
        if root is None: return 0
        if root.rchild is None and root.lchild is None: return 1
        return self.count_leaves(root.lchild) + self.count_leaves(root.rchild)

    def count_nodes1d(self, root):
        if root is None: return 0
        if (root.lchild and not root.rchild) or (root.rchild and not root.lchild):
            return 1 + self.count_nodes1d(root.lchild) + self.count_nodes1d(root.rchild)
        return self.count_nodes1d(root.lchild) + self.count_nodes1d(root.rchild)

    def height(self, root):
        if root is None: return 0
        return max(self.height(root.lchild), self.height(root.rchild)) + 1

    def count_nodes2d(self, root):
        if root is None: return 0
        if root.lchild and root.rchild:
            return 1 + self.count_nodes2d(root.lchild) + self.count_nodes2d(root.rchild)
        return self.count_nodes2d(root.lchild) + self.count_nodes2d(root.rchild)

    def maxT2(self, root):
        if root is None: return float('-inf')
        return max(root.value, self.maxT2(root.lchild), self.maxT2(root.rchild))

    def minT2(self, root):
        if root is None: return float('inf')
        return min(root.value, self.minT2(root.lchild), self.minT2(root.rchild))

    def sumT2(self, root):
        if root is None: return 0
        return self.sumT2(root.lchild) + self.sumT2(root.rchild) + root.value


# ---------------------------------------------------------

if __name__ == "__main__":
    # ایجاد گره‌ها (ساخت یک درخت نمونه)
    #        10
    #       /  \
    #      5    15
    #     / \     \
    #    2   7     20

    root = Tree_Node(10)
    root.lchild = Tree_Node(5)
    root.rchild = Tree_Node(15)
    root.lchild.lchild = Tree_Node(2)
    root.lchild.rchild = Tree_Node(7)
    root.rchild.rchild = Tree_Node(20)

    t = Tree_Node(None)  # ایجاد یک شیء برای فراخوانی متدها

    print("--- پیمایش‌ها ---")
    print("Inorder:", end=" ")
    t.inorder(root)
    print("\nPostorder:", end=" ")
    t.postorder(root)

    print("\n\n--- محاسبات درخت ---")
    print(f"ارتفاع درخت: {t.height(root)}")
    print(f"تعداد برگ‌ها: {t.count_leaves(root)}")
    print(f"تعداد گره‌های درجه یک: {t.count_nodes1d(root)}")
    print(f"تعداد گره‌های درجه دو: {t.count_nodes2d(root)}")
    print(f"مجموع مقادیر: {t.sumT2(root)}")
    print(f"ماکزیمم مقدار: {t.maxT2(root)}")
    print(f"مینیمم مقدار: {t.minT2(root)}")