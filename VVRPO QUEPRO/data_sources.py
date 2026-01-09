from shapes import Parallelepiped, RightTriangularPrism, ShapeList

class ConstDataSource:
    """
    Класс для создания списка фигур с заданным количеством элементов.
    """
    def __init__(self, cnt):
        self.size = cnt
        self.shape_list = None

    def create_shape_list(self):
        self.shape_list = ShapeList()
        for i in range(self.size):
            if i % 2 == 0:
                # Параллелепипед
                self.shape_list.add_shape(Parallelepiped(2, 3, 4))
            else:
                # Призма с прямоугольным треугольником в основании
                self.shape_list.add_shape(RightTriangularPrism(3, 4, 5))
        return self.shape_list

class StringDataSource:
    """
    Класс для создания списка фигур из строки.
    Формат строки:
    - Для параллелепипеда: "a b c 1"
    - Для призмы: "a b h 2"
    """
    def __init__(self, st):
        self.shape_list = None
        self.str = st

    def create_shape_list(self):
        self.shape_list = ShapeList()
        mas = self.str.split()
        if len(mas) == 4:
            a, b, c = list(map(float, mas[:3]))
            shape_type = int(mas[3])
            if shape_type == 1:
                # Параллелепипед
                self.shape_list.add_shape(Parallelepiped(a, b, c))
            elif shape_type == 2:
                # Призма с прямоугольным треугольником в основании
                self.shape_list.add_shape(RightTriangularPrism(a, b, c))
        return self.shape_list

class TextDataSource:
    """
    Класс для чтения списка фигур из текстового файла.
    Формат строки:
    - Для параллелепипеда: a b c 1
    - Для призмы: a b h 2
    """
    def __init__(self, file):
        self.file = file
        self.shape_list = None

    def create_shape_list(self):
        self.shape_list = ShapeList()
        for line in self.file:
            line = line.strip()
            if not line:
                continue
            parts = line.split()
            if len(parts) == 4:
                a, b, c = list(map(float, parts[:3]))
                shape_type = int(parts[3])
                if shape_type == 1:
                    # Параллелепипед
                    self.shape_list.add_shape(Parallelepiped(a, b, c))
                elif shape_type == 2:
                    # Призма с прямоугольным треугольником в основании
                    self.shape_list.add_shape(RightTriangularPrism(a, b, c))
        return self.shape_list