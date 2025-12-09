import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import networkx as nx
from avl_tree import AVLTree, Node
import time


class AVLAnimator:
    """Клас для анімації AVL-дерева"""

    def __init__(self):
        self.avl = AVLTree()
        self.root = None
        self.frames = []
        self.fig, self.ax = plt.subplots(figsize=(14, 10))

    def add_frame(self, title, highlight_nodes=None, rotation_info=None):
        """Додати кадр анімації"""
        if highlight_nodes is None:
            highlight_nodes = []

        frame = {
            'tree': self._copy_tree(self.root),
            'title': title,
            'highlight': highlight_nodes,
            'rotation_info': rotation_info
        }
        self.frames.append(frame)

    def _copy_tree(self, node):
        """Створити копію дерева для кадру"""
        if not node:
            return None
        new_node = Node(node.key)
        new_node.height = node.height
        new_node.left = self._copy_tree(node.left)
        new_node.right = self._copy_tree(node.right)
        return new_node

    def _get_tree_positions(self, node, x=0, y=0, layer=1, pos=None, parent=None):
        """Обчислити позиції вузлів для відображення"""
        if pos is None:
            pos = {}

        if node:
            pos[node.key] = (x, y)

            dx = 4 / (2 ** layer)

            if node.left:
                self._get_tree_positions(node.left, x - dx, y - 1, layer + 1, pos, node)
            if node.right:
                self._get_tree_positions(node.right, x + dx, y - 1, layer + 1, pos, node)

        return pos

    def _draw_tree(self, root, title, highlight_nodes, rotation_info):
        """Намалювати дерево"""
        self.ax.clear()
        self.ax.set_xlim(-5, 5)
        self.ax.set_ylim(-6, 1)
        self.ax.axis('off')

        # Заголовок
        self.ax.text(0, 0.8, title, ha='center', fontsize=16, fontweight='bold')

        if rotation_info:
            self.ax.text(0, 0.5, rotation_info, ha='center', fontsize=12,
                        color='red', style='italic')

        if not root:
            self.ax.text(0, -3, 'Дерево порожнє', ha='center', fontsize=14)
            return

        # Отримати позиції вузлів
        pos = self._get_tree_positions(root)

        # Малювати ребра
        self._draw_edges(root, pos)

        # Малювати вузли
        self._draw_nodes(root, pos, highlight_nodes)

    def _draw_edges(self, node, pos):
        """Намалювати ребра дерева"""
        if not node:
            return

        x1, y1 = pos[node.key]

        if node.left:
            x2, y2 = pos[node.left.key]
            arrow = FancyArrowPatch((x1, y1 - 0.15), (x2, y2 + 0.15),
                                   arrowstyle='-', color='gray',
                                   linewidth=2, zorder=1)
            self.ax.add_patch(arrow)
            self._draw_edges(node.left, pos)

        if node.right:
            x2, y2 = pos[node.right.key]
            arrow = FancyArrowPatch((x1, y1 - 0.15), (x2, y2 + 0.15),
                                   arrowstyle='-', color='gray',
                                   linewidth=2, zorder=1)
            self.ax.add_patch(arrow)
            self._draw_edges(node.right, pos)

    def _draw_nodes(self, node, pos, highlight_nodes):
        """Намалювати вузли дерева"""
        if not node:
            return

        x, y = pos[node.key]
        balance = self.avl.get_balance(node)

        # Визначити колір вузла
        if node.key in highlight_nodes:
            color = '#ffcccc'
            edge_color = 'red'
            linewidth = 3
        elif abs(balance) > 1:
            color = '#ffcccc'
            edge_color = 'red'
            linewidth = 2
        else:
            color = '#90EE90'
            edge_color = 'darkgreen'
            linewidth = 2

        # Малювати вузол
        circle = plt.Circle((x, y), 0.3, color=color, ec=edge_color,
                          linewidth=linewidth, zorder=3)
        self.ax.add_patch(circle)

        # Значення вузла
        self.ax.text(x, y, str(node.key), ha='center', va='center',
                    fontsize=14, fontweight='bold', zorder=4)

        # Інформація про баланс і висоту
        info_text = f'h={node.height}\nb={balance:+d}'
        self.ax.text(x, y - 0.5, info_text, ha='center', va='top',
                    fontsize=8, color='blue', zorder=4)

        self._draw_nodes(node.left, pos, highlight_nodes)
        self._draw_nodes(node.right, pos, highlight_nodes)

    def insert_with_animation(self, key):
        """Вставка з анімацією"""
        self.add_frame(f'Початковий стан перед вставкою {key}')

        self.root = self._insert_animated(self.root, key)

        self.add_frame(f'Вставка {key} завершена. Дерево збалансоване!')

    def _insert_animated(self, node, key, path=None):
        """Вставка з записом кадрів"""
        if path is None:
            path = []

        # Звичайна вставка
        if not node:
            new_node = Node(key)
            # Тимчасово додаємо до дерева для візуалізації
            return new_node

        path.append(node.key)

        if key < node.key:
            self.add_frame(f'Йдемо ліворуч від {node.key}', highlight_nodes=path)
            node.left = self._insert_animated(node.left, key, path)
        elif key > node.key:
            self.add_frame(f'Йдемо праворуч від {node.key}', highlight_nodes=path)
            node.right = self._insert_animated(node.right, key, path)
        else:
            return node

        # Оновлюємо висоту
        self.avl.update_height(node)

        # Отримуємо баланс
        balance = self.avl.get_balance(node)

        if abs(balance) > 1:
            self.add_frame(f'Незбалансований вузол {node.key} (баланс={balance:+d})',
                         highlight_nodes=[node.key])

        # Балансування
        # LL випадок
        if balance > 1 and key < node.left.key:
            self.add_frame(f'LL випадок: правий поворот навколо {node.key}',
                         highlight_nodes=[node.key, node.left.key],
                         rotation_info='Правий поворот ↻')
            node = self.avl.right_rotate(node)
            self.add_frame(f'Правий поворот завершено',
                         highlight_nodes=[node.key])

        # RR випадок
        elif balance < -1 and key > node.right.key:
            self.add_frame(f'RR випадок: лівий поворот навколо {node.key}',
                         highlight_nodes=[node.key, node.right.key],
                         rotation_info='Лівий поворот ↺')
            node = self.avl.left_rotate(node)
            self.add_frame(f'Лівий поворот завершено',
                         highlight_nodes=[node.key])

        # LR випадок
        elif balance > 1 and key > node.left.key:
            self.add_frame(f'LR випадок: лівий поворот навколо {node.left.key}',
                         highlight_nodes=[node.key, node.left.key],
                         rotation_info='Подвійний поворот: спочатку лівий ↺')
            node.left = self.avl.left_rotate(node.left)
            self.add_frame(f'Тепер правий поворот навколо {node.key}',
                         highlight_nodes=[node.key],
                         rotation_info='Потім правий поворот ↻')
            node = self.avl.right_rotate(node)
            self.add_frame(f'Подвійний поворот завершено',
                         highlight_nodes=[node.key])

        # RL випадок
        elif balance < -1 and key < node.right.key:
            self.add_frame(f'RL випадок: правий поворот навколо {node.right.key}',
                         highlight_nodes=[node.key, node.right.key],
                         rotation_info='Подвійний поворот: спочатку правий ↻')
            node.right = self.avl.right_rotate(node.right)
            self.add_frame(f'Тепер лівий поворот навколо {node.key}',
                         highlight_nodes=[node.key],
                         rotation_info='Потім лівий поворот ↺')
            node = self.avl.left_rotate(node)
            self.add_frame(f'Подвійний поворот завершено',
                         highlight_nodes=[node.key])

        return node

    def animate(self, interval=1000, save_as=None):
        """Створити анімацію"""
        def update(frame_num):
            if frame_num < len(self.frames):
                frame = self.frames[frame_num]
                self._draw_tree(frame['tree'], frame['title'],
                              frame['highlight'], frame['rotation_info'])

        anim = animation.FuncAnimation(self.fig, update,
                                      frames=len(self.frames),
                                      interval=interval, repeat=True)

        if save_as:
            print(f"Збереження анімації як {save_as}...")
            anim.save(save_as, writer='pillow', fps=1)
            print("Збережено!")

        plt.show()


def main():
    """Демонстрація анімації"""
    animator = AVLAnimator()

    print("=== Анімація AVL-дерева ===\n")
    print("Вставляємо елементи: 10, 20, 30, 40, 50, 25\n")

    values = [10, 20, 30, 40, 50, 25]

    for value in values:
        print(f"Вставка {value}...")
        animator.insert_with_animation(value)

    print(f"\nСтворено {len(animator.frames)} кадрів анімації")
    print("Запуск анімації...")
    print("\nЗакрийте вікно для завершення програми")

    # Запустити анімацію (1 секунда на кадр)
    # Можна зберегти як GIF: save_as='avl_animation.gif'
    animator.animate(interval=1500)


if __name__ == "__main__":
    main()
