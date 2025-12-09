import tkinter as tk
from tkinter import ttk, messagebox
import time


class Node:
    """Вузол AVL-дерева"""
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1


class AVLTree:
    """AVL-дерево з автоматичним балансуванням"""

    def __init__(self):
        self.steps = []  # Зберігаємо кроки для анімації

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

    def copy_tree(self, node):
        """Створити копію дерева"""
        if not node:
            return None
        new_node = Node(node.key)
        new_node.height = node.height
        new_node.left = self.copy_tree(node.left)
        new_node.right = self.copy_tree(node.right)
        return new_node

    def insert_with_steps(self, node, key, path=None):
        """Вставка з записом кроків"""
        if path is None:
            path = []

        # Крок: початковий стан
        if not node:
            new_node = Node(key)
            self.steps.append({
                'tree': self.copy_tree(new_node),
                'message': f'Створено новий вузол {key}',
                'highlight': [key],
                'type': 'insert'
            })
            return new_node

        path.append(node.key)

        # Крок: пошук позиції
        if key < node.key:
            self.steps.append({
                'tree': self.copy_tree(node),
                'message': f'Вставка {key}: йдемо ліворуч від {node.key}',
                'highlight': path.copy(),
                'type': 'search'
            })
            node.left = self.insert_with_steps(node.left, key, path)
        elif key > node.key:
            self.steps.append({
                'tree': self.copy_tree(node),
                'message': f'Вставка {key}: йдемо праворуч від {node.key}',
                'highlight': path.copy(),
                'type': 'search'
            })
            node.right = self.insert_with_steps(node.right, key, path)
        else:
            self.steps.append({
                'tree': self.copy_tree(node),
                'message': f'Елемент {key} вже існує, пропускаємо',
                'highlight': [key],
                'type': 'duplicate'
            })
            return node

        # Оновлюємо висоту
        self.update_height(node)

        # Отримуємо баланс
        balance = self.get_balance(node)

        # Крок: перевірка балансу
        if abs(balance) > 1:
            self.steps.append({
                'tree': self.copy_tree(node),
                'message': f'⚠️ Незбалансований вузол {node.key} (баланс={balance:+d})',
                'highlight': [node.key],
                'type': 'unbalanced'
            })

        # Балансування з кроками
        # LL випадок
        if balance > 1 and key < node.left.key:
            self.steps.append({
                'tree': self.copy_tree(node),
                'message': f'🔄 LL випадок: правий поворот навколо {node.key}',
                'highlight': [node.key, node.left.key],
                'type': 'rotate'
            })
            node = self.right_rotate(node)
            self.steps.append({
                'tree': self.copy_tree(node),
                'message': f'✅ Правий поворот завершено',
                'highlight': [node.key],
                'type': 'balanced'
            })

        # RR випадок
        elif balance < -1 and key > node.right.key:
            self.steps.append({
                'tree': self.copy_tree(node),
                'message': f'🔄 RR випадок: лівий поворот навколо {node.key}',
                'highlight': [node.key, node.right.key],
                'type': 'rotate'
            })
            node = self.left_rotate(node)
            self.steps.append({
                'tree': self.copy_tree(node),
                'message': f'✅ Лівий поворот завершено',
                'highlight': [node.key],
                'type': 'balanced'
            })

        # LR випадок
        elif balance > 1 and key > node.left.key:
            self.steps.append({
                'tree': self.copy_tree(node),
                'message': f'🔄 LR випадок: спочатку лівий поворот навколо {node.left.key}',
                'highlight': [node.key, node.left.key],
                'type': 'rotate'
            })
            node.left = self.left_rotate(node.left)
            self.steps.append({
                'tree': self.copy_tree(node),
                'message': f'🔄 Тепер правий поворот навколо {node.key}',
                'highlight': [node.key],
                'type': 'rotate'
            })
            node = self.right_rotate(node)
            self.steps.append({
                'tree': self.copy_tree(node),
                'message': f'✅ Подвійний поворот завершено',
                'highlight': [node.key],
                'type': 'balanced'
            })

        # RL випадок
        elif balance < -1 and key < node.right.key:
            self.steps.append({
                'tree': self.copy_tree(node),
                'message': f'🔄 RL випадок: спочатку правий поворот навколо {node.right.key}',
                'highlight': [node.key, node.right.key],
                'type': 'rotate'
            })
            node.right = self.right_rotate(node.right)
            self.steps.append({
                'tree': self.copy_tree(node),
                'message': f'🔄 Тепер лівий поворот навколо {node.key}',
                'highlight': [node.key],
                'type': 'rotate'
            })
            node = self.left_rotate(node)
            self.steps.append({
                'tree': self.copy_tree(node),
                'message': f'✅ Подвійний поворот завершено',
                'highlight': [node.key],
                'type': 'balanced'
            })

        return node


class AVLStepByStepVisualizer:
    """Покрокова візуалізація AVL-дерева"""

    def __init__(self, master):
        self.master = master
        self.master.title("AVL Дерево - Покрокова Анімація")
        self.master.geometry("1400x900")
        self.master.configure(bg='#f0f0f0')

        self.avl = AVLTree()
        self.root = None
        self.values = []
        self.current_step = 0
        self.is_playing = False
        self.animation_speed = 1000

        self._setup_ui()

    def _setup_ui(self):
        """Налаштування інтерфейсу"""
        # Верхня панель
        top_frame = tk.Frame(self.master, bg='#2c3e50', height=80)
        top_frame.pack(side=tk.TOP, fill=tk.X, padx=5, pady=5)

        title = tk.Label(top_frame, text="AVL Дерево - Покрокова Анімація",
                        font=('Arial', 22, 'bold'), fg='white', bg='#2c3e50')
        title.pack(pady=15)

        # Панель вводу елементів
        input_frame = tk.Frame(self.master, bg='#ecf0f1', height=120)
        input_frame.pack(side=tk.TOP, fill=tk.X, padx=5, pady=5)

        # Перший рядок - введення елементів
        row1 = tk.Frame(input_frame, bg='#ecf0f1')
        row1.pack(pady=10)

        tk.Label(row1, text="Додати елементи (через пробіл або кому):",
                font=('Arial', 12, 'bold'), bg='#ecf0f1').pack(side=tk.LEFT, padx=10)

        self.entry_values = tk.Entry(row1, font=('Arial', 12), width=40)
        self.entry_values.pack(side=tk.LEFT, padx=5)
        self.entry_values.bind('<Return>', lambda e: self.add_values())

        btn_add = tk.Button(row1, text="➕ Додати", font=('Arial', 11, 'bold'),
                           bg='#27ae60', fg='white', padx=20, pady=5,
                           command=self.add_values)
        btn_add.pack(side=tk.LEFT, padx=5)

        btn_random = tk.Button(row1, text="🎲 Випадкові (7 шт)", font=('Arial', 11, 'bold'),
                              bg='#3498db', fg='white', padx=15, pady=5,
                              command=self.add_random)
        btn_random.pack(side=tk.LEFT, padx=5)

        btn_clear_input = tk.Button(row1, text="🗑️ Очистити список", font=('Arial', 11, 'bold'),
                                    bg='#e74c3c', fg='white', padx=15, pady=5,
                                    command=self.clear_values)
        btn_clear_input.pack(side=tk.LEFT, padx=5)

        # Другий рядок - список елементів та кнопка запуску
        row2 = tk.Frame(input_frame, bg='#ecf0f1')
        row2.pack(pady=5)

        tk.Label(row2, text="Елементи для вставки:",
                font=('Arial', 11), bg='#ecf0f1').pack(side=tk.LEFT, padx=10)

        self.values_label = tk.Label(row2, text="[]",
                                     font=('Arial', 11, 'bold'), bg='white',
                                     fg='#2c3e50', relief=tk.SUNKEN, padx=10, pady=5)
        self.values_label.pack(side=tk.LEFT, padx=5)

        btn_build = tk.Button(row2, text="▶️ ПОБУДУВАТИ ДЕРЕВО", font=('Arial', 14, 'bold'),
                             bg='#e67e22', fg='white', padx=30, pady=10,
                             command=self.build_tree)
        btn_build.pack(side=tk.LEFT, padx=20)

        # Панель управління анімацією
        control_frame = tk.Frame(self.master, bg='#34495e', height=100)
        control_frame.pack(side=tk.TOP, fill=tk.X, padx=5, pady=5)

        # Кнопки управління
        btn_frame = tk.Frame(control_frame, bg='#34495e')
        btn_frame.pack(pady=15)

        self.btn_first = tk.Button(btn_frame, text="⏮ Початок", font=('Arial', 11, 'bold'),
                                   bg='#7f8c8d', fg='white', padx=15, pady=8,
                                   command=self.first_step, state=tk.DISABLED)
        self.btn_first.pack(side=tk.LEFT, padx=5)

        self.btn_prev = tk.Button(btn_frame, text="◀ Назад", font=('Arial', 11, 'bold'),
                                 bg='#7f8c8d', fg='white', padx=15, pady=8,
                                 command=self.prev_step, state=tk.DISABLED)
        self.btn_prev.pack(side=tk.LEFT, padx=5)

        self.btn_play = tk.Button(btn_frame, text="▶ Грати", font=('Arial', 12, 'bold'),
                                 bg='#27ae60', fg='white', padx=25, pady=8,
                                 command=self.play_pause, state=tk.DISABLED)
        self.btn_play.pack(side=tk.LEFT, padx=10)

        self.btn_next = tk.Button(btn_frame, text="Вперед ▶", font=('Arial', 11, 'bold'),
                                 bg='#7f8c8d', fg='white', padx=15, pady=8,
                                 command=self.next_step, state=tk.DISABLED)
        self.btn_next.pack(side=tk.LEFT, padx=5)

        self.btn_last = tk.Button(btn_frame, text="Кінець ⏭", font=('Arial', 11, 'bold'),
                                 bg='#7f8c8d', fg='white', padx=15, pady=8,
                                 command=self.last_step, state=tk.DISABLED)
        self.btn_last.pack(side=tk.LEFT, padx=5)

        # Швидкість
        speed_frame = tk.Frame(control_frame, bg='#34495e')
        speed_frame.pack(pady=5)

        tk.Label(speed_frame, text="Швидкість:", font=('Arial', 11),
                fg='white', bg='#34495e').pack(side=tk.LEFT, padx=5)

        self.speed_var = tk.IntVar(value=1000)
        speed_scale = tk.Scale(speed_frame, from_=200, to=3000,
                              orient=tk.HORIZONTAL, variable=self.speed_var,
                              command=self.update_speed, bg='#34495e',
                              fg='white', length=200)
        speed_scale.pack(side=tk.LEFT, padx=5)

        tk.Label(speed_frame, text="мс", font=('Arial', 10),
                fg='white', bg='#34495e').pack(side=tk.LEFT, padx=5)

        # Лічильник кроків
        self.step_label = tk.Label(control_frame, text="Крок: 0 / 0",
                                   font=('Arial', 12, 'bold'), fg='white', bg='#34495e')
        self.step_label.pack(pady=5)

        # Інформаційна панель
        info_frame = tk.Frame(self.master, bg='#ecf0f1', height=70)
        info_frame.pack(side=tk.TOP, fill=tk.X, padx=5, pady=5)

        self.info_label = tk.Label(info_frame,
                                   text="Введіть елементи та натисніть 'ПОБУДУВАТИ ДЕРЕВО'",
                                   font=('Arial', 13, 'bold'), bg='#ecf0f1', fg='#2c3e50',
                                   wraplength=1300, justify=tk.CENTER)
        self.info_label.pack(pady=15)

        # Canvas для малювання
        canvas_frame = tk.Frame(self.master, bg='white')
        canvas_frame.pack(side=tk.TOP, fill=tk.BOTH, expand=True, padx=5, pady=5)

        self.canvas = tk.Canvas(canvas_frame, bg='white', highlightthickness=2,
                               highlightbackground='#bdc3c7')
        self.canvas.pack(fill=tk.BOTH, expand=True)

        # Початкова підказка
        self.canvas.create_text(700, 300, text="Додайте елементи для початку роботи",
                               font=('Arial', 20, 'italic'), fill='#bdc3c7',
                               tags='hint')

    def add_values(self):
        """Додати значення до списку"""
        try:
            text = self.entry_values.get().strip()
            if not text:
                return

            # Розділяємо по пробілах або комах
            new_values = []
            for item in text.replace(',', ' ').split():
                new_values.append(int(item))

            self.values.extend(new_values)
            self.entry_values.delete(0, tk.END)
            self.update_values_display()

        except ValueError:
            messagebox.showerror("Помилка", "Введіть коректні цілі числа!")

    def add_random(self):
        """Додати випадкові елементи"""
        import random
        new_values = random.sample(range(1, 100), 7)
        self.values.extend(new_values)
        self.update_values_display()

    def clear_values(self):
        """Очистити список значень"""
        self.values = []
        self.update_values_display()

    def update_values_display(self):
        """Оновити відображення списку"""
        self.values_label.config(text=str(self.values))

    def build_tree(self):
        """Побудувати дерево та створити кроки"""
        if not self.values:
            messagebox.showinfo("Інформація", "Додайте спочатку елементи!")
            return

        # Скидаємо попереднє дерево
        self.avl = AVLTree()
        self.root = None
        self.current_step = 0

        # Додаємо початковий крок
        self.avl.steps.append({
            'tree': None,
            'message': f'Початок побудови дерева. Буде вставлено елементи: {self.values}',
            'highlight': [],
            'type': 'start'
        })

        # Вставляємо елементи
        for value in self.values:
            self.root = self.avl.insert_with_steps(self.root, value)

        # Додаємо фінальний крок
        self.avl.steps.append({
            'tree': self.avl.copy_tree(self.root),
            'message': '🎉 Дерево повністю побудовано та збалансовано!',
            'highlight': [],
            'type': 'finish'
        })

        # Активуємо кнопки
        self.btn_first.config(state=tk.NORMAL)
        self.btn_prev.config(state=tk.NORMAL)
        self.btn_play.config(state=tk.NORMAL)
        self.btn_next.config(state=tk.NORMAL)
        self.btn_last.config(state=tk.NORMAL)

        # Показуємо перший крок
        self.show_step()

        messagebox.showinfo("Готово",
                          f"Створено {len(self.avl.steps)} кроків анімації!\n"
                          f"Використовуйте кнопки для перегляду.")

    def update_speed(self, value):
        """Оновити швидкість"""
        self.animation_speed = int(value)

    def first_step(self):
        """Перший крок"""
        self.is_playing = False
        self.btn_play.config(text="▶ Грати")
        self.current_step = 0
        self.show_step()

    def prev_step(self):
        """Попередній крок"""
        self.is_playing = False
        self.btn_play.config(text="▶ Грати")
        if self.current_step > 0:
            self.current_step -= 1
            self.show_step()

    def next_step(self):
        """Наступний крок"""
        if self.current_step < len(self.avl.steps) - 1:
            self.current_step += 1
            self.show_step()
        else:
            self.is_playing = False
            self.btn_play.config(text="▶ Грати")

    def last_step(self):
        """Останній крок"""
        self.is_playing = False
        self.btn_play.config(text="▶ Грати")
        self.current_step = len(self.avl.steps) - 1
        self.show_step()

    def play_pause(self):
        """Відтворити/пауза"""
        self.is_playing = not self.is_playing
        if self.is_playing:
            self.btn_play.config(text="⏸ Пауза", bg='#e74c3c')
            self.play_animation()
        else:
            self.btn_play.config(text="▶ Грати", bg='#27ae60')

    def play_animation(self):
        """Відтворити анімацію"""
        if self.is_playing and self.current_step < len(self.avl.steps) - 1:
            self.next_step()
            self.master.after(self.animation_speed, self.play_animation)
        else:
            self.is_playing = False
            self.btn_play.config(text="▶ Грати", bg='#27ae60')

    def show_step(self):
        """Показати поточний крок"""
        if not self.avl.steps:
            return

        step = self.avl.steps[self.current_step]

        # Оновити лічильник
        self.step_label.config(text=f"Крок: {self.current_step + 1} / {len(self.avl.steps)}")

        # Оновити повідомлення
        self.info_label.config(text=step['message'])

        # Намалювати дерево
        self.draw_tree(step['tree'], step.get('highlight', []), step.get('type', 'normal'))

    def draw_tree(self, root, highlight, step_type):
        """Намалювати дерево"""
        self.canvas.delete('all')

        if not root:
            msg = "Дерево ще не створено" if step_type == 'start' else "Порожнє дерево"
            self.canvas.create_text(700, 300, text=msg,
                                   font=('Arial', 18, 'italic'), fill='#95a5a6')
            return

        # Обчислити позиції
        positions = {}
        self._calculate_positions(root, 700, 80, 350, positions)

        # Малювати ребра
        self._draw_edges(root, positions)

        # Малювати вузли
        self._draw_nodes(root, positions, highlight)

    def _calculate_positions(self, node, x, y, dx, positions):
        """Обчислити позиції вузлів"""
        if not node:
            return

        positions[node.key] = (x, y)

        if node.left:
            self._calculate_positions(node.left, x - dx, y + 90, dx * 0.55, positions)

        if node.right:
            self._calculate_positions(node.right, x + dx, y + 90, dx * 0.55, positions)

    def _draw_edges(self, node, positions):
        """Намалювати ребра"""
        if not node:
            return

        x1, y1 = positions[node.key]

        if node.left:
            x2, y2 = positions[node.left.key]
            self.canvas.create_line(x1, y1 + 30, x2, y2 - 30,
                                   width=3, fill='#7f8c8d', arrow=tk.LAST,
                                   arrowshape=(12, 15, 6))
            self._draw_edges(node.left, positions)

        if node.right:
            x2, y2 = positions[node.right.key]
            self.canvas.create_line(x1, y1 + 30, x2, y2 - 30,
                                   width=3, fill='#7f8c8d', arrow=tk.LAST,
                                   arrowshape=(12, 15, 6))
            self._draw_edges(node.right, positions)

    def _draw_nodes(self, node, positions, highlight):
        """Намалювати вузли"""
        if not node:
            return

        x, y = positions[node.key]
        balance = self.avl.get_balance(node)

        # Визначити колір
        if node.key in highlight:
            color = '#FFD700'
            outline = '#F39C12'
            width = 5
        elif abs(balance) > 1:
            color = '#ffcccc'
            outline = '#e74c3c'
            width = 4
        else:
            color = '#90EE90'
            outline = '#27ae60'
            width = 3

        # Малювати коло
        self.canvas.create_oval(x - 30, y - 30, x + 30, y + 30,
                               fill=color, outline=outline, width=width)

        # Значення
        self.canvas.create_text(x, y, text=str(node.key),
                               font=('Arial', 18, 'bold'), fill='black')

        # Інформація
        info = f'h:{node.height} b:{balance:+d}'
        self.canvas.create_text(x, y + 50, text=info,
                               font=('Arial', 10, 'bold'), fill='#2c3e50')

        self._draw_nodes(node.left, positions, highlight)
        self._draw_nodes(node.right, positions, highlight)


def main():
    """Запустити застосунок"""
    root = tk.Tk()
    app = AVLStepByStepVisualizer(root)
    root.mainloop()


if __name__ == "__main__":
    main()
