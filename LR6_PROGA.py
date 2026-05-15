class AVL_Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1  # Новые узлы добавляются как листья, их высота = 1


class AVLTree:
    def get_height(self, node):
        if not node:
            return 0
        return node.height

    def get_balance(self, node):
        if not node:
            return 0
        return self.get_height(node.left) - self.get_height(node.right)

    def right_rotate(self, y):
        r"""
            y                x
           / \              / \
          x   T3   -->     T1  y
         / \                  / \
        T1  T2               T2  T3
        """
        x = y.left
        T2 = x.right

        # Вращение
        x.right = y
        y.left = T2

        # Обновление высот
        y.height = max(self.get_height(y.left), self.get_height(y.right)) + 1
        x.height = max(self.get_height(x.left), self.get_height(x.right)) + 1

        return x

    def left_rotate(self, x):
        r"""
          x                  y
         / \                / \
        T1  y      -->     x   T3
           / \            / \
          T2  T3         T1  T2
        """
        y = x.right
        T2 = y.left

        # Вращение
        y.left = x
        x.right = T2

        # Обновление высот
        x.height = max(self.get_height(x.left), self.get_height(x.right)) + 1
        y.height = max(self.get_height(y.left), self.get_height(y.right)) + 1

        return y

    def insert(self, root, key):
        # 1. Обычная вставка BST
        if not root:
            return AVL_Node(key)
        elif key < root.key:
            root.left = self.insert(root.left, key)
        else:
            root.right = self.insert(root.right, key)

        # 2. Обновление высоты текущего узла
        root.height = 1 + max(self.get_height(root.left), self.get_height(root.right))

        # 3. Получение баланса для проверки на разбалансировку
        balance = self.get_balance(root)

        # Если узел разбалансирован, рассматриваем 4 случая:

        # Left Left (Левое-Левое)
        if balance > 1 and key < root.left.key:
            return self.right_rotate(root)

        # Right Right (Правое-Правое)
        if balance < -1 and key > root.right.key:
            return self.left_rotate(root)

        # Left Right (Левое-Правое)
        if balance > 1 and key > root.left.key:
            root.left = self.left_rotate(root.left)
            return self.right_rotate(root)

        # Right Left (Правое-Левое)
        if balance < -1 and key < root.right.key:
            root.right = self.right_rotate(root.right)
            return self.left_rotate(root)

        return root

    def min_value_node(self, node):
        current = node
        while current.left is not None:
            current = current.left
        return current

    def delete(self, root, key):
        # 1. Обычное удаление BST
        if not root:
            return root

        if key < root.key:
            root.left = self.delete(root.left, key)
        elif key > root.key:
            root.right = self.delete(root.right, key)
        else:
            # Узел с одним или 0 потомков
            if root.left is None:
                temp = root.right
                root = None
                return temp
            elif root.right is None:
                temp = root.left
                root = None
                return temp

            # Узел с двумя потомками: ищем наименьший в правом поддереве
            temp = self.min_value_node(root.right)
            root.key = temp.key
            root.right = self.delete(root.right, temp.key)

        if root is None:
            return root

        # 2. Обновление высоты
        root.height = 1 + max(self.get_height(root.left), self.get_height(root.right))

        # 3. Проверка баланса
        balance = self.get_balance(root)

        # Балансировка после удаления (те же 4 случая, но проверка по балансу потомков)
        # Left Left
        if balance > 1 and self.get_balance(root.left) >= 0:
            return self.right_rotate(root)

        # Left Right
        if balance > 1 and self.get_balance(root.left) < 0:
            root.left = self.left_rotate(root.left)
            return self.right_rotate(root)

        # Right Right
        if balance < -1 and self.get_balance(root.right) <= 0:
            return self.left_rotate(root)

        # Right Left
        if balance < -1 and self.get_balance(root.right) > 0:
            root.right = self.right_rotate(root.right)
            return self.left_rotate(root)

        return root

    def preorder(self, root):
        if not root:
            return
        print(f"{root.key}(h:{root.height})", end=" ")
        self.preorder(root.left)
        self.preorder(root.right)

class RB_Node:
    def __init__(self, key):
        self.key = key
        self.parent = None
        self.left = None
        self.right = None
        self.color = 1  # 1 = Красный, 0 = Черный

class RedBlackTree:
    def __init__(self):
        # T_NIL используется вместо None для обозначения листьев
        self.T_NIL = RB_Node(0)
        self.T_NIL.color = 0
        self.T_NIL.left = None
        self.T_NIL.right = None
        self.root = self.T_NIL

    def left_rotate(self, x):
        y = x.right
        x.right = y.left
        if y.left != self.T_NIL:
            y.left.parent = x

        y.parent = x.parent
        if x.parent is None:
            self.root = y
        elif x == x.parent.left:
            x.parent.left = y
        else:
            x.parent.right = y
        y.left = x
        x.parent = y

    def right_rotate(self, x):
        y = x.left
        x.left = y.right
        if y.right != self.T_NIL:
            y.right.parent = x

        y.parent = x.parent
        if x.parent is None:
            self.root = y
        elif x == x.parent.right:
            x.parent.right = y
        else:
            x.parent.left = y
        y.right = x
        x.parent = y

    # --- ВСТАВКА ---
    def insert(self, key):
        node = RB_Node(key)
        node.parent = None
        node.key = key
        node.left = self.T_NIL
        node.right = self.T_NIL
        node.color = 1 # Новый узел всегда красный

        y = None
        x = self.root

        while x != self.T_NIL:
            y = x
            if node.key < x.key:
                x = x.left
            else:
                x = x.right

        node.parent = y
        if y is None:
            self.root = node
        elif node.key < y.key:
            y.left = node
        else:
            y.right = node

        if node.parent is None:
            node.color = 0
            return

        if node.parent.parent is None:
            return

        self._fix_insert(node)

    def _fix_insert(self, k):
        while k.parent.color == 1:
            if k.parent == k.parent.parent.right:
                u = k.parent.parent.left  # дядя
                if u.color == 1:
                    # Случай 1: дядя красный -> перекраска
                    u.color = 0
                    k.parent.color = 0
                    k.parent.parent.color = 1
                    k = k.parent.parent
                else:
                    # Случай 2 & 3: дядя черный
                    if k == k.parent.left:
                        k = k.parent
                        self.right_rotate(k)
                    k.parent.color = 0
                    k.parent.parent.color = 1
                    self.left_rotate(k.parent.parent)
            else:
                u = k.parent.parent.right  # дядя
                if u.color == 1:
                    u.color = 0
                    k.parent.color = 0
                    k.parent.parent.color = 1
                    k = k.parent.parent
                else:
                    if k == k.parent.right:
                        k = k.parent
                        self.left_rotate(k)
                    k.parent.color = 0
                    k.parent.parent.color = 1
                    self.right_rotate(k.parent.parent)
            if k == self.root:
                break
        self.root.color = 0

    # --- УДАЛЕНИЕ ---
    def minimum(self, node):
        while node.left != self.T_NIL:
            node = node.left
        return node

    def rb_transplant(self, u, v):
        if u.parent is None:
            self.root = v
        elif u == u.parent.left:
            u.parent.left = v
        else:
            u.parent.right = v
        v.parent = u.parent

    def delete(self, key):
        self._delete_node_helper(self.root, key)

    def _delete_node_helper(self, node, key):
        z = self.T_NIL
        while node != self.T_NIL:
            if node.key == key:
                z = node
            if node.key <= key:
                node = node.right
            else:
                node = node.left

        if z == self.T_NIL:
            return  # Ключ не найден

        y = z
        y_original_color = y.color
        if z.left == self.T_NIL:
            x = z.right
            self.rb_transplant(z, z.right)
        elif z.right == self.T_NIL:
            x = z.left
            self.rb_transplant(z, z.left)
        else:
            y = self.minimum(z.right)
            y_original_color = y.color
            x = y.right
            if y.parent == z:
                x.parent = y
            else:
                self.rb_transplant(y, y.right)
                y.right = z.right
                y.right.parent = y

            self.rb_transplant(z, y)
            y.left = z.left
            y.left.parent = y
            y.color = z.color

        if y_original_color == 0:
            self._fix_delete(x)

    def _fix_delete(self, x):
        while x != self.root and x.color == 0:
            if x == x.parent.left:
                s = x.parent.right  # брат
                if s.color == 1:
                    s.color = 0
                    x.parent.color = 1
                    self.left_rotate(x.parent)
                    s = x.parent.right

                if s.left.color == 0 and s.right.color == 0:
                    s.color = 1
                    x = x.parent
                else:
                    if s.right.color == 0:
                        s.left.color = 0
                        s.color = 1
                        self.right_rotate(s)
                        s = x.parent.right

                    s.color = x.parent.color
                    x.parent.color = 0
                    s.right.color = 0
                    self.left_rotate(x.parent)
                    x = self.root
            else:
                s = x.parent.left  # брат
                if s.color == 1:
                    s.color = 0
                    x.parent.color = 1
                    self.right_rotate(x.parent)
                    s = x.parent.left

                if s.right.color == 0 and s.left.color == 0:
                    s.color = 1
                    x = x.parent
                else:
                    if s.left.color == 0:
                        s.right.color = 0
                        s.color = 1
                        self.left_rotate(s)
                        s = x.parent.left

                    s.color = x.parent.color
                    x.parent.color = 0
                    s.left.color = 0
                    self.right_rotate(x.parent)
                    x = self.root
        x.color = 0

    def preorder(self, node):
        if node != self.T_NIL:
            color_str = "R" if node.color == 1 else "B"
            print(f"{node.key}({color_str})", end=" ")
            self.preorder(node.left)
            self.preorder(node.right)


if __name__ == "__main__":
    keys = [10, 20, 30, 40, 50, 25]

    print("=== ТЕСТИРОВАНИЕ АВЛ-ДЕРЕВА ===")
    avl = AVLTree()
    avl_root = None

    for key in keys:
        avl_root = avl.insert(avl_root, key)

    print("После вставки (Preorder):")
    avl.preorder(avl_root)  # Покажет ключи и высоты
    print()

    avl_root = avl.delete(avl_root, 30)
    print("После удаления 30 (Preorder):")
    avl.preorder(avl_root)
    print("\n")

    print("=== ТЕСТИРОВАНИЕ КРАСНО-ЧЕРНОГО ДЕРЕВА ===")
    rbt = RedBlackTree()

    for key in keys:
        rbt.insert(key)

    print("После вставки (Preorder):")
    rbt.preorder(rbt.root)  # Покажет ключи и цвета (R/B)
    print()

    rbt.delete(30)
    print("После удаления 30 (Preorder):")
    rbt.preorder(rbt.root)
    print()