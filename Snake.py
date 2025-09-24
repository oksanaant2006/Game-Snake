import turtle as t


class Snake:
    def __init__(self, head_color, tail_color):
        self.head_color = head_color
        self.tail_color = tail_color
        self.step = 20
        self._create_initial_snake()

    def _create_initial_snake(self):
        # Создаём голову
        self.head = t.Turtle()
        self.head.penup()
        self.head.shape('turtle')
        self.head.color(self.head_color)
        self.head.goto(0, 0)
        self.head.setheading(0)

        # Создаём хвост из 3 сегментов
        self.tail = []
        start_x = -self.step
        for i in range(2):
            segment = t.Turtle()
            segment.penup()
            segment.shape('turtle')
            segment.color(self.tail_color)
            segment.goto(start_x - i * self.step, 0)
            segment.setheading(0)
            self.tail.append(segment)

    def reset(self):
        # Удаляем текущих черепашек
        self.head.hideturtle()
        for seg in self.tail:
            seg.hideturtle()
        # Создаём заново
        self._create_initial_snake()

    def grow(self):
        # Добавляем новый сегмент у хвоста (в позиции последнего сегмента)
        last = self.tail[0] if self.tail else self.head
        new_seg = t.Turtle()
        new_seg.penup()
        new_seg.shape('turtle')
        new_seg.color(self.tail_color)
        new_seg.goto(last.pos())
        new_seg.setheading(last.heading())
        # Вставляем в начало, так как в move мы смещаем с конца к голове
        self.tail.insert(0, new_seg)

    def get_all_positions(self):
        positions = [self.head.pos()]
        positions.extend(seg.pos() for seg in self.tail)
        return positions

    def move(self, direction):
        # Устанавливаем направление
        if direction == 'Up':
            self.head.setheading(90)
        elif direction == 'Down':
            self.head.setheading(270)
        elif direction == 'Left':
            self.head.setheading(180)
        elif direction == 'Right':
            self.head.setheading(0)

        # Двигаем хвост: каждый сегмент занимает позицию следующего за ним
        for i in range(0, len(self.tail) - 1):
            (x, y) = self.tail[i + 1].pos()
            h = self.tail[i + 1].heading()
            self.tail[i].goto(x, y)
            self.tail[i].setheading(h)
        if self.tail:
            self.tail[-1].goto(self.head.pos())
            self.tail[-1].setheading(self.head.heading())

        # Двигаем голову
        self.head.forward(self.step)
        t.update()
