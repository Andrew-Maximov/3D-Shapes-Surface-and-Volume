from tkinter_facade import TkinterFacade
from matplotlib_facade import MatplotlibFacade
from view import ShapeWithCubeVisualizer
from shapes import ShapeList, Parallelepiped, RightTriangularPrism

class TotalsDisplayer:
    def __init__(self, label_surface_area, label_volume):
        self.label_surface_area = label_surface_area
        self.label_volume = label_volume

    def show_totals(self, surface_area, volume):
        self.label_surface_area.configure(text=f'{surface_area:.2f}')
        self.label_volume.configure(text=f'{volume:.2f}')

class ShapePlotter:
    @staticmethod
    def plot_shape(shape_type, a, b, c):
        plot_window = TkinterFacade.create_toplevel()
        plot_window.title("3D Визуализация фигуры")
        plot_window.geometry("600x600")

        if shape_type == 1:
            fig = ShapeWithCubeVisualizer.plot_parallelepiped_with_cube(a, b, c)
        elif shape_type == 2:
            fig = ShapeWithCubeVisualizer.plot_right_triangular_prism_with_cube(a, b, c)

        canvas = MatplotlibFacade.draw_canvas(fig, master=plot_window)
        canvas.get_tk_widget().pack(side="top", fill="both", expand=True)

class FileLoader:
    def __init__(self, controller, label_surface_area, label_volume):
        self.controller = controller
        self.totals_displayer = TotalsDisplayer(label_surface_area, label_volume)

    def load_from_file(self, file_name):
        if file_name:
            shape_list = ShapeList()
            with open(file_name, 'r') as file:
                lines = file.readlines()
                for line in lines:
                    line = line.strip()
                    if line:
                        parts = line.split()
                        if len(parts) == 4:
                            a, b, c = list(map(float, parts[:3]))
                            shape_type = int(parts[3])
                            ShapePlotter.plot_shape(shape_type, a, b, c)
                            if shape_type == 1:
                                shape = Parallelepiped(a, b, c)
                            elif shape_type == 2:
                                shape = RightTriangularPrism(a, b, c)
                            shape_list.add_shape(shape)

            self.controller.model.set(shape_list)
            self.controller.model.get_totals()

class DefaultLoader:
    def __init__(self, controller, label_surface_area, label_volume):
        self.controller = controller
        self.totals_displayer = TotalsDisplayer(label_surface_area, label_volume)

    def load_default(self):
        shape_list = ShapeList()
        shape_list.add_shape(Parallelepiped(4, 3, 2))

        self.controller.model.set(shape_list)
        self.controller.model.get_totals()

        ShapePlotter.plot_shape(1, 4, 3, 2)

class StringLoader:
    def __init__(self, controller, label_surface_area, label_volume, create_file_var):
        self.controller = controller
        self.totals_displayer = TotalsDisplayer(label_surface_area, label_volume)
        self.create_file_var = create_file_var

    def load_from_string(self, a=None, b=None, c=None, shape_type=None, input_str=None):
        if input_str:
            mas = input_str.split()
            if len(mas) == 4:
                a, b, c = list(map(float, mas[:3]))
                shape_type = int(mas[3])
        elif a and b and c and shape_type:
            a, b, c = list(map(float, [a, b, c]))
            shape_type = int(shape_type)

        if a and b and c and shape_type:
            self.controller.get_total_results_by_id(2, f"{a} {b} {c} {shape_type}")
            ShapePlotter.plot_shape(shape_type, a, b, c)
            if self.create_file_var.get():
                FileCreator.create_file(a, b, c, shape_type)

class FileCreator:
    @staticmethod
    def create_file(a, b, c, shape_type):
        shape_name = "Paral" if shape_type == 1 else "Prism"
        a_int = int(float(a))
        b_int = int(float(b))
        c_int = int(float(c))
        file_name = f"{shape_name}_{a_int}_{b_int}_{c_int}.txt"
        content = f"{a} {b} {c} {shape_type}"

        with open(file_name, 'w') as file:
            file.write(content)

        return file_name