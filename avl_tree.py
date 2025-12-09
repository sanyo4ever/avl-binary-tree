class Node:
    """Вузол AVL-дерева"""
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1


class AVLTree:
    """AVL-дерево з автоматичним балансуванням"""

    def get_height(self, node):
        """Отримати висоту вузла"""
        if not node:
            return 0
        return node.height

    def get_balance(self, node):
        """Отримати баланс-фактор вузла"""
        if not node:
            return 0
        return self.get_height(node.left) - self.get_height(node.right)

    def update_height(self, node):
        """Оновити висоту вузла"""
        if not node:
            return
        node.height = 1 + max(self.get_height(node.left),
                              self.get_height(node.right))

    def right_rotate(self, z):
        """
        Правий поворот навколо вузла z

             z                      y
            / \                    / \
           y   T4   ------>       x   z
          / \                        / \
         x   T3                     T3  T4
        """
        y = z.left
        T3 = y.right

        # Виконуємо поворот
        y.right = z
        z.left = T3

        # Оновлюємо висоти
        self.update_height(z)
        self.update_height(y)

        return y

    def left_rotate(self, z):
        """
        Лівий поворот навколо вузла z

           z                          y
          / \                        / \
         T1  y      ------>         z   x
            / \                    / \
           T2  x                  T1  T2
        """
        y = z.right
        T2 = y.left

        # Виконуємо поворот
        y.left = z
        z.right = T2

        # Оновлюємо висоти
        self.update_height(z)
        self.update_height(y)

        return y

    def insert(self, node, key):
        """Вставка нового ключа з балансуванням"""

        # 1. Звичайна вставка як у BST
        if not node:
            return Node(key)

        if key < node.key:
            node.left = self.insert(node.left, key)
        elif key > node.key:
            node.right = self.insert(node.right, key)
        else:
            # Дублікати не додаємо
            return node

        # 2. Оновлюємо висоту предка
        self.update_height(node)

        # 3. Отримуємо баланс-фактор
        balance = self.get_balance(node)

        # 4. Якщо вузол незбалансований, виконуємо один з 4 випадків

        # Лівий-лівий випадок (LL)
        if balance > 1 and key < node.left.key:
            return self.right_rotate(node)

        # Правий-правий випадок (RR)
        if balance < -1 and key > node.right.key:
            return self.left_rotate(node)

        # Лівий-правий випадок (LR)
        if balance > 1 and key > node.left.key:
            node.left = self.left_rotate(node.left)
            return self.right_rotate(node)

        # Правий-лівий випадок (RL)
        if balance < -1 and key < node.right.key:
            node.right = self.right_rotate(node.right)
            return self.left_rotate(node)

        return node

    def get_min_value_node(self, node):
        """Знайти вузол з мінімальним значенням"""
        current = node
        while current.left:
            current = current.left
        return current

    def delete(self, node, key):
        """Видалення ключа з балансуванням"""

        # 1. Звичайне видалення як у BST
        if not node:
            return node

        if key < node.key:
            node.left = self.delete(node.left, key)
        elif key > node.key:
            node.right = self.delete(node.right, key)
        else:
            # Вузол знайдено
            if not node.left:
                return node.right
            elif not node.right:
                return node.left

            # Вузол з двома дітьми
            temp = self.get_min_value_node(node.right)
            node.key = temp.key
            node.right = self.delete(node.right, temp.key)

        if not node:
            return node

        # 2. Оновлюємо висоту
        self.update_height(node)

        # 3. Отримуємо баланс-фактор
        balance = self.get_balance(node)

        # 4. Балансуємо дерево

        # Лівий-лівий випадок (LL)
        if balance > 1 and self.get_balance(node.left) >= 0:
            return self.right_rotate(node)

        # Лівий-правий випадок (LR)
        if balance > 1 and self.get_balance(node.left) < 0:
            node.left = self.left_rotate(node.left)
            return self.right_rotate(node)

        # Правий-правий випадок (RR)
        if balance < -1 and self.get_balance(node.right) <= 0:
            return self.left_rotate(node)

        # Правий-лівий випадок (RL)
        if balance < -1 and self.get_balance(node.right) > 0:
            node.right = self.right_rotate(node.right)
            return self.left_rotate(node)

        return node

    def inorder(self, node, result=None):
        """Інфіксний обхід дерева (sorted order)"""
        if result is None:
            result = []

        if node:
            self.inorder(node.left, result)
            result.append(node.key)
            self.inorder(node.right, result)

        return result

    def print_tree(self, node, level=0, prefix="Root: "):
        """Візуалізація дерева"""
        if node:
            print(" " * (level * 4) + prefix + str(node.key) +
                  f" (h={node.height}, b={self.get_balance(node)})")
            if node.left or node.right:
                if node.left:
                    self.print_tree(node.left, level + 1, "L--- ")
                else:
                    print(" " * ((level + 1) * 4) + "L--- None")

                if node.right:
                    self.print_tree(node.right, level + 1, "R--- ")
                else:
                    print(" " * ((level + 1) * 4) + "R--- None")


# Демонстрація роботи
if __name__ == "__main__":
    avl = AVLTree()
    root = None

    print("=== Вставка елементів: 10, 20, 30, 40, 50, 25 ===\n")

    values = [10, 20, 30, 40, 50, 25]

    for value in values:
        print(f"\nВставляємо {value}:")
        root = avl.insert(root, value)
        avl.print_tree(root)
        print(f"Відсортовані елементи: {avl.inorder(root)}")

    print("\n" + "="*50)
    print("\n=== Видалення елемента 40 ===\n")
    root = avl.delete(root, 40)
    avl.print_tree(root)
    print(f"Відсортовані елементи: {avl.inorder(root)}")

    print("\n" + "="*50)
    print("\n=== Перевірка балансу ===")
    print(f"Корінь: {root.key}")
    print(f"Висота дерева: {avl.get_height(root)}")
    print(f"Баланс кореня: {avl.get_balance(root)}")
    print(f"Всі елементи в порядку: {avl.inorder(root)}")
