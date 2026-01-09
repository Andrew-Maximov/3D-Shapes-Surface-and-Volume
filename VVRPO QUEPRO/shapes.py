import math

class ShapeList:
    def __init__(self):
        self.shapes = []

    def add_shape(self, shape):
        self.shapes.append(shape)

    def clear_shapes(self):
        self.shapes.clear()

    def get_total_surface_area(self):
        total_surface_area = 0
        for shape in self.shapes:
            total_surface_area += shape.get_surface_area()
        return total_surface_area

    def get_total_volume(self):
        total_volume = 0
        for shape in self.shapes:
            total_volume += shape.get_volume()
        return total_volume

class Parallelepiped:
    """
    Класс параллелепипеда
    """
    def __init__(self, a, b, c):
        self.a: float = a
        self.b: float = b
        self.c: float = c

    def get_surface_area(self):
        return 2 * (self.a * self.b + self.a * self.c + self.b * self.c)

    def get_volume(self):
        return self.a * self.b * self.c

class RightTriangularPrism:
    """
    Класс призмы с прямоугольным треугольником в основании
    """
    def __init__(self, a, b, h):
        self.a: float = a
        self.b: float = b
        self.h: float = h

    def get_surface_area(self):
        c = math.sqrt(self.a**2 + self.b**2)
        base_area = (self.a * self.b) / 2
        lateral_area = (self.a + self.b + c) * self.h
        return 2 * base_area + lateral_area

    def get_volume(self):
        return (self.a * self.b / 2) * self.h