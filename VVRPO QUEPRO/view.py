from matplotlib_facade import MatplotlibFacade

class ShapeVisualizer:
    @staticmethod
    def plot_parallelepiped(a, b, c):
        fig = MatplotlibFacade.create_figure(figsize=(6, 6))
        ax = MatplotlibFacade.add_3d_subplot(fig)

        vertices = [
            [0, 0, 0],
            [a, 0, 0],
            [a, b, 0],
            [0, b, 0],
            [0, 0, c],
            [a, 0, c],
            [a, b, c],
            [0, b, c]
        ]

        faces = [
            [vertices[0], vertices[1], vertices[2], vertices[3]],
            [vertices[4], vertices[5], vertices[6], vertices[7]],
            [vertices[0], vertices[1], vertices[5], vertices[4]],
            [vertices[2], vertices[3], vertices[7], vertices[6]],
            [vertices[1], vertices[2], vertices[6], vertices[5]],
            [vertices[0], vertices[3], vertices[7], vertices[4]]
        ]

        ax.add_collection3d(MatplotlibFacade.create_poly3d_collection(faces))

        ax.set_xlim([0, a])
        ax.set_ylim([0, b])
        ax.set_zlim([0, c])
        ax.set_xlabel('X')
        ax.set_ylabel('Y')
        ax.set_zlabel('Z')
        ax.set_title('Parallelepiped')

        return fig

    @staticmethod
    def plot_right_triangular_prism(a, b, h):
        fig = MatplotlibFacade.create_figure(figsize=(6, 6))
        ax = MatplotlibFacade.add_3d_subplot(fig)

        vertices_base = [
            [0, 0, 0],
            [a, 0, 0],
            [0, b, 0]
        ]

        vertices_top = [[x, y, z + h] for x, y, z in vertices_base]
        vertices = vertices_base + vertices_top

        faces = [
            [vertices[0], vertices[1], vertices[2]],
            [vertices[3], vertices[4], vertices[5]],
            [vertices[0], vertices[1], vertices[4], vertices[3]],
            [vertices[1], vertices[2], vertices[5], vertices[4]],
            [vertices[0], vertices[2], vertices[5], vertices[3]]
        ]

        ax.add_collection3d(MatplotlibFacade.create_poly3d_collection(faces))

        ax.set_xlim([0, max(a, b)])
        ax.set_ylim([0, max(a, b)])
        ax.set_zlim([0, h])
        ax.set_xlabel('X')
        ax.set_ylabel('Y')
        ax.set_zlabel('Z')
        ax.set_title('Right Triangular Prism')

        return fig

class ShapeWithCubeVisualizer:
    @staticmethod
    def plot_parallelepiped_with_cube(a, b, c):
        fig = MatplotlibFacade.create_figure(figsize=(6, 6))
        ax = MatplotlibFacade.add_3d_subplot(fig)

        max_dimension = max(a, b, c)

        vertices = [
            [0, 0, 0],
            [a, 0, 0],
            [a, b, 0],
            [0, b, 0],
            [0, 0, c],
            [a, 0, c],
            [a, b, c],
            [0, b, c]
        ]

        faces = [
            [vertices[0], vertices[1], vertices[2], vertices[3]],
            [vertices[4], vertices[5], vertices[6], vertices[7]],
            [vertices[0], vertices[1], vertices[5], vertices[4]],
            [vertices[2], vertices[3], vertices[7], vertices[6]],
            [vertices[1], vertices[2], vertices[6], vertices[5]],
            [vertices[0], vertices[3], vertices[7], vertices[4]]
        ]

        ax.add_collection3d(MatplotlibFacade.create_poly3d_collection(faces))

        cube_vertices = [
            [0, 0, 0],
            [max_dimension, 0, 0],
            [max_dimension, max_dimension, 0],
            [0, max_dimension, 0],
            [0, 0, max_dimension],
            [max_dimension, 0, max_dimension],
            [max_dimension, max_dimension, max_dimension],
            [0, max_dimension, max_dimension]
        ]

        cube_edges = [
            [cube_vertices[0], cube_vertices[1]],
            [cube_vertices[1], cube_vertices[2]],
            [cube_vertices[2], cube_vertices[3]],
            [cube_vertices[3], cube_vertices[0]],
            [cube_vertices[4], cube_vertices[5]],
            [cube_vertices[5], cube_vertices[6]],
            [cube_vertices[6], cube_vertices[7]],
            [cube_vertices[7], cube_vertices[4]],
            [cube_vertices[0], cube_vertices[4]],
            [cube_vertices[1], cube_vertices[5]],
            [cube_vertices[2], cube_vertices[6]],
            [cube_vertices[3], cube_vertices[7]]
        ]

        ax.add_collection3d(MatplotlibFacade.create_line3d_collection(cube_edges))

        ax.set_xlim([0, max_dimension])
        ax.set_ylim([0, max_dimension])
        ax.set_zlim([0, max_dimension])
        ax.set_xlabel('X')
        ax.set_ylabel('Y')
        ax.set_zlabel('Z')
        ax.set_title('Parallelepiped')
        ax.set_box_aspect([1, 1, 1])

        return fig

    @staticmethod
    def plot_right_triangular_prism_with_cube(a, b, h):
        fig = MatplotlibFacade.create_figure(figsize=(6, 6))
        ax = MatplotlibFacade.add_3d_subplot(fig)

        max_dimension = max(a, b, h)

        vertices_base = [
            [0, 0, 0],
            [a, 0, 0],
            [0, b, 0]
        ]

        vertices_top = [[x, y, z + h] for x, y, z in vertices_base]
        vertices = vertices_base + vertices_top

        faces = [
            [vertices[0], vertices[1], vertices[2]],
            [vertices[3], vertices[4], vertices[5]],
            [vertices[0], vertices[1], vertices[4], vertices[3]],
            [vertices[1], vertices[2], vertices[5], vertices[4]],
            [vertices[0], vertices[2], vertices[5], vertices[3]]
        ]

        ax.add_collection3d(MatplotlibFacade.create_poly3d_collection(faces))

        cube_vertices = [
            [0, 0, 0],
            [max_dimension, 0, 0],
            [max_dimension, max_dimension, 0],
            [0, max_dimension, 0],
            [0, 0, max_dimension],
            [max_dimension, 0, max_dimension],
            [max_dimension, max_dimension, max_dimension],
            [0, max_dimension, max_dimension]
        ]

        cube_edges = [
            [cube_vertices[0], cube_vertices[1]],
            [cube_vertices[1], cube_vertices[2]],
            [cube_vertices[2], cube_vertices[3]],
            [cube_vertices[3], cube_vertices[0]],
            [cube_vertices[4], cube_vertices[5]],
            [cube_vertices[5], cube_vertices[6]],
            [cube_vertices[6], cube_vertices[7]],
            [cube_vertices[7], cube_vertices[4]],
            [cube_vertices[0], cube_vertices[4]],
            [cube_vertices[1], cube_vertices[5]],
            [cube_vertices[2], cube_vertices[6]],
            [cube_vertices[3], cube_vertices[7]]
        ]

        ax.add_collection3d(MatplotlibFacade.create_line3d_collection(cube_edges))

        ax.set_xlim([0, max_dimension])
        ax.set_ylim([0, max_dimension])
        ax.set_zlim([0, max_dimension])
        ax.set_xlabel('X')
        ax.set_ylabel('Y')
        ax.set_zlabel('Z')
        ax.set_title('Right Triangular Prism')
        ax.set_box_aspect([1, 1, 1])

        return fig