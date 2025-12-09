import tkinter as tk
from tkinter import ttk, messagebox
import math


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
        if not node:
            return 0
        return node.height

    def get_balance(self, node):
        if not node:
            return 0
        return self.get_height(node.left) - self.get_height(node.right)

    def update_height(self, node):
        if not node:
            return
        node.height = 1 + max(self.get_height(node.left),
                              self.get_height(node.right))

    def right_rotate(self, z):
        y = z.left
        T3 = y.right
        y.right = z
        z.left = T3
        self.update_height(z)
        self.update_height(y)
        return y

    def left_rotate(self, z):
        y = z.right
        T2 = y.left
        y.left = z
        z.right = T2
        self.update_height(z)
        self.update_height(y)
        return y

    def insert(self, node, key):
        if not node:
            return Node(key)

        if key < node.key:
            node.left = self.insert(node.left, key)
        elif key > node.key:
            node.right = self.insert(node.right, key)
        else:
            return node

        self.update_height(node)
        balance = self.get_balance(node)

        # LL
        if balance > 1 and key < node.left.key:
            return self.right_rotate(node)

        # RR
        if balance < -1 and key > node.right.key:
            return self.left_rotate(node)

        # LR
        if balance > 1 and key > node.left.key:
            node.left = self.left_rotate(node.left)
            return self.right_rotate(node)

        # RL
        if balance < -1 and key < node.right.key:
            node.right = self.right_rotate(node.right)
            return self.left_rotate(node)

        return node

    def get_min_value_node(self, node):
        current = node
        while current.left:
            current = current.left
        return current

    def delete(self, node, key):
        if not node:
            return node

        if key < node.key:
            node.left = self.delete(node.left, key)
        elif key > node.key:
            node.right = self.delete(node.right, key)
        else:
            if not node.left:
                return node.right
            elif not node.right:
                return node.left

            temp = self.get_min_value_node(node.right)
            node.key = temp.key
            node.right = self.delete(node.right, temp.key)

        if not node:
            return node

        self.update_height(node)
        balance = self.get_balance(node)

        # LL
        if balance > 1 and self.get_balance(node.left) >= 0:
            return self.right_rotate(node)

        # LR
        if balance > 1 and self.get_balance(node.left) < 0:
            node.left = self.left_rotate(node.left)
            return self.right_rotate(node)

        # RR
        if balance < -1 and self.get_balance(node.right) <= 0:
            return self.left_rotate(node)

        # RL
        if balance < -1 and self.get_balance(node.right) > 0:
            node.right = self.right_rotate(node.right)
            return self.left_rotate(node)

        return node


class AVLVisualizer:
    """Інтерактивна візуалізація AVL-дерева"""

    def __init__(self, master):
        self.master = master
        self.master.title("AVL Дерево - Інтерактивна Візуалізація")
        self.master.geometry("1200x800")
        self.master.configure(bg='#f0f0f0')

        self.avl = AVLTree()
        self.root = None
        self.animation_speed = 500
        self.animation_queue = []

        self._setup_ui()

    def _setup_ui(self):
        """Налаштування інтерфейсу"""
        # Верхня панель
        top_frame = tk.Frame(self.master, bg='#2c3e50', height=100)
        top_frame.pack(side=tk.TOP, fill=tk.X, padx=5, pady=5)

        title = tk.Label(top_frame, text="AVL Дерево з Анімацією",
                        font=('Arial', 20, 'bold'), fg='white', bg='#2c3e50')
        title.pack(pady=10)

        # Панель управління
        control_frame = tk.Frame(self.master, bg='#ecf0f1', height=80)
        control_frame.pack(side=tk.TOP, fill=tk.X, padx=5, pady=5)

        # Вставка
        tk.Label(control_frame, text="Значення:", font=('Arial', 11),
                bg='#ecf0f1').grid(row=0, column=0, padx=5, pady=10)

        self.entry_value = tk.Entry(control_frame, font=('Arial', 11), width=10)
        self.entry_value.grid(row=0, column=1, padx=5, pady=10)
        self.entry_value.bind('<Return>', lambda e: self.insert_value())

        btn_insert = tk.Button(control_frame, text="Вставити", font=('Arial', 11, 'bold'),
                              bg='#27ae60', fg='white', padx=15, pady=5,
                              command=self.insert_value)
        btn_insert.grid(row=0, column=2, padx=5, pady=10)

        btn_delete = tk.Button(control_frame, text="Видалити", font=('Arial', 11, 'bold'),
                              bg='#e74c3c', fg='white', padx=15, pady=5,
                              command=self.delete_value)
        btn_delete.grid(row=0, column=3, padx=5, pady=10)

        btn_random = tk.Button(control_frame, text="Випадкові 7 елементів",
                              font=('Arial', 11, 'bold'),
                              bg='#3498db', fg='white', padx=15, pady=5,
                              command=self.insert_random)
        btn_random.grid(row=0, column=4, padx=5, pady=10)

        btn_clear = tk.Button(control_frame, text="Очистити", font=('Arial', 11, 'bold'),
                             bg='#95a5a6', fg='white', padx=15, pady=5,
                             command=self.clear_tree)
        btn_clear.grid(row=0, column=5, padx=5, pady=10)

        # Швидкість анімації
        tk.Label(control_frame, text="Швидкість:", font=('Arial', 11),
                bg='#ecf0f1').grid(row=0, column=6, padx=5, pady=10)

        self.speed_var = tk.IntVar(value=500)
        speed_scale = tk.Scale(control_frame, from_=100, to=2000,
                              orient=tk.HORIZONTAL, variable=self.speed_var,
                              command=self.update_speed, bg='#ecf0f1')
        speed_scale.grid(row=0, column=7, padx=5, pady=10)

        # Інформаційна панель
        info_frame = tk.Frame(self.master, bg='#ecf0f1', height=60)
        info_frame.pack(side=tk.TOP, fill=tk.X, padx=5, pady=5)

        self.info_label = tk.Label(info_frame, text="Введіть число та натисніть 'Вставити'",
                                   font=('Arial', 12, 'italic'), bg='#ecf0f1', fg='#34495e')
        self.info_label.pack(pady=10)

        # Легенда
        legend_frame = tk.Frame(self.master, bg='#ecf0f1')
        legend_frame.pack(side=tk.TOP, fill=tk.X, padx=5, pady=5)

        tk.Label(legend_frame, text="Легенда:", font=('Arial', 10, 'bold'),
                bg='#ecf0f1').pack(side=tk.LEFT, padx=10)

        # Збалансований вузол
        self._create_legend_item(legend_frame, '#90EE90', 'Збалансований')

        # Незбалансований вузол
        self._create_legend_item(legend_frame, '#ffcccc', 'Незбалансований')

        # Виділений вузол
        self._create_legend_item(legend_frame, '#FFD700', 'Поворот')

        # Canvas для малювання
        self.canvas = tk.Canvas(self.master, bg='white')
        self.canvas.pack(side=tk.TOP, fill=tk.BOTH, expand=True, padx=5, pady=5)

        # Початкова підказка
        self.canvas.create_text(600, 300, text="Почніть додавати вузли!",
                               font=('Arial', 24, 'bold'), fill='#bdc3c7',
                               tags='hint')

    def _create_legend_item(self, parent, color, text):
        """Створити елемент легенди"""
        canvas = tk.Canvas(parent, width=20, height=20, bg='#ecf0f1',
                          highlightthickness=0)
        canvas.pack(side=tk.LEFT, padx=5)
        canvas.create_oval(5, 5, 15, 15, fill=color, outline='black', width=2)

        tk.Label(parent, text=text, font=('Arial', 10), bg='#ecf0f1').pack(side=tk.LEFT, padx=(0, 15))

    def update_speed(self, value):
        """Оновити швидкість анімації"""
        self.animation_speed = int(value)

    def insert_value(self):
        """Вставити значення"""
        try:
            value = int(self.entry_value.get())
            self.entry_value.delete(0, tk.END)

            self.info_label.config(text=f"Вставка {value}...", fg='#2980b9')
            self.root = self.avl.insert(self.root, value)

            # Анімація вставки
            self.animate_insert(value)

        except ValueError:
            messagebox.showerror("Помилка", "Введіть коректне ціле число!")

    def delete_value(self):
        """Видалити значення"""
        try:
            value = int(self.entry_value.get())
            self.entry_value.delete(0, tk.END)

            if self.root:
                self.info_label.config(text=f"Видалення {value}...", fg='#c0392b')
                self.root = self.avl.delete(self.root, value)
                self.draw_tree()
                self.info_label.config(text=f"Елемент {value} видалено", fg='#27ae60')
            else:
                messagebox.showinfo("Інформація", "Дерево порожнє!")

        except ValueError:
            messagebox.showerror("Помилка", "Введіть коректне ціле число!")

    def insert_random(self):
        """Вставити випадкові елементи"""
        import random
        values = random.sample(range(1, 100), 7)

        self.info_label.config(text=f"Вставка випадкових елементів: {values}", fg='#8e44ad')

        for value in values:
            self.root = self.avl.insert(self.root, value)

        self.draw_tree()
        self.info_label.config(text="Випадкові елементи вставлені!", fg='#27ae60')

    def clear_tree(self):
        """Очистити дерево"""
        self.root = None
        self.canvas.delete('all')
        self.canvas.create_text(600, 300, text="Дерево очищене. Додайте вузли!",
                               font=('Arial', 24, 'bold'), fill='#bdc3c7',
                               tags='hint')
        self.info_label.config(text="Дерево очищене", fg='#7f8c8d')

    def animate_insert(self, value):
        """Анімація вставки з підсвічуванням"""
        self.canvas.delete('highlight')

        # Спочатку показуємо дерево без підсвічування
        self.draw_tree()

        # Через деякий час підсвічуємо новий вузол
        self.master.after(300, lambda: self.highlight_node(value))

        self.master.after(self.animation_speed + 300,
                         lambda: self.info_label.config(
                             text=f"Елемент {value} вставлено та збалансовано!",
                             fg='#27ae60'))

    def highlight_node(self, value):
        """Підсвітити вузол"""
        self.draw_tree(highlight_key=value)

    def draw_tree(self, highlight_key=None):
        """Намалювати дерево"""
        self.canvas.delete('all')

        if not self.root:
            self.canvas.create_text(600, 300, text="Дерево порожнє",
                                   font=('Arial', 24, 'bold'), fill='#bdc3c7')
            return

        # Обчислити позиції
        positions = {}
        self._calculate_positions(self.root, 600, 80, 300, positions)

        # Малювати ребра
        self._draw_edges(self.root, positions)

        # Малювати вузли
        self._draw_nodes(self.root, positions, highlight_key)

    def _calculate_positions(self, node, x, y, dx, positions, level=0):
        """Обчислити позиції вузлів"""
        if not node:
            return

        positions[node.key] = (x, y)

        if node.left:
            self._calculate_positions(node.left, x - dx, y + 80, dx * 0.6,
                                     positions, level + 1)

        if node.right:
            self._calculate_positions(node.right, x + dx, y + 80, dx * 0.6,
                                     positions, level + 1)

    def _draw_edges(self, node, positions):
        """Намалювати ребра"""
        if not node:
            return

        x1, y1 = positions[node.key]

        if node.left:
            x2, y2 = positions[node.left.key]
            self.canvas.create_line(x1, y1 + 25, x2, y2 - 25,
                                   width=3, fill='#7f8c8d', arrow=tk.LAST)
            self._draw_edges(node.left, positions)

        if node.right:
            x2, y2 = positions[node.right.key]
            self.canvas.create_line(x1, y1 + 25, x2, y2 - 25,
                                   width=3, fill='#7f8c8d', arrow=tk.LAST)
            self._draw_edges(node.right, positions)

    def _draw_nodes(self, node, positions, highlight_key=None):
        """Намалювати вузли"""
        if not node:
            return

        x, y = positions[node.key]
        balance = self.avl.get_balance(node)

        # Визначити колір
        if node.key == highlight_key:
            color = '#FFD700'
            outline = '#F39C12'
            width = 4
        elif abs(balance) > 1:
            color = '#ffcccc'
            outline = '#e74c3c'
            width = 3
        else:
            color = '#90EE90'
            outline = '#27ae60'
            width = 3

        # Малювати коло
        self.canvas.create_oval(x - 25, y - 25, x + 25, y + 25,
                               fill=color, outline=outline, width=width)

        # Значення
        self.canvas.create_text(x, y, text=str(node.key),
                               font=('Arial', 16, 'bold'), fill='black')

        # Інформація
        info = f'h:{node.height} b:{balance:+d}'
        self.canvas.create_text(x, y + 40, text=info,
                               font=('Arial', 9), fill='#34495e')

        self._draw_nodes(node.left, positions, highlight_key)
        self._draw_nodes(node.right, positions, highlight_key)


def main():
    """Запустити застосунок"""
    root = tk.Tk()
    app = AVLVisualizer(root)
    root.mainloop()


if __name__ == "__main__":
    main()
