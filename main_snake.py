import turtle as t
import random
import math
import Snake as snake


class Board:
    def __init__(self, size_x, size_y):
        # Размеры ИГРОВОГО ПОЛЯ (внутренний прямоугольник)
        self.SIZE_X = size_x
        self.SIZE_Y = size_y
        self.half_x = self.SIZE_X // 2
        self.half_y = self.SIZE_Y // 2

        # Настройка окна
        self.win = t.Screen()
        # Делаем окно чуть больше, чтобы над полем был счётчик и кнопка
        self.win.setup(width=self.SIZE_X + 200, height=self.SIZE_Y + 200)
        self.win.title("Snake")
        # Светло-светло зелёный фон окна
        self.win.bgcolor('#eee8aa')
        self.win.tracer(0)

        # Служебные переменные
        self.direction = 'Right'
        self.direction2 = 'Right'
        self.game_over = False
        self.score_red = 0
        self.score_blue = 0
        self.speed_ms = 100

        # Объекты
        self.snake = snake.Snake('red', 'pink')
        # Вторая змейка (синяя голова, голубой хвост)
        self.snake2 = snake.Snake('blue', 'lightblue')
        # Список змей для цикла отрисовки/логики
        self.snakes = [self.snake, self.snake2]
        # Два яблока: зелёное и жёлтое
        self.apple_green = t.Turtle()
        self.apple_green.penup()
        self.apple_green.shape('circle')
        self.apple_green.color('#8b008b')

        self.apple_yellow = t.Turtle()
        self.apple_yellow.penup()
        self.apple_yellow.shape('circle')
        self.apple_yellow.color('yellow')

        self.border = t.Turtle()
        self.border.hideturtle()
        self.border.penup()
        self.border.color('burlywood')

        # Черепаха для декоративного рисунка (цветок)
        self.flower = t.Turtle()
        self.flower.hideturtle()
        self.flower.penup()

        self.hud = t.Turtle()
        self.hud.hideturtle()
        self.hud.penup()
        self.hud.color('black')

        # Заголовок игры
        self.title_label = t.Turtle()
        self.title_label.hideturtle()
        self.title_label.penup()
        self.title_label.color('#000000')

        self.restart_btn = t.Turtle()
        self.restart_btn.penup()
        self.restart_btn.shape('square')
        self.restart_btn.color('lightgray')
        self.restart_btn.shapesize(stretch_wid=1.2, stretch_len=6)
        self.restart_btn.hideturtle()

        # Отдельная подпись для кнопки, чтобы не стиралась при обновлении счёта
        self.btn_label = t.Turtle()
        self.btn_label.hideturtle()
        self.btn_label.penup()
        self.btn_label.color('black')

        # Управление
        self.win.onkeypress(lambda: self.set_direction('Up'), 'Up')
        self.win.onkeypress(lambda: self.set_direction('Down'), 'Down')
        self.win.onkeypress(lambda: self.set_direction('Left'), 'Left')
        self.win.onkeypress(lambda: self.set_direction('Right'), 'Right')
        # Управление второй змейкой: A,S,D,W => вправо, вниз, влево, вверх (по заданию)
        self.win.onkeypress(lambda: self.set_direction2('Right'), 'd')
        self.win.onkeypress(lambda: self.set_direction2('Down'), 's')
        self.win.onkeypress(lambda: self.set_direction2('Left'), 'a')
        self.win.onkeypress(lambda: self.set_direction2('Up'), 'w')
        
        self.win.listen()

        # Рисуем поле и интерфейс
        self.draw_field()
        self.draw_flower()
        self.place_restart_button()
        self.update_hud()
        # Пишем заголовок один раз вверху экрана
        self.title_label.goto(0, self.half_y + 60)
        self.title_label.write("Игра Змейка", align='center', font=('Arial', 18, 'bold'))
        # Расставляем вторую змейку и яблоки, исключая пересечения
        self.place_snake2()
        self.place_apple(self.apple_green)
        self.place_apple(self.apple_yellow)
        self.ensure_apples_separate()

        # Запускаем цикл
        self.win.update()
        self.loop()

    # --- Интерфейс и поле ---
    def draw_field(self):
        self.border.clear()
        # Рисуем заливку поля светло-зелёным и толстую светло-коричневую рамку
        self.border.goto(-self.half_x, -self.half_y)
        self.border.pendown()
        self.border.pensize(8)
        self.border.color('burlywood', '#9acd32')
        self.border.begin_fill()
        for _ in range(2):
            self.border.forward(self.SIZE_X)
            self.border.left(90)
            self.border.forward(self.SIZE_Y)
            self.border.left(90)
        self.border.end_fill()
        self.border.penup()

    def draw_flower(self):
        # Утилита для штамповки одного цветка
        def stamp_flower(cx, cy):
            self.flower.shape('circle')
            # Лепестки
            self.flower.color('#ff69b4')
            self.flower.shapesize(stretch_wid=1.4, stretch_len=1.4)
            radius = 17
            for deg in range(0, 360, 60):
                rad = math.radians(deg)
                x = cx + radius * math.cos(rad)
                y = cy + radius * math.sin(rad)
                self.flower.goto(x, y)
                self.flower.stamp()
            # Серединка
            self.flower.color('#ffff00')
            self.flower.shapesize(stretch_wid=1.2, stretch_len=1.2)
            self.flower.goto(cx, cy)
            self.flower.stamp()

        # Очищаем прошлые штампы
        self.flower.clearstamps()
        # Центр между рамкой и правой границей окна (учитываем текущую настройку 80px)
        mid_right_x = self.half_x + 50
        mid_right_y = 0
        stamp_flower(mid_right_x, mid_right_y)

        # Цветы в правом верхнем и правом нижнем углах окна, с небольшим отступом
        margin = 30
        right_edge = self.half_x + 80
        top_edge = self.half_y + 80
        stamp_flower(right_edge - margin, top_edge - margin)
        stamp_flower(right_edge - margin, -top_edge + margin)

        # Аналогично слева: центр между рамкой и левой границей окна
        mid_left_x = -self.half_x - 50
        mid_left_y = 0
        stamp_flower(mid_left_x, mid_left_y)
        # Цветы в левом верхнем и левом нижнем углах окна
        left_edge = -self.half_x - 80
        stamp_flower(left_edge + margin, top_edge - margin)
        stamp_flower(left_edge + margin, -top_edge + margin)

    def update_hud(self):
        self.hud.clear()
        # Счёт красной (красным)
        self.hud.color('red')
        self.hud.goto(-140, self.half_y + 30)
        self.hud.write(f"Красная: {self.score_red}", align='center', font=('Arial', 16, 'bold'))
        # Счёт синей (синим) — число сразу после двоеточия
        self.hud.color('blue')
        self.hud.goto(140, self.half_y + 30)
        self.hud.write(f"Синяя: {self.score_blue}", align='center', font=('Arial', 16, 'bold'))
        # Вернём цвет для прочих надписей
        self.hud.color('black')

    def place_restart_button(self):
        # Позиционируем кнопку "Начать заново" по центру под рамкой
        btn_y = -self.half_y - 40
        btn_x = 0
        self.restart_btn.goto(btn_x, btn_y)
        # Задаём цвета кнопки: рамка (pencolor) и заливка (fillcolor)
        self.restart_btn.color('#ff6347', '#ffe4e1')
        # Рисуем кнопку штампом и скрываем черепаху, чтобы не перекрывала текст
        self.restart_btn.showturtle()
        # Увеличиваем кнопку в 1.3 раза и утолщаем рамку (outline)
        self.restart_btn.shapesize(stretch_wid=1.2*1.3, stretch_len=6*1.3, outline=4)
        self.restart_btn.stamp()
        self.restart_btn.hideturtle()
        # Подписываем (используем отдельную черепаху, чтобы не очищалась вместе со счётом)
        self.btn_label.clear()
        # Центрируем текст относительно кнопки
        self.btn_label.goto(btn_x, btn_y - 12)
        self.btn_label.color('black')
        self.btn_label.write("начать заново", align='center', font=('Arial', 16, 'normal'))
        # Клик по области кнопки
        self.win.onclick(self.on_click)
        # Гарантируем отрисовку подписи поверх кнопки
        self.win.update()

    def on_click(self, x, y):
        # Определяем простую область вокруг кнопки
        bx, by = self.restart_btn.pos()
        # Учитываем увеличенный размер кнопки (1.3x)
        if abs(x - bx) <= 78 and abs(y - by) <= 20:
            self.restart()

    # --- Игровая логика ---
    def set_direction(self, new_dir):
        if self.game_over:
            return
        # Запрещаем разворот на 180 градусов
        opposites = {('Up', 'Down'), ('Down', 'Up'), ('Left', 'Right'), ('Right', 'Left')}
        if (self.direction, new_dir) in opposites:
            return
        self.direction = new_dir

    def set_direction2(self, new_dir):
        if self.game_over:
            return
        opposites = {('Up', 'Down'), ('Down', 'Up'), ('Left', 'Right'), ('Right', 'Left')}
        if (self.direction2, new_dir) in opposites:
            return
        self.direction2 = new_dir

    def loop(self):
        if not self.game_over:
            for snk, dr in zip(self.snakes, [self.direction, self.direction2]):
                snk.move(dr)
            self.check_collisions()
        self.win.update()
        self.win.ontimer(self.loop, self.speed_ms)

    def check_collisions(self):
        # Унифицированные проверки для обеих змей
        for snk in self.snakes:
            x, y = snk.head.pos()
            if x <= -self.half_x or x >= self.half_x or y <= -self.half_y or y >= self.half_y:
                self.end_game()
                return
            # Любая змейка может съесть оба яблока
            if snk.head.distance(self.apple_green) < 15:
                if snk is self.snake:
                    self.score_red += 1
                else:
                    self.score_blue += 1
                self.update_hud()
                snk.grow()
                self.place_apple(self.apple_green)
                self.ensure_apples_separate()
            if snk.head.distance(self.apple_yellow) < 15:
                if snk is self.snake:
                    self.score_red += 1
                else:
                    self.score_blue += 1
                self.update_hud()
                snk.grow()
                self.place_apple(self.apple_yellow)
                self.ensure_apples_separate()
            for seg in snk.tail:
                if snk.head.distance(seg) < 10:
                    self.end_game()
                    return

    def end_game(self):
        self.game_over = True
        # Сообщение по центру экрана
        self.hud.goto(0, 0)
        self.hud.write("Игра окончена", align='center', font=('Arial', 20, 'bold'))

    def restart(self):
        self.game_over = False
        self.score_red = 0
        self.score_blue = 0
        self.hud.clear()
        self.update_hud()
        self.snake.reset()
        self.snake2.reset()
        self.place_snake2()
        self.place_apple(self.apple_green)
        self.place_apple(self.apple_yellow)
        self.ensure_apples_separate()
        self.direction = 'Right'
        self.direction2 = 'Right'

    # --- Яблоко и спавн ---
    def random_grid_position(self):
        # Ограничим появление в пределах поля с шагом змейки
        step = self.snake.step
        # Увеличим отступы от границ, чтобы голова и хвост полностью умещались
        margin = step * 3
        min_x = -self.half_x + margin
        max_x = self.half_x - margin
        min_y = -self.half_y + margin
        max_y = self.half_y - margin

        x = random.randrange(int(min_x), int(max_x) + 1, step)
        y = random.randrange(int(min_y), int(max_y) + 1, step)
        return (x, y)

    def place_apple(self, apple_turtle):
        # Не на телах змей и не на месте другого яблока
        snake_positions = set((round(px), round(py)) for (px, py) in self.snake.get_all_positions())
        if hasattr(self, 'snake2') and self.snake2:
            snake_positions.update((round(px), round(py)) for (px, py) in self.snake2.get_all_positions())
        other_positions = set()
        if hasattr(self, 'apple_green') and hasattr(self, 'apple_yellow'):
            if apple_turtle is not self.apple_green:
                other_positions.add((round(self.apple_green.xcor()), round(self.apple_green.ycor())))
            if apple_turtle is not self.apple_yellow:
                other_positions.add((round(self.apple_yellow.xcor()), round(self.apple_yellow.ycor())))
        for _ in range(500):
            x, y = self.random_grid_position()
            if (x, y) not in snake_positions and (x, y) not in other_positions:
                apple_turtle.goto(x, y)
                return
        apple_turtle.goto(0, 0)

    def ensure_apples_separate(self):
        # Гарантируем, что яблоки не стоят в одной клетке
        pos_g = (round(self.apple_green.xcor()), round(self.apple_green.ycor()))
        pos_y = (round(self.apple_yellow.xcor()), round(self.apple_yellow.ycor()))
        if pos_g == pos_y:
            # Переставим жёлтое яблоко
            self.place_apple(self.apple_yellow)

    # --- Расстановка второй змейки ---
    def place_snake2(self):
        step = self.snake2.step
        # Позиции, занятые первой змейкой
        occupied = set((round(px), round(py)) for (px, py) in self.snake.get_all_positions())
        # Ищем позицию головы второй змейки, не пересекающую первую
        for _ in range(500):
            x, y = self.random_grid_position()
            if (x, y) not in occupied and (x - step, y) not in occupied and (x - 2*step, y) not in occupied:
                # Ставим голову и три сегмента хвоста в линию влево
                self.snake2.head.goto(x, y)
                self.snake2.head.setheading(0)
                # Убедимся, что у хвоста 3 сегмента; если больше — просто выровняем первые 3
                for i, seg in enumerate(self.snake2.tail[:3]):
                    seg.goto(x - (i + 1) * step, y)
                    seg.setheading(0)
                return
        # Если не нашли, ставим зеркально справа от центра
        # Учтём margin, чтобы хвост не выходил за край
        margin = step * 3
        x, y = max(margin, step), 0
        self.snake2.head.goto(x, y)
        self.snake2.head.setheading(0)
        for i, seg in enumerate(self.snake2.tail[:3]):
            seg.goto(x - (i + 1) * step, y)
            seg.setheading(0)


def game():
    Board(800, 520)
    t.mainloop()


if __name__ == '__main__':
    game()