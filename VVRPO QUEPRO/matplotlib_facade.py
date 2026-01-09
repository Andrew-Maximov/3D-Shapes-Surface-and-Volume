from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D, art3d
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk

class MatplotlibFacade:
    @staticmethod
    def create_figure(figsize=(6, 6)):
        return Figure(figsize=figsize)

    @staticmethod
    def add_3d_subplot(fig):
        return fig.add_subplot(111, projection='3d')

    @staticmethod
    def create_poly3d_collection(faces, facecolors='cyan', linewidths=1, edgecolors='r', alpha=0.5):
        return art3d.Poly3DCollection(faces, facecolors=facecolors, linewidths=linewidths, edgecolors=edgecolors, alpha=alpha)

    @staticmethod
    def create_line3d_collection(edges, colors='black', linewidths=1, linestyles='solid'):
        return art3d.Line3DCollection(edges, colors=colors, linewidths=linewidths, linestyles=linestyles)

    @staticmethod
    def draw_canvas(fig, master):
        canvas = FigureCanvasTkAgg(fig, master=master)
        canvas.draw()
        toolbar = NavigationToolbar2Tk(canvas, master)
        toolbar.update()
        return canvas