import numpy as np

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def distance_to(self, other):
        """Compute Euclidean distance between two points."""
        return np.sqrt((self.x - other.x)**2 + (self.y - other.y)**2)


class Plane:
    """ Plane in 3D defined by the equation ax + by + cz + d = 0 """
    def __init__(self, a, b, c, d):
        self.a = a
        self.b = b
        self.c = c
        self.d = d

    def above(self, point):
        """Determine if a point in 3D is above the plane."""
        return (self.a * point.x + self.b * point.y + self.c * point.z + self.d) > 0

class VoronoiRegion:
    def __init__(self):
        self.boundary = []  # List of line segments or curve equations
        self.generators = []  # List of points generating this region

class DecisionTreeNode:
    def __init__(self, data):
        self.data = data
        self.children = []