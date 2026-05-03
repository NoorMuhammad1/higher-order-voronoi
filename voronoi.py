import numpy as np
from scipy.spatial import Delaunay
import matplotlib.pyplot as plt
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Point({self.x}, {self.y})"

class VoronoiRegion:
    def __init__(self):
        self.vertices = []  # List of points defining the polygon
        self.generators = []  # Points generating this region

    def add_vertex(self, point):
        """Add a vertex to the region boundary."""
        self.vertices.append(point)

    def add_generator(self, point):
        """Add a generator point to the region."""
        self.generators.append(point)

    def contains(self, point):
        """Determine if a point is inside the Voronoi region using the ray-casting algorithm."""
        n = len(self.vertices)
        inside = False
        if n < 3:
            return inside
        xinters = 0
        p1x, p1y = self.vertices[0].x, self.vertices[0].y
        for i in range(n + 1):
            p2x, p2y = self.vertices[i % n].x, self.vertices[i % n].y
            if point.y > min(p1y, p2y):
                if point.y <= max(p1y, p2y):
                    if point.x <= max(p1x, p2x):
                        if p1y != p2y:
                            xinters = (point.y - p1y) * (p2x - p1x) / (p2y - p1y) + p1x
                        if p1x == p2x or point.x <= xinters:
                            inside = not inside
            p1x, p1y = p2x, p2y
        return inside

class VoronoiDiagram:
    def __init__(self):
        self.regions = []

    def add_region(self, region):
        """Add a new Voronoi region to the diagram."""
        self.regions.append(region)

    def build_from_points(self, points):
        """Constructs Voronoi regions from a set of points using Delaunay triangulation."""
        points_array = np.array([(point.x, point.y) for point in points])
        tri = Delaunay(points_array)
        for i, point in enumerate(points):
            region = VoronoiRegion()
            region.add_generator(point)
            indices = tri.vertex_neighbor_vertices[1][
                tri.vertex_neighbor_vertices[0][i]:tri.vertex_neighbor_vertices[0][i+1]
            ]
            region_vertices = [Point(points_array[j][0], points_array[j][1]) for j in indices]
            for vertex in region_vertices:
                region.add_vertex(vertex)
            self.add_region(region)

    def display(self):
        """A simple display function to visualize diagram components."""
        plt.figure(figsize=(8, 8))
        for region in self.regions:
            generator = region.generators[0]
            vertices = np.array([[vertex.x, vertex.y] for vertex in region.vertices])
            plt.fill(vertices[:, 0], vertices[:, 1], alpha=0.4, edgecolor='black')
            plt.plot(generator.x, generator.y, 'ko')

        plt.xlim(min(vertices[:, 0]) - 1, max(vertices[:, 0]) + 1)
        plt.ylim(min(vertices[:, 1]) - 1, max(vertices[:, 1]) + 1)
        plt.title('Voronoi Diagram')
        plt.show()


# Example usage
if __name__ == "__main__":
    points = [Point(0, 0), Point(1, 0), Point(0, 1), Point(1, 1)]
    voronoi_diagram = VoronoiDiagram()
    voronoi_diagram.build_from_points(points)
    voronoi_diagram.display()
