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